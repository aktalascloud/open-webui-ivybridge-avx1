"""Build hash-pinned wheels with explicit MeteorJSON compatibility requirements."""
import json
from pathlib import Path
import urllib.request

from wheel.wheelfile import WheelFile

from common import WORK, download


COMPAT = ('meteorjson-orjson', '0.1.0', 'meteorjson_orjson-0.1.0-py3-none-any.whl',
          'a6fb3a285d6a8388b5aaf9de3ff721acedcb3b195a98c9767f4ede9998e6db40')
CONSUMERS = (
    ('chromadb', '1.5.9', 'chromadb-1.5.9-cp39-abi3-win_amd64.whl',
     '4fd0b560e56761b7f3cb4d5c6205fd5f20814484b4a3e4e9af9038c2b428fc6c', 'orjson>=3.9.12'),
    ('langsmith', '0.14.1', 'langsmith-0.14.1-py3-none-any.whl',
     'dcfd8a25ba72d8663024bd87df02e372e470f43e18f4a726f37fbacc772c0193',
     'orjson>=3.9.14; platform_python_implementation != "PyPy"'),
    ('langgraph-sdk', '0.4.6', 'langgraph_sdk-0.4.6-py3-none-any.whl',
     '57122b02bda41d37a97a5e09eb018aa8c9b3dc85c433880073779bd9324b7eea', 'orjson>=3.11.5'),
)


def fetch(destination, name, version, filename, digest):
    with urllib.request.urlopen(f'https://pypi.org/pypi/{name}/{version}/json', timeout=60) as response:
        rows = json.load(response)['urls']
    row, = (row for row in rows if row['filename'] == filename and row['digests']['sha256'] == digest)
    return download(row['url'], Path(destination)/filename, digest)


def rewrite(source, destination, old_requirement):
    from packaging.requirements import Requirement

    stem, python, abi, platform = source.stem.rsplit('-', 3)
    target = destination/f'{stem}-1owui-{python}-{abi}-{platform}.whl'
    expected = Requirement(old_requirement)
    with WheelFile(source) as original, WheelFile(target, 'w') as reviewed:
        for info in original.infolist():
            if info.is_dir() or info.filename == original.record_path:
                continue
            payload = original.read(info)
            if info.filename.endswith('.dist-info/METADATA'):
                headers, gap, body = payload.partition(b'\n\n')
                assert gap, 'Invalid wheel metadata headers'
                lines = headers.decode('utf-8').splitlines()
                positions = [i for i, line in enumerate(lines) if line.startswith('Requires-Dist: ')
                             and Requirement(line.removeprefix('Requires-Dist: ')).name == 'orjson']
                i, = positions
                assert Requirement(lines[i].removeprefix('Requires-Dist: ')) == expected, 'Unexpected upstream requirement'
                marker = f'; {expected.marker}' if expected.marker else ''
                lines[i] = f'Requires-Dist: meteorjson-orjson==0.1.0{marker}'
                payload = '\n'.join(lines).encode('utf-8') + gap + body
            elif info.filename.endswith('.dist-info/WHEEL'):
                assert b'\nBuild:' not in payload
                payload = payload.rstrip(b'\n') + b'\nBuild: 1owui\n'
            reviewed.writestr(info, payload)


def prepare(destination):
    fetch(destination, *COMPAT)
    for *pin, requirement in CONSUMERS:
        rewrite(fetch(WORK/'original-json-wheels', *pin), destination, requirement)

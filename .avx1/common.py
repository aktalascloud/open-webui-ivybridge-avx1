"""Small, dependency-free helpers shared by the public build recipes."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".avx1-work"
OUT = ROOT / ".avx1-out"


def run(*args, cwd=ROOT, env=None, capture=False):
    command = [str(arg) for arg in args]
    command[0] = shutil.which(command[0]) or command[0]
    return subprocess.run(command, cwd=cwd, env=env, check=True,
                          text=True, encoding="utf-8", errors="replace",
                          stdout=subprocess.PIPE if capture else None,
                          stderr=subprocess.PIPE if capture else None)


def sha256(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def download(url, path, expected=None):
    if not url.startswith("https://"):
        raise ValueError("HTTPS required")
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url, timeout=120) as response, path.open("wb") as stream:
        shutil.copyfileobj(response, stream)
    if expected and sha256(path) != expected:
        path.unlink()
        raise ValueError("Download checksum mismatch")
    return path


def write_json(path, value):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


SECRET_PATTERNS = [
    rb"-----BEGIN (?:RSA |EC |OPENSSH |ENCRYPTED )?PRIVATE KEY-----",
    rb"(?<![A-Za-z0-9_-])gh[pousr]_[A-Za-z0-9]{30,}",
    rb"(?<![A-Za-z0-9_-])github_pat_[A-Za-z0-9_]{40,}",
    rb"(?<![A-Za-z0-9_-])sk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{24,}",
    rb"(?<![A-Za-z0-9_-])hf_[A-Za-z0-9]{30,}",
    rb"[0-9]{8,12}:[A-Za-z0-9_-]{30,}",
]
SECRET_PREFIXES = [(b'-----BEGIN ',),(b'ghp_',b'gho_',b'ghu_',b'ghs_',b'ghr_'),
                   (b'github_pat_',),(b'sk-',),(b'hf_',),None]
FORBIDDEN_PARTS = {".git", "__pycache__", ".venv", "node_modules", "logs", "cache", "uploads"}
FORBIDDEN_SUFFIXES = {".db", ".sqlite", ".sqlite3", ".log", ".pdb", ".jks", ".p12", ".pem", ".key", ".gguf", ".safetensors"}


class SecretPatternError(ValueError):
    def __init__(self, label, number, matched):
        self.metadata = {'file':label,'pattern_index':number,'length':len(matched),
                         'match_sha256':hashlib.sha256(matched).hexdigest()}
        super().__init__(f'Secret pattern in {label}; pattern={number}; length={len(matched)}; contents withheld')


def scan_bytes(data, label, ignored_null_merge=None):
    for normalized, content in enumerate((data, data.replace(b"\x00", b""))):
        for number, pattern in enumerate(SECRET_PATTERNS):
            expression=re.compile(pattern)
            prefixes=SECRET_PREFIXES[number]
            if prefixes is None:
                # Telegram's numeric ID is before ':'. Match only those candidate positions.
                colon=content.find(b':')
                while colon>=0:
                    for width in range(8,13):
                        if colon>=width:
                            match=expression.match(content,colon-width)
                            if match:
                                found = match.group(0)
                                if normalized and ignored_null_merge:
                                    complete = expression.search(content, colon-12, match.end())
                                    if (complete and complete.end() == match.end()
                                            and ignored_null_merge == hashlib.sha256(complete.group(0)).hexdigest()):
                                        continue
                                raise SecretPatternError(label,number,found)
                    colon=content.find(b':',colon+1)
            else:
                for prefix in prefixes:
                    position=content.find(prefix)
                    while position>=0:
                        match=expression.match(content,position)
                        if match:raise SecretPatternError(label,number,match.group(0))
                        position=content.find(prefix,position+1)


def verify_archive(path):
    chroma = Path(path).name == "chromadb-1.5.9-1owui-cp39-abi3-win_amd64.whl"
    chroma_sources = {
        "chromadb/segment/impl/manager/cache/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "chromadb/segment/impl/manager/cache/cache.py": "7fa4e30af5a491ed8d1fa2caf6ad87be1005ace9a131b3c0848470a91b1c9d1c",
    }
    with zipfile.ZipFile(path) as archive:
        bad = archive.testzip()
        if bad:
            raise ValueError(f"Archive CRC failure: {bad}")
        for entry in archive.infolist():
            parts = Path(entry.filename.replace("\\", "/")).parts
            if entry.filename.startswith(("/", "\\")) or ".." in parts:
                raise ValueError("Unsafe archive member")
            forbidden = set(parts) & FORBIDDEN_PARTS
            content = archive.read(entry) if not entry.is_dir() else b""
            if (chroma and entry.filename in chroma_sources
                    and chroma_sources[entry.filename] == hashlib.sha256(content).hexdigest()):
                forbidden.discard("cache")
            if entry.filename.startswith("desktop/resources/app.asar.unpacked/node_modules/"):
                forbidden.discard("node_modules")
            if forbidden or Path(entry.filename).suffix.lower() in FORBIDDEN_SUFFIXES:
                raise ValueError(f"Private/runtime residue: {entry.filename}")
            if not entry.is_dir():
                ignored_null_merge = None
                if (chroma and entry.filename == "chromadb_rust_bindings/chromadb_rust_bindings.pyd"
                        and hashlib.sha256(content).hexdigest() == "43e00b2792bf31bac0eabc85b9bd7b06095db4c61c0cdac25246ed5852623dd5"):
                    # One Telegram-like match appears only after joining null-separated bytes.
                    ignored_null_merge = "2ea51b6b380b891af65fa2c5aefa468d1d25f2a191deae3e7625e7a70ba82f1b"
                scan_bytes(content, entry.filename, ignored_null_merge)


def zip_folder(folder, target):
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for path in sorted(Path(folder).rglob("*")):
            if path.is_symlink():
                raise ValueError("Symlink in package")
            if path.is_file():
                scan_bytes(path.read_bytes(), path.name)
                archive.write(path, path.relative_to(folder).as_posix())
    verify_archive(target)

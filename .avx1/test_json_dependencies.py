"""Verify replacement imports and Chroma persistence with synthetic records."""
from importlib import metadata
from tempfile import TemporaryDirectory

import chromadb
import meteorjson
import orjson

assert orjson is meteorjson
assert all(d.metadata['Name'].lower() != 'orjson' for d in metadata.distributions())
assert meteorjson.loads(meteorjson.dumps({'fixture': [1, 2, 3]})) == {'fixture': [1, 2, 3]}
with TemporaryDirectory(ignore_cleanup_errors=True) as path:
    client = chromadb.PersistentClient(path=path)
    try:
        collection = client.create_collection('fixture', embedding_function=None)
        collection.add(ids=['synthetic'], embeddings=[[1.0, 0.0]], documents=['synthetic'])
        reopened = chromadb.PersistentClient(path=path)
        collection = reopened.get_collection('fixture', embedding_function=None)
        assert collection.query(query_embeddings=[[1.0, 0.0]], n_results=1)['ids'] == [['synthetic']]
    finally:
        client.delete_collection('fixture')

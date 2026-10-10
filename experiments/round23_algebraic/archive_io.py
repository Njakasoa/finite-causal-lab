"""Lossless archive access; hashes used in constructors cover JSON bytes."""
from pathlib import Path
import gzip,json


def physical_path(path):
    path=Path(path)
    return path if path.exists() else Path(str(path)+'.gz')


def archive_bytes(path):
    path=physical_path(path)
    data=path.read_bytes()
    return gzip.decompress(data) if path.suffix=='.gz' else data


def load_json(path):
    return json.loads(archive_bytes(path))

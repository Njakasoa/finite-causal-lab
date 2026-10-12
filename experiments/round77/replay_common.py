"""Read-only replay helpers for round77; temporary outputs, bounded children."""
from hashlib import sha256
from pathlib import Path
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def frozen():
    document = json.loads((HERE / 'manifest.json').read_text())
    assert document['status'] == 'FROZEN_REVIEWED_ROUND77'
    for name, digest in document['sha256'].items():
        assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    return document['sha256']


def stable(value):
    if isinstance(value, dict):
        return {k: stable(v) for k, v in value.items() if k != 'elapsed_seconds'}
    if isinstance(value, list):
        return [stable(v) for v in value]
    return value


def replay(module, output, expected, extra=(), directory=False, accepted_status=None):
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    destination = output.parent if directory else output
    result = subprocess.run([sys.executable, '-B', '-m', module, *map(str, extra),
                             '--output', str(destination)], cwd=ROOT, check=True,
                            capture_output=True, text=True, timeout=540)
    document = json.loads(output.read_text())
    assert stable(document) == stable(json.loads((ROOT / expected).read_text())), module
    if accepted_status is None:
        assert document['status'].startswith('PASS'), module
    else:
        assert document['status'] == accepted_status, module
    return {'module': module, 'status': document['status']}

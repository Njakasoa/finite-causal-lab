"""Shared read-only replay helpers; bounded children, temporary outputs."""
from hashlib import sha256
from pathlib import Path
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def frozen():
    data = json.loads((HERE / 'manifest.json').read_text())
    assert data['status'] == 'FROZEN_REVIEWED_MM75_PB_AND_PUBLIC_METHOD_AUDIT'
    for name, digest in data['sha256'].items():
        assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    return data['sha256']


def stable(value):
    if isinstance(value, dict):
        return {k: stable(v) for k, v in value.items() if k != 'elapsed_seconds'}
    if isinstance(value, list):
        return [stable(v) for v in value]
    return value


def replay(module, output, expected, extra=(), directory=False):
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    destination = output.parent if directory else output
    result = subprocess.run([sys.executable, '-B', '-m', module, *map(str, extra),
                             '--output', str(destination)], cwd=ROOT, check=True,
                            capture_output=True, text=True, timeout=540)
    data = json.loads(output.read_text())
    assert stable(data) == stable(json.loads((ROOT / expected).read_text())), module
    assert data['status'].startswith('PASS'), module
    return {'module': module, 'status': data['status']}

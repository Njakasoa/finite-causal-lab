"""Sequential exact replay, frozen hashes, independent checker."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import signal
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def need(condition, message):
    if not condition:
        raise ValueError(message)


def run(script, *arguments):
    process = subprocess.run([sys.executable, '-B', str(HERE/script), *map(str, arguments)],
                             cwd=ROOT, capture_output=True, timeout=580, check=False)
    need(process.returncode == 0, script+' failed: '+process.stderr.decode())
    return process


if __name__ == '__main__':
    signal.alarm(590)
    start = time.monotonic()
    manifest = json.loads((HERE/'manifest.json').read_text())
    need(manifest['schema'] == 'finite-causal-lab/central-hard-manifest/v1', 'manifest schema')
    for name, expected in manifest['files'].items():
        need(sha256((ROOT/name).read_bytes()).hexdigest() == expected, 'hash mismatch: '+name)
    with TemporaryDirectory(prefix='fcl-round35-central-') as directory:
        temporary = Path(directory)
        run('derive.py', temporary/'derivation.json')
        run('family.py', temporary/'family.json')
        (temporary/'failed_target.json').write_bytes((HERE/'failed_target.json').read_bytes())
        run('check.py', temporary, temporary/'verification.json')
        for name in ('derivation.json', 'family.json', 'verification.json'):
            need((temporary/name).read_bytes() == (HERE/name).read_bytes(), 'replay differs: '+name)
        result = json.loads((temporary/'verification.json').read_text())
        need(result['status'] == 'PASS' and result['statistics']['mutations_rejected'] == 23, 'verification status')
    print(json.dumps(dict(status='PASS', frozen_hashes=len(manifest['files']),
                          certificate_sha256=result['certificate_sha256'],
                          statistics=result['statistics']), sort_keys=True))
    print(json.dumps(dict(seconds=time.monotonic()-start)), file=sys.stderr)

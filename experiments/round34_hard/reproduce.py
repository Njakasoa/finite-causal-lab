"""Sequential exact replay with frozen hashes; no imports from other scripts."""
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


def require(condition, message):
    if not condition:
        raise ValueError(message)


def run(script, *arguments):
    result = subprocess.run([sys.executable, '-B', str(HERE/script), *map(str, arguments)],
                            cwd=ROOT, capture_output=True, timeout=580, check=False)
    require(result.returncode == 0, script+' failed: '+result.stderr.decode())
    return result


if __name__ == '__main__':
    signal.alarm(590)
    start = time.monotonic()
    manifest = json.loads((HERE/'manifest.json').read_text())
    require(manifest['schema'] == 'finite-causal-lab/hard-face-manifest/v1', 'manifest schema')
    for name, expected in manifest['files'].items():
        require(sha256((ROOT/name).read_bytes()).hexdigest() == expected, 'hash mismatch: '+name)
    with TemporaryDirectory(prefix='fcl-round34-hard-') as directory:
        certificate = Path(directory)/'certificate.json'
        verification = Path(directory)/'verification.json'
        run('build.py', certificate)
        run('check.py', certificate, verification)
        require(certificate.read_bytes() == (HERE/'certificate.json').read_bytes(), 'certificate replay differs')
        require(verification.read_bytes() == (HERE/'verification.json').read_bytes(), 'verification replay differs')
        result = json.loads(verification.read_text())
        require(result['status'] == 'PASS' and result['mutation_count'] == 20, 'verification status')
    print(json.dumps(dict(status='PASS', frozen_hashes=len(manifest['files']),
                         certificate_sha256=result['certificate_sha256'], projections=result['projections'],
                         facets=result['facets'], line_patterns=result['line_patterns'], exposures=result['exposures'],
                         reduced_cost_checks=result['reduced_cost_checks'], mutations=result['mutation_count'],
                         absent_category_checks=result['absent_category_checks']), sort_keys=True))
    print(json.dumps(dict(seconds=time.monotonic()-start)), file=sys.stderr)

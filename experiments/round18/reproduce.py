"""Bounded regeneration and independent verification of round18 witnesses."""
from hashlib import sha256
import argparse
import json
from pathlib import Path
import platform
import signal
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
SOURCES = ('experiments/round18_construction/build.py', 'certificates/ternary_four_gap.py',
           'tests/test_ternary_four_gap.py', 'experiments/round18/reproduce.py',
           'proofs/arithmetic_curvature_bound.md', 'proofs/ternary_four_gap.md',
           'proofs/ternary_four_construction.md', 'literature/round18.md')
ARCHIVE = 'experiments/round18_construction/certificate.json'


def run(report=None):
    start = time.perf_counter()
    sources = {p: sha256((ROOT/p).read_bytes()).hexdigest() for p in SOURCES}
    archived = (ROOT/ARCHIVE).read_bytes()
    archive_hash = sha256(archived).hexdigest()
    if report is None:
        previous = json.loads((ROOT/'experiments/round18/reproduction.json').read_text())
        if previous['source_sha256'] != sources or previous['archive_sha256'] != archive_hash:
            raise ValueError('provenance changed')
    with tempfile.TemporaryDirectory(prefix='finite-causal-round18-') as temp:
        path = Path(temp)/'certificate.json'
        subprocess.run([sys.executable, '-B', 'experiments/round18_construction/build.py', str(path)],
                       cwd=ROOT, capture_output=True, check=True, timeout=580)
        if path.read_bytes() != archived:
            raise ValueError('regenerated certificate differs')
        from certificates.ternary_four_gap import verify
        checked = verify(json.loads(path.read_text()))
    if sources != {p: sha256((ROOT/p).read_bytes()).hexdigest() for p in SOURCES}:
        raise ValueError('sources changed during verification')
    result = dict(**checked, source_sha256=sources, archive_sha256=archive_hash,
                  all_certificate_bytes_identical=True, python=platform.python_version(),
                  elapsed_seconds=time.perf_counter()-start, process_limit_seconds=590,
                  max_simultaneous_computations=1,
                  scope='finite exact identities; universal claims rely on AC, TF, IG')
    if report is not None:
        with report.open('x') as stream:
            stream.write(json.dumps(result, indent=2, sort_keys=True)+'\n')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError('590 seconds')))
    signal.alarm(590)
    print(json.dumps(run(args.report), indent=2, sort_keys=True))

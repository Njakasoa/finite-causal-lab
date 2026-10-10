"""Regenerate two exact certificates and check stored discovery certificates."""
import argparse
from hashlib import sha256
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
SOURCES = (
    'experiments/round19/build_obstruction.py',
    'experiments/round19/explore_attainment.py',
    'experiments/round19/analyze_obstruction.py',
    'experiments/round19/check_face_optimum.py',
    'experiments/round19/reproduce.py',
    'experiments/round19_obstruction/build.py',
    'experiments/round19_obstruction/verify.py',
    'experiments/round19_obstruction/review_root_obstruction.py',
    'certificates/variance_obstruction.py', 'certificates/attainment_scan.py',
    'tests/test_variance_obstruction.py', 'tests/test_attainment_scan.py',
    'proofs/variance_attainment_obstruction.md',
    'proofs/symmetry_covariance_criterion.md',
    'proofs/attainment_obstruction_notes.md', 'literature/round19.md')
ARCHIVES = (
    'experiments/round19/obstruction_certificate.json',
    'experiments/round19/scan.jsonl', 'experiments/round19/scan.log',
    'experiments/round19/expanded_scan.jsonl', 'experiments/round19/expanded_scan.log',
    'experiments/round19/face_energy.jsonl', 'experiments/round19/face_optimum_dual.json',
    'experiments/round19_obstruction/certificate.json',
    'experiments/round19_obstruction/manifest.json',
    'experiments/round19_obstruction/validation.json',
    'experiments/round19_obstruction/root_review.json',
    'experiments/round19_claude/metadata.json', 'experiments/round19_claude/prompt.txt',
    'experiments/round19_claude/command.txt', 'experiments/round19_claude/result.json',
    'experiments/round19_claude/stderr.log', 'experiments/round19_claude/run.txt',
    'experiments/round19_claude/review.md')


def hashes(paths):
    return {p: sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}


def run(report=None):
    start = time.perf_counter()
    sources, archives = hashes(SOURCES), hashes(ARCHIVES)
    if report is None:
        previous = json.loads((ROOT/'experiments/round19/reproduction.json').read_text())
        if previous['source_sha256'] != sources or previous['archive_sha256'] != archives:
            raise ValueError('provenance changed')
    from certificates.variance_obstruction import verify as verify_main
    from certificates.attainment_scan import verify as verify_scan
    from experiments.round19_obstruction.verify import verify as verify_ternary
    from experiments.round19_obstruction.review_root_obstruction import review as review_main
    with tempfile.TemporaryDirectory(prefix='finite-causal-round19-') as temp:
        verified = []
        for script, archive, checker in (
            ('experiments/round19/build_obstruction.py', ARCHIVES[0],
             lambda p: verify_main(json.loads(p.read_text()))),
            ('experiments/round19_obstruction/build.py',
             'experiments/round19_obstruction/certificate.json', verify_ternary)):
            path = Path(temp)/str(len(verified))/'certificate.json'
            path.parent.mkdir()
            subprocess.run([sys.executable, '-B', script, str(path)], cwd=ROOT,
                           capture_output=True, check=True, timeout=580)
            if path.read_bytes() != (ROOT/archive).read_bytes():
                raise ValueError('regenerated certificate differs: '+archive)
            verified.append(checker(path))
    scans = {name: verify_scan(ROOT/'experiments/round19'/name)
             for name in ('scan.jsonl', 'expanded_scan.jsonl')}
    review = review_main(ROOT/ARCHIVES[0])
    if sources != hashes(SOURCES) or archives != hashes(ARCHIVES):
        raise ValueError('files changed during verification')
    result = dict(obstruction=verified[0], ternary=verified[1], scans=scans,
                  independent_review=review, source_sha256=sources, archive_sha256=archives,
                  regenerated_certificates=2, all_certificate_bytes_identical=True,
                  python=platform.python_version(), elapsed_seconds=time.perf_counter()-start,
                  process_limit_seconds=590, max_simultaneous_computations=1,
                  scope='finite exact checks; asymptotic limits rely on VO, AC, IG and ternary proof')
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

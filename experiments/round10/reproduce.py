"""Bounded deterministic reproduction and separate exact verification."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
import time


ROOT = Path(__file__).resolve().parents[2]
BASE = Path(__file__).resolve().parent
SOURCES = ('experiments/round10/build.py', 'experiments/round10/reproduce.py',
           'certificates/double_rounded_spectrum.py')
ARCHIVES = ('experiments/round10/certificate.json', 'experiments/round10/timings.json')


def hashes(paths):
    return {name: sha256((ROOT / name).read_bytes()).hexdigest() for name in paths}


def run(report_path=None):
    started = time.perf_counter()
    source_hashes, archive_hashes = hashes(SOURCES), hashes(ARCHIVES)
    if report_path is None:
        manifest = json.loads((BASE / 'reproduction.json').read_text())
        if manifest['source_sha256'] != source_hashes or manifest['archive_sha256'] != archive_hashes:
            raise ValueError('round10 provenance changed')
    commands = []
    with tempfile.TemporaryDirectory(prefix='finite-causal-round10-') as directory:
        fresh = Path(directory) / 'certificate.json'
        command = [sys.executable, '-B', '-m', 'experiments.round10.build', '--output', str(fresh)]
        subprocess.run(command, cwd=ROOT, check=True, capture_output=True, text=True, timeout=600)
        commands.append(command)
        if fresh.read_bytes() != (BASE / 'certificate.json').read_bytes():
            raise ValueError('round10 regenerated certificate differs')
        command = [sys.executable, '-B', 'certificates/double_rounded_spectrum.py', str(fresh)]
        result = subprocess.run(command, cwd=ROOT, check=True, capture_output=True, text=True, timeout=600)
        commands.append(command)
        verified = json.loads(result.stdout)
    if hashes(SOURCES) != source_hashes or hashes(ARCHIVES) != archive_hashes:
        raise ValueError('round10 files changed during reproduction')
    report = {'schema': 'double-rounded-reproduction-v1', 'verified': True,
              'python': platform.python_version(), 'workers': 1, 'seed': None,
              'source_sha256': source_hashes, 'archive_sha256': archive_hashes,
              'provenance_checked': report_path is None, 'commands': commands,
              'verified_witnesses': verified['verified_witnesses'],
              'positive_leading_minors': verified['positive_leading_minors'],
              'finite_global_optima': verified['finite_global_optima'],
              'scope': verified['scope'], 'independent_check': verified,
              'elapsed_seconds': time.perf_counter() - started}
    if report_path is not None:
        with Path(report_path).open('x') as stream:
            stream.write(json.dumps(report, indent=2, sort_keys=True) + '\n')
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    print(json.dumps(run(args.report), indent=2, sort_keys=True))

"""Bounded regeneration of finite witnesses and exact calendar exclusions."""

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
SOURCES = ('experiments/round11/build.py', 'experiments/round11/reproduce.py',
           'certificates/sparse_memory.py', 'certificates/robust_preparations.py',
           'experiments/round11_counterexamples/certify.py',
           'experiments/round11_counterexamples/explore.py',
           'tests/test_sparse_memory_certificates.py')
ARCHIVES = ('experiments/round11/certificate.json', 'experiments/round11/timings.json',
            'experiments/round11_counterexamples/certificate.json',
            'experiments/round11_counterexamples/exploration.json',
            'experiments/round11_counterexamples/manifest.json')


def hashes(names):
    return {name: sha256((ROOT/name).read_bytes()).hexdigest() for name in names}


def run(report_path=None):
    started = time.perf_counter()
    source_hashes, archive_hashes = hashes(SOURCES), hashes(ARCHIVES)
    if report_path is None:
        manifest = json.loads((BASE/'reproduction.json').read_text())
        if manifest['source_sha256'] != source_hashes or manifest['archive_sha256'] != archive_hashes:
            raise ValueError('round11 provenance changed')
    commands = []

    def command(arguments):
        cmd = [sys.executable, '-B']+arguments
        result = subprocess.run(cmd, cwd=ROOT, check=True, capture_output=True, text=True, timeout=600)
        commands.append(cmd)
        return result.stdout

    with tempfile.TemporaryDirectory(prefix='finite-causal-round11-') as directory:
        fresh = Path(directory)/'sparse.json'
        command(['-m', 'experiments.round11.build', '--output', str(fresh)])
        if fresh.read_bytes() != (BASE/'certificate.json').read_bytes():
            raise ValueError('sparse archive differs from regeneration')
        sparse = json.loads(command(['-m', 'certificates.sparse_memory', str(fresh)]))
        dense_directory = Path(directory)/'dense'
        command(['experiments/round11_counterexamples/certify.py', '--build',
                 '--output-dir', str(dense_directory)])
        dense_path = dense_directory/'certificate.json'
        if dense_path.read_bytes() != (ROOT/'experiments/round11_counterexamples/certificate.json').read_bytes():
            raise ValueError('dense archive differs from regeneration')
        dense = json.loads(command(['experiments/round11_counterexamples/certify.py', str(dense_path)]))
    if hashes(SOURCES) != source_hashes or hashes(ARCHIVES) != archive_hashes:
        raise ValueError('round11 sources or archives changed during reproduction')
    result = {'schema': 'sparse-and-dense-reproduction-v1', 'verified': True,
              'python': platform.python_version(), 'workers': 1, 'seed': None,
              'source_sha256': source_hashes, 'archive_sha256': archive_hashes,
              'provenance_checked': report_path is None, 'commands': commands,
              'sparse_models': sparse['models'], 'complete_laws': sparse['complete_laws'],
              'dense_calendar_types': sum(row['verified_types'] for row in dense),
              'dense_calendar_exclusions': sum(row['excluded_types'] for row in dense),
              'dense_integer_tensors': 792+3432,
              'sparse_verification': sparse, 'dense_verification': dense,
              'scope': 'Analytic sparse optimum; finite dense calendar classification, not exact success values.',
              'elapsed_seconds': time.perf_counter()-started}
    if report_path is not None:
        with Path(report_path).open('x') as stream:
            stream.write(json.dumps(result, indent=2, sort_keys=True)+'\n')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    print(json.dumps(run(args.report), indent=2, sort_keys=True))

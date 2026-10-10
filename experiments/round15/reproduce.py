"""Bounded reproduction and independent checks of compressed EC models.

The O(q^-3) norm estimate and eventual structural claims remain analytical
dependencies.  This module regenerates finite certificates in a fresh
temporary directory and protects their sources, archives and proof texts.
"""

import argparse
from hashlib import sha256
import json
from math import comb
from pathlib import Path
import platform
import signal
import subprocess
import sys
import tempfile
import time


ROOT = Path(__file__).resolve().parents[2]
BASE = Path(__file__).resolve().parent
CONSTRUCTION = ROOT / 'experiments/round15_construction'
ARCHIVE = CONSTRUCTION / 'archive'
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True

TRIPLETS = (
    (2, 3, 1), (2, 4, 1), (2, 5, 1), (2, 6, 1), (2, 8, 1),
    (3, 2, 1), (4, 2, 2), (3, 3, 1), (3, 3, 2), (3, 4, 1),
    (4, 3, 1), (4, 4, 2), (5, 3, 2),
)
MULTIPLIERS = (1, 10)
SCOPE = 'eventual_layer_integer_construction'
COUNTS = {
    'requested_models': 26,
    'built_models': 26,
    'failures': 0,
    'compressed_cells': 954,
    'represented_labels': 52482,
    'residual_rows': 718,
}
VERIFIED_COUNTS = {
    'verified_models': 26,
    'compressed_cells': 954,
    'represented_labels': 52482,
    'residual_rows': 718,
    'kernels_checked': 278,
}
SOURCES = (
    'experiments/round15/reproduce.py',
    'experiments/round15_construction/build.py',
    'certificates/eventual_layer_models.py',
    'tests/test_eventual_layer_models.py',
)
ARCHIVES = (
    'experiments/round15_construction/archive/certificate.json',
    'experiments/round15_construction/archive/failures.json',
    'experiments/round15_construction/archive/manifest.json',
    'experiments/round15_construction/RESULTS.md',
    'experiments/round15_construction/reproduction.json',
    'proofs/eventual_layer_construction.md',
    'proofs/eventual_integer_structure.md',
    'proofs/eventual_layer_counterexamples.md',
    'proofs/eventual_layer_independent_notes.md',
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def hashes(names):
    return {name: digest(ROOT / name) for name in names}


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def expected_cases():
    result = []
    for m, T, r in TRIPLETS:
        l, k = m-r, T*r//m
        sizes = [comb(T, j)*r**j*l**(T-j) for j in (k, k+1)]
        threshold = max(2*m*T, 4*max(sizes))
        for multiplier in MULTIPLIERS:
            result.append({'m': m, 'T': T, 'r': r,
                           'q': multiplier*threshold, 'multiplier': multiplier})
    return result


def check_manifest():
    manifest = read_json(ARCHIVE / 'manifest.json')
    require(manifest['schema_version'] == 1 and manifest['status'] == 'PASS'
            and manifest['scope'] == SCOPE, 'construction manifest scope changed')
    require(manifest['parameters'] == {
        'triplets': [list(row) for row in TRIPLETS],
        'q_multipliers': list(MULTIPLIERS),
        'root_bits': 80,
        'time_limit_seconds': 590,
        'maximum_simultaneous_calculations': 1,
        'cases': expected_cases(),
    }, 'construction parameters or calculation limits changed')
    require(manifest['counts'] == COUNTS, 'construction archive counts changed')
    expected_sources = {
        'experiments/round15_construction/build.py': digest(CONSTRUCTION / 'build.py')
    }
    require(manifest['sources'] == expected_sources, 'builder provenance changed')
    expected_archives = {
        name: {'sha256': digest(ARCHIVE / name),
               'bytes': (ARCHIVE / name).stat().st_size}
        for name in ('certificate.json', 'failures.json')
    }
    require(manifest['archives'] == expected_archives, 'construction artifact provenance changed')
    require(read_json(ARCHIVE / 'failures.json') == [], 'construction contains failed cases')
    require(manifest['analytic_dependencies'] == [
        'proofs/general_horizon_integer_margins.md',
        'proofs/eventual_layer_construction.md',
    ], 'construction analytical dependencies changed')

    # This older builder-level report checks byte reproduction and refusal of
    # overwrites.  Its claims are not substituted for the independent checker.
    builder_report = read_json(CONSTRUCTION / 'reproduction.json')
    require(builder_report == {
        'schema_version': 1,
        'status': 'PASS',
        'byte_identical': {'certificate.json': True, 'failures.json': True},
        'existing_output_refused_unchanged': True,
        'counts': COUNTS,
        'builder_sha256': expected_sources['experiments/round15_construction/build.py'],
        'certificate_sha256': expected_archives['certificate.json']['sha256'],
    }, 'builder-level reproduction provenance or coverage changed')
    return manifest


def run_builder(destination, started):
    remaining = min(580, 589-(time.perf_counter()-started))
    require(remaining > 0, 'reproduction time budget exhausted')
    return subprocess.run(
        [sys.executable, '-B', str(CONSTRUCTION / 'build.py'),
         '--output-dir', str(destination)],
        cwd=ROOT, capture_output=True, text=True, timeout=remaining, check=True,
    )


def check_coverage(document):
    actual = [{key: model[key] for key in ('m', 'T', 'r', 'q')}
              for model in document['models']]
    expected = [{key: case[key] for key in ('m', 'T', 'r', 'q')}
                for case in expected_cases()]
    require(actual == expected, 'the thirteen triplets at Q and 10Q are not covered exactly')
    require(all(model['root']['bits'] == 80 for model in document['models']),
            'the prescribed root precision changed')


def run(report_path=None):
    started = time.perf_counter()
    if report_path is not None and Path(report_path).exists():
        raise FileExistsError('refusing to overwrite a reproduction report')
    source_hashes, archive_hashes = hashes(SOURCES), hashes(ARCHIVES)
    manifest = check_manifest()
    if report_path is None:
        previous = read_json(BASE / 'reproduction.json')
        require(previous['source_sha256'] == source_hashes
                and previous['archive_sha256'] == archive_hashes,
                'recorded reproduction provenance changed')

    from certificates.eventual_layer_models import verify

    with tempfile.TemporaryDirectory(prefix='finite-causal-round15-') as temporary:
        fresh = Path(temporary) / 'construction'
        builder_run = run_builder(fresh, started)
        for name in ('certificate.json', 'failures.json'):
            require((fresh / name).read_bytes() == (ARCHIVE / name).read_bytes(),
                    'regenerated artifact bytes differ: '+name)
        require(read_json(fresh / 'failures.json') == [], 'regenerated construction has failures')
        regenerated_manifest = read_json(fresh / 'manifest.json')
        require({key: value for key, value in regenerated_manifest.items() if key != 'timings'}
                == {key: value for key, value in manifest.items() if key != 'timings'},
                'regenerated manifest differs outside its timings')

        document = read_json(fresh / 'certificate.json')
        check_coverage(document)
        checked = verify(document)
        require({key: checked[key] for key in VERIFIED_COUNTS} == VERIFIED_COUNTS,
                'independent verification counts changed')
        expected_stdout = {'status': 'PASS', **COUNTS}
        require(json.loads(builder_run.stdout) == expected_stdout,
                'builder result summary differs from the certified coverage')

    require(hashes(SOURCES) == source_hashes and hashes(ARCHIVES) == archive_hashes,
            'source or archive changed during reproduction')
    result = {
        'schema': 'eventual-layer-reproduction-v1',
        'verified': True,
        'python': platform.python_version(),
        'max_simultaneous_computations': 1,
        'process_limit_seconds': 590,
        'seed': None,
        'floating_discovery_rerun': False,
        'source_sha256': source_hashes,
        'archive_sha256': archive_hashes,
        'all_certificate_bytes_identical': True,
        'failure_archive_bytes_identical': True,
        'manifest_identical_except_timings': True,
        'recorded_reproduction_checked': report_path is None,
        **{key: checked[key] for key in VERIFIED_COUNTS},
        'failed_models': 0,
        'covered_triplets': len(TRIPLETS),
        'q_multipliers': list(MULTIPLIERS),
        'scope': (
            'Independent exact checks of compressed feasible weighted models and '
            'deterministic reconstruction. The O(q^-3) estimate concerns the '
            'optimized tensor norm; eventual structural claims depend on the '
            'separately reviewed analytical proofs, not on these finite checks.'
        ),
        'model_check': checked,
        'builder_stdout': builder_run.stdout,
        'elapsed_seconds': time.perf_counter()-started,
    }
    if report_path is not None:
        with Path(report_path).open('x', encoding='utf-8') as stream:
            stream.write(json.dumps(result, indent=2, sort_keys=True)+'\n')
    return result


def deadline(signum, frame):
    raise TimeoutError('round15 reproduction exceeded its 590-second limit')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    signal.signal(signal.SIGALRM, deadline)
    signal.alarm(590)
    try:
        result = run(args.report)
    finally:
        signal.alarm(0)
    print(json.dumps(result, indent=2, sort_keys=True))

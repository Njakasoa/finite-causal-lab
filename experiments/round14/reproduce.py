"""Bounded reproduction of four-round models, small witnesses and exclusions.

Generation is sequential and temporary. Analytical optimality remains a
separate theorem; independent small-witness arithmetic is checked by tests.
"""

import argparse
from contextlib import redirect_stdout
from fractions import Fraction as F
from hashlib import sha256
import io
import json
from pathlib import Path
import platform
import signal
import subprocess
import sys
import tempfile
import time


ROOT = Path(__file__).resolve().parents[2]
BASE = Path(__file__).resolve().parent
MODELS = ROOT/'experiments/round14_models'
SMALL = ROOT/'experiments/round14_small'
SEARCH = ROOT/'experiments/round14_search'
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True

MODEL_PARAMETERS = ((1, 0), (2, 0), (3, 0), (3, 1), (4, 0), (4, 1),
                    (5, 0), (5, 1), (5, 2), (6, 0), (6, 2), (7, 0),
                    (7, 3), (10, 0), (10, 4), (25, 0), (25, 12),
                    (100, 0), (100, 49))
COARSE_SCALES = [10, 30, 50, 100, 300, 1000]
SOURCES = ('experiments/round14/reproduce.py',
           'experiments/round14_models/build.py',
           'certificates/binary_four_round_models.py',
           'experiments/round14_small/derive.py',
           'experiments/round14_search/explore.py',
           'experiments/round14_search/certify.py',
           'experiments/round13_search/explore.py',
           'tests/test_binary_four_round_models.py',
           'tests/test_binary_four_round_small.py',
           'tests/test_binary_four_round_certificates.py')
ARCHIVES = tuple('experiments/round14_models/'+name for name in
                 ('certificate.json', 'manifest.json', 'RESULTS.md'))
ARCHIVES += tuple('experiments/round14_small/'+name for name in
                  ('derivation.json', 'manifest.json', 'RESULTS.md'))
ARCHIVES += tuple('experiments/round14_search/'+name for name in
                  ('certificate.json', 'manifest.json', 'build_diagnostics.json',
                   'exploration_n9.json', 'exploration_n11.json'))
ARCHIVES += tuple('proofs/'+name for name in
                  ('binary_four_round_balance.md', 'binary_four_round_construction.md',
                   'binary_four_round_independent_notes.md', 'binary_four_round_global.md'))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def hashes(names):
    return {name: digest(ROOT/name) for name in names}


def read_json(path):
    return json.loads(path.read_text())


def check_manifests():
    models = read_json(MODELS/'manifest.json')
    require(models['builder_sha256'] == digest(MODELS/'build.py'), 'model builder provenance changed')
    require(models['certificate_sha256'] == digest(MODELS/'certificate.json'), 'model certificate provenance changed')
    require(models['parameters'] == [list(p) for p in MODEL_PARAMETERS], 'model manifest parameters changed')
    require(models['workers'] == 1 and models['bits'] == 96 and models['maximum_seconds'] == 590,
            'model generation limits changed')
    require(models['all_success_gaps_below_2^-96'] is True, 'model precision declaration changed')

    small = read_json(SMALL/'manifest.json')
    require(small['builder_sha256'] == digest(SMALL/'derive.py'), 'small builder provenance changed')
    require(small['derivation_sha256'] == digest(SMALL/'derivation.json'), 'small derivation provenance changed')
    require(small['q_parameters'] == [2, 3] and small['bisection_steps'] == 50
            and small['coarse_scales'] == COARSE_SCALES and small['ascending_limit'] == 150,
            'small search parameters changed')
    require(small['attempts'] == 108 and small['failed_attempts'] == 101
            and small['workers'] == 1 and small['maximum_seconds'] == 590,
            'small search coverage or limits changed')

    search = read_json(SEARCH/'manifest.json')
    expected = {'certificate.json', 'experiments/round14_search/explore.py',
                'experiments/round14_search/certify.py', 'experiments/round13_search/explore.py',
                'experiments/round14_search/exploration_n9.json',
                'experiments/round14_search/exploration_n11.json'}
    require(set(search['sha256']) == expected, 'search manifest coverage changed')
    for name, value in search['sha256'].items():
        path = SEARCH/name if name == 'certificate.json' else ROOT/name
        require(digest(path) == value, 'search provenance changed: '+name)
    dependencies = hashes(('experiments/round14_search/explore.py', 'experiments/round13_search/explore.py'))
    for n in (9, 11):
        exploration = read_json(SEARCH/f'exploration_n{n}.json')
        require(exploration['status'] == 'completed', 'incomplete exploration archive')
        require(exploration['source_sha256'] == dependencies, 'exploration dependency provenance changed')
        require((exploration['result']['n'], exploration['result']['m'], exploration['result']['T']) == (n, 2, 4),
                'exploration parameters changed')
    return models, small, search


def run_builder(script, destination, started):
    remaining = min(580, 589-(time.perf_counter()-started))
    require(remaining > 0, 'reproduction time budget exhausted')
    return subprocess.run([sys.executable, '-B', str(script), '--output-dir', str(destination)],
                          cwd=ROOT, capture_output=True, text=True, timeout=remaining, check=True)


def check_small_coverage(document, manifest):
    # This checks deterministic coverage only. Independent arithmetic is in
    # tests/test_binary_four_round_small.py and is not replaced here.
    require(document['schema'] == 'binary-four-round-small-derivation-v1', 'small schema changed')
    cases = document['cases']
    require([case['q'] for case in cases] == manifest['q_parameters'], 'small q coverage changed')
    attempts = []
    for case, first in zip(cases, (29, 67)):
        require(case['bisection_steps'] == manifest['bisection_steps']
                and case['coarse_scales'] == manifest['coarse_scales']
                and case['ascending_limit'] == manifest['ascending_limit'], 'small parameters changed')
        require([row['scale'] for row in case['coarse_attempts']] == COARSE_SCALES,
                'small coarse attempts missing')
        require([row['scale'] for row in case['ascending_attempts']] == list(range(1, first+1)),
                'small ascending attempts missing')
        require(case['first_success_scale'] == first, 'small first-success scale changed')
        attempts.extend(case['coarse_attempts']+case['ascending_attempts'])
    require(all(type(row['clears_outside_bound']) is bool for row in attempts), 'invalid small attempt status')
    failed = sum(not row['clears_outside_bound'] for row in attempts)
    require(len(attempts) == manifest['attempts'] == 108
            and failed == manifest['failed_attempts'] == 101, 'small attempt counts changed')
    require([row['q'] for row in document['proof_witnesses']] == [1, 2, 3], 'small proof-witness coverage changed')
    return {'attempts': len(attempts), 'failed_attempts': failed, 'proof_witnesses': 3,
            'first_success_scales': [29, 67],
            'scope': 'Deterministic reconstruction and coverage; independent exact mathematical checks are in the test suite.'}


def run(report_path=None):
    started = time.perf_counter()
    if report_path is not None and Path(report_path).exists():
        raise FileExistsError('refusing to overwrite a reproduction report')
    source_hashes, archive_hashes = hashes(SOURCES), hashes(ARCHIVES)
    model_manifest, small_manifest, search_manifest = check_manifests()
    if report_path is None:
        previous = read_json(BASE/'reproduction.json')
        require(previous['source_sha256'] == source_hashes
                and previous['archive_sha256'] == archive_hashes,
                'recorded reproduction provenance changed')
    from certificates.binary_four_round_models import verify as verify_models
    from experiments.round14_search.certify import build, verify as verify_search

    captured = io.StringIO()
    with tempfile.TemporaryDirectory(prefix='finite-causal-round14-') as temporary:
        folder = Path(temporary)
        model_run = run_builder(MODELS/'build.py', folder/'models', started)
        fresh_models = folder/'models/certificate.json'
        require(fresh_models.read_bytes() == (MODELS/'certificate.json').read_bytes(), 'model bytes differ')
        document = read_json(fresh_models)
        model_result = verify_models(document)
        actual = [[case['arithmetic']['q'], case['arithmetic']['u']] for case in document['cases']]
        require(actual == model_manifest['parameters'], 'model parameter coverage changed')
        require((model_result['verified_models'], model_result['kernels_checked'],
                 model_result['constant_words_checked']) == (19, 152, 675), 'model verification counts changed')
        require(F(model_result['max_success_gap']) < F(1, 2**96), 'absolute success gap too large')
        require(F(model_result['max_relative_gap']) < F(1, 2**80), 'relative success gap too large')
        regenerated_model_manifest = read_json(folder/'models/manifest.json')
        for key in ('parameters', 'bits', 'builder_sha256', 'certificate_sha256'):
            require(regenerated_model_manifest[key] == model_manifest[key], 'fresh model provenance differs: '+key)

        small_run = run_builder(SMALL/'derive.py', folder/'small', started)
        fresh_small = folder/'small/derivation.json'
        require(fresh_small.read_bytes() == (SMALL/'derivation.json').read_bytes(), 'small derivation bytes differ')
        small_result = check_small_coverage(read_json(fresh_small), small_manifest)
        regenerated_small_manifest = read_json(folder/'small/manifest.json')
        for key in ('q_parameters', 'bisection_steps', 'coarse_scales', 'ascending_limit',
                    'attempts', 'failed_attempts', 'builder_sha256', 'derivation_sha256'):
            require(regenerated_small_manifest[key] == small_manifest[key], 'fresh small provenance differs: '+key)

        with redirect_stdout(captured):
            certificate = build(output_dir=folder/'search')
        require(certificate.read_bytes() == (SEARCH/'certificate.json').read_bytes(), 'search certificate bytes differ')
        diagnostics_path = folder/'search/build_diagnostics.json'
        require(diagnostics_path.read_bytes() == (SEARCH/'build_diagnostics.json').read_bytes(),
                'search rounding diagnostic bytes differ')
        search_result = verify_search(read_json(certificate))
        require(search_result == search_manifest['verified'], 'search exact checks differ')
        regenerated_search_manifest = read_json(folder/'search/manifest.json')
        for key in ('sha256', 'verified', 'failed_weight_roundings'):
            require(regenerated_search_manifest[key] == search_manifest[key], 'fresh search provenance differs: '+key)
        failed_roundings = sum(1-row['passed'] for case in read_json(diagnostics_path) for row in case['attempts'])
        require(failed_roundings == search_manifest['failed_weight_roundings'] == 68,
                'search failed-rounding coverage changed')

    require(hashes(SOURCES) == source_hashes and hashes(ARCHIVES) == archive_hashes,
            'source or archive changed during reproduction')
    result = {
        'schema': 'binary-four-round-reproduction-v1', 'verified': True,
        'python': platform.python_version(), 'max_simultaneous_computations': 1,
        'process_limit_seconds': 590, 'seed': None, 'floating_discovery_rerun': False,
        'source_sha256': source_hashes, 'archive_sha256': archive_hashes,
        'all_certificate_bytes_identical': True, 'small_derivation_bytes_identical': True,
        'rounding_diagnostic_bytes_identical': True,
        'recorded_reproduction_checked': report_path is None,
        'verified_models': model_result['verified_models'],
        'kernels_checked': model_result['kernels_checked'],
        'constant_words_checked': model_result['constant_words_checked'],
        'success_gap_less_than_2_power_minus_96': True,
        'relative_success_gap_less_than_2_power_minus_80': True,
        'small_attempts': small_result['attempts'], 'small_failed_attempts': small_result['failed_attempts'],
        'small_proof_witnesses': small_result['proof_witnesses'],
        'verified_types': sum(row['verified_types'] for row in search_result),
        'excluded_types': sum(row['excluded_types'] for row in search_result),
        'retained_types': sum(row['retained_types'] for row in search_result),
        'covered_tensors': sum(row['covered_tensors'] for row in search_result),
        'covered_balanced_tensors': sum(row['covered_balanced_tensors'] for row in search_result),
        'failed_weight_roundings': failed_roundings,
        'scope': 'Exact finite models and exclusions; the small derivation is reproduced with coverage checks and independently tested elsewhere. Global optimality and equality of retained optima rely on the separately reviewed analytical proofs.',
        'model_check': model_result, 'small_check': small_result, 'search_check': search_result,
        'model_builder_stdout': model_run.stdout, 'small_builder_stdout': small_run.stdout,
        'search_builder_stdout': captured.getvalue(),
        'elapsed_seconds': time.perf_counter()-started,
    }
    if report_path is not None:
        with Path(report_path).open('x') as stream:
            stream.write(json.dumps(result, indent=2, sort_keys=True)+'\n')
    return result


def deadline(signum, frame):
    raise TimeoutError('round14 reproduction exceeded its 590-second limit')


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

"""Bounded exact reproduction of GH models and four finite classifications."""

import argparse
from contextlib import redirect_stdout
from fractions import Fraction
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
MODELS = ROOT/'experiments/round13_models'
SEARCH = ROOT/'experiments/round13_search'
sys.path.insert(0, str(ROOT))

SOURCES = ('experiments/round13/reproduce.py',
           'experiments/round13_models/build.py',
           'certificates/integer_margin_horizon.py',
           'experiments/round13_search/explore.py',
           'experiments/round13_search/certify.py',
           'tests/test_integer_margin_horizon.py',
           'tests/test_binary_horizon_identities.py',
           'tests/test_binary_horizon_certificates.py')
ARCHIVES = tuple('experiments/round13_models/'+name for name in
                 ('certificate.json', 'manifest.json', 'initial_18/build.py',
                  'initial_18/certificate.json', 'initial_18/manifest.json', 'initial_18/FAILURE.md'))
ARCHIVES += tuple('experiments/round13_search/'+name for name in
                  ('certificate.json', 'manifest.json', 'build_diagnostics.json',
                   'exploration_n5_T4.json', 'exploration_n5_T5.json',
                   'exploration_n7_T4.json', 'exploration_n7_T5.json'))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def hashes(names):
    return {name: sha256((ROOT/name).read_bytes()).hexdigest() for name in names}


def check_manifests():
    manifest = json.loads((MODELS/'manifest.json').read_text())
    require(manifest['builder_sha256'] == sha256((MODELS/'build.py').read_bytes()).hexdigest(),
            'model builder provenance changed')
    require(manifest['certificate_sha256'] == sha256((MODELS/'certificate.json').read_bytes()).hexdigest(),
            'model certificate provenance changed')
    old = json.loads((MODELS/'initial_18/manifest.json').read_text())
    for key, name in (('builder_sha256', 'build.py'), ('certificate_sha256', 'certificate.json')):
        require(old[key] == sha256((MODELS/'initial_18'/name).read_bytes()).hexdigest(),
                'initial run provenance changed')
    search = json.loads((SEARCH/'manifest.json').read_text())
    expected = {'certificate.json', 'experiments/round13_search/explore.py',
                'experiments/round13_search/certify.py'}
    expected.update('experiments/round13_search/exploration_n'+str(n)+'_T'+str(t)+'.json'
                    for n, t in ((5, 4), (5, 5), (7, 4), (7, 5)))
    require(set(search['sha256']) == expected, 'search manifest coverage changed')
    for name, digest in search['sha256'].items():
        path = SEARCH/name if name == 'certificate.json' else ROOT/name
        require(sha256(path.read_bytes()).hexdigest() == digest, 'search provenance changed: '+name)
    return manifest, search


def run(report_path=None):
    started = time.perf_counter()
    source_hashes, archive_hashes = hashes(SOURCES), hashes(ARCHIVES)
    model_manifest, search_manifest = check_manifests()
    if report_path is None:
        previous = json.loads((BASE/'reproduction.json').read_text())
        require(previous['source_sha256'] == source_hashes and previous['archive_sha256'] == archive_hashes,
                'recorded reproduction provenance changed')
    from certificates.integer_margin_horizon import verify as verify_models
    from experiments.round13_search.certify import build, verify as verify_search
    captured = io.StringIO()
    with tempfile.TemporaryDirectory(prefix='finite-causal-round13-') as temporary:
        folder = Path(temporary)
        generated = subprocess.run([sys.executable, '-B', str(MODELS/'build.py'),
                                    '--output-dir', str(folder/'models')],
                                   cwd=ROOT, capture_output=True, text=True, timeout=580, check=True)
        fresh = folder/'models/certificate.json'
        require(fresh.read_bytes() == (MODELS/'certificate.json').read_bytes(), 'model bytes differ')
        document = json.loads(fresh.read_text())
        model_result = verify_models(document)
        actual = [[c['labels'], c['states'], c['horizon']] for c in document['cases']]
        require(actual == model_manifest['parameters'] and len(actual) == 19, 'model parameter coverage changed')
        require(all(Fraction(c['success_gap']) < Fraction(1, 2**80) for c in document['cases']),
                'model success bracket too wide')
        with redirect_stdout(captured):
            certificate = build(output_dir=folder/'search')
        require(certificate.read_bytes() == (SEARCH/'certificate.json').read_bytes(), 'search bytes differ')
        require((folder/'search/build_diagnostics.json').read_bytes() == (SEARCH/'build_diagnostics.json').read_bytes(),
                'rounding diagnostic bytes differ')
        search_result = verify_search(json.loads(certificate.read_text()))
        require(search_result == search_manifest['verified'], 'search exact checks differ')
    require(hashes(SOURCES) == source_hashes and hashes(ARCHIVES) == archive_hashes,
            'source or archive changed during reproduction')
    result = {
        'schema': 'general-horizon-reproduction-v1', 'verified': True,
        'python': platform.python_version(), 'max_simultaneous_computations': 1,
        'process_limit_seconds': 590, 'seed': None, 'floating_discovery_rerun': False,
        'source_sha256': source_hashes, 'archive_sha256': archive_hashes,
        'all_certificate_bytes_identical': True, 'rounding_diagnostic_bytes_identical': True,
        'recorded_reproduction_checked': report_path is None,
        'verified_models': model_result['verified_models'],
        'kernels_checked': model_result['kernels_checked'],
        'constant_words_checked': model_result['constant_words_checked'],
        'success_gap_less_than_2_power_minus_80': True,
        'verified_types': sum(row['verified_types'] for row in search_result),
        'excluded_types': sum(row['excluded_types'] for row in search_result),
        'retained_types': sum(row['retained_types'] for row in search_result),
        'covered_tensors': sum(row['covered_tensors'] for row in search_result),
        'covered_balanced_multisets': sum(row['covered_balanced_multisets'] for row in search_result),
        'scope': 'Exact finite witnesses and exclusions; general optimality and retained-orbit ties rely on the separately reviewed analytical proofs.',
        'model_check': model_result, 'search_check': search_result,
        'builder_stdout': generated.stdout, 'search_builder_stdout': captured.getvalue(),
        'elapsed_seconds': time.perf_counter()-started,
    }
    if report_path is not None:
        with Path(report_path).open('x') as stream:
            stream.write(json.dumps(result, indent=2, sort_keys=True)+'\n')
    return result


def deadline(signum, frame):
    raise TimeoutError('round13 reproduction exceeded its 590-second limit')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    signal.signal(signal.SIGALRM, deadline)
    signal.alarm(590)
    result = run(args.report)
    signal.alarm(0)
    print(json.dumps(result, indent=2, sort_keys=True))

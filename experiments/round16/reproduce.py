"""Bounded regeneration and independent checking of round16 rational controls."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import platform
import shutil
import signal
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[2]
BASE = Path(__file__).resolve().parent
DATA = ROOT/'experiments/round16_counterexamples'
CG = ROOT/'experiments/round16_commensurate'
CG_CASES = ((2,4,1),(2,6,1),(2,8,1),(2,10,1),(3,3,1),(3,3,2),(3,9,1),
            (4,4,1),(4,4,2),(4,8,1),(5,5,1),(5,5,2),(5,10,1),(6,6,1),
            (6,3,2),(8,4,2),(8,4,4),(9,3,3),(10,5,4),(12,8,3))
CG_BRANCHES = {'exact_f_zero':3, 'odd_M':8, 'even_M_even_t0':3, 'even_M_odd_t0':6}
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True
SOURCES = (
    'experiments/round16/reproduce.py',
    'experiments/round16_counterexamples/build.py',
    'certificates/integer_gap_limits.py',
    'tests/test_integer_gap_limits.py',
    'experiments/round16_commensurate/build.py',
    'certificates/commensurate_gap.py',
    'tests/test_commensurate_gap.py',
)
ARCHIVES = (
    'experiments/round16_counterexamples/certificate.json',
    'experiments/round16_counterexamples/manifest.json',
    'experiments/round16_counterexamples/RESULTS.md',
    'proofs/integer_gap_limit.md',
    'proofs/integer_gap_variational_construction.md',
    'proofs/integer_gap_variational_counterexamples.md',
    'proofs/integer_gap_limit_review.md',
    'literature/round16.md',
    'proofs/commensurate_integer_gap.md',
    'proofs/commensurate_integer_gap_review.md',
    'experiments/round16_commensurate/archive/certificate.json',
    'experiments/round16_commensurate/archive/failures.json',
    'experiments/round16_commensurate/archive/manifest.json',
    'experiments/round16_commensurate/RESULTS.md',
)
COUNTS = {'primary_controls': 3, 'finite_boundary_controls': 2,
          'divergent_boundary_controls': 1, 'ternary_upper_patterns': 21}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def hashes(names):
    return {name: digest(ROOT/name) for name in names}


def read(path):
    return json.loads(path.read_text())


def run(report=None):
    started = time.perf_counter()
    if report is not None and Path(report).exists():
        raise FileExistsError('refusing to overwrite a reproduction report')
    source_hashes, archive_hashes = hashes(SOURCES), hashes(ARCHIVES)
    if report is None:
        previous = read(BASE/'reproduction.json')
        require(previous['source_sha256'] == source_hashes
                and previous['archive_sha256'] == archive_hashes, 'recorded provenance changed')
    manifest = read(DATA/'manifest.json')
    require(manifest['schema_version'] == 1 and manifest['status'] == 'PASS', 'manifest status')
    require(manifest['processes'] == 1 and manifest['time_limit_seconds'] == 590, 'calculation limits')
    require({key: manifest[key] for key in COUNTS} == COUNTS, 'manifest coverage')
    require(manifest['sources'] == {'build.py': digest(DATA/'build.py')}, 'builder provenance')
    require(manifest['archives'] == {'certificate.json': digest(DATA/'certificate.json')}, 'archive provenance')
    from certificates.integer_gap_limits import verify
    with tempfile.TemporaryDirectory(prefix='finite-causal-round16-') as temporary:
        fresh = Path(temporary)
        shutil.copyfile(DATA/'build.py', fresh/'build.py')
        result = subprocess.run([sys.executable, '-B', str(fresh/'build.py')], cwd=ROOT,
                                capture_output=True, text=True, timeout=580, check=True)
        require((fresh/'certificate.json').read_bytes() == (DATA/'certificate.json').read_bytes(),
                'regenerated certificate differs byte-for-byte')
        generated = read(fresh/'manifest.json')
        require(json.loads(result.stdout) == generated, 'builder output differs from manifest')
        require({k: v for k, v in generated.items() if k != 'elapsed_seconds'}
                == {k: v for k, v in manifest.items() if k != 'elapsed_seconds'},
                'regenerated manifest differs outside duration')
        checked = verify(read(fresh/'certificate.json'))
    cg_manifest = read(CG/'archive/manifest.json')
    require(cg_manifest['status'] == 'PASS' and cg_manifest['time_limit_seconds'] == 590
            and cg_manifest['maximum_simultaneous_calculations'] == 1, 'CG status or limits')
    require(cg_manifest['parameters'] == [list(row) for row in CG_CASES], 'CG parameter coverage')
    require(cg_manifest['counts'] == {
        'requested_models':20, 'built_models':20, 'failures':0,
        'dominant_cells':103, 'lower_cells':56, 'upper_cells':114,
        'seed_labels':170, 'vertices':556, 'parity_branches':CG_BRANCHES}, 'CG counts')
    require(cg_manifest['sources'] == {'experiments/round16_commensurate/build.py':digest(CG/'build.py')},
            'CG builder provenance')
    require(cg_manifest['archives'] == {
        name: {'sha256':digest(CG/'archive'/name), 'bytes':(CG/'archive'/name).stat().st_size}
        for name in ('certificate.json','failures.json')}, 'CG archive provenance')
    require(read(CG/'archive/failures.json') == [], 'CG failed cases')
    from certificates.commensurate_gap import verify as verify_cg
    with tempfile.TemporaryDirectory(prefix='finite-causal-round16-cg-') as temporary:
        fresh = Path(temporary)/'construction'
        remaining = 589-(time.perf_counter()-started)
        require(remaining > 0, 'round16 time budget exhausted')
        generated = subprocess.run([sys.executable, '-B', str(CG/'build.py'), '--output-dir', str(fresh)],
                                   cwd=ROOT, capture_output=True, text=True, timeout=min(580,remaining), check=True)
        for name in ('certificate.json','failures.json'):
            require((fresh/name).read_bytes() == (CG/'archive'/name).read_bytes(), 'CG bytes differ: '+name)
        fresh_manifest = read(fresh/'manifest.json')
        require({k:v for k,v in fresh_manifest.items() if k != 'timings'}
                == {k:v for k,v in cg_manifest.items() if k != 'timings'}, 'CG manifest differs')
        require(json.loads(generated.stdout) == {'status':'PASS', **cg_manifest['counts']}, 'CG builder summary')
        document = read(fresh/'certificate.json')
        require([(row['m'],row['T'],row['r']) for row in document['models']] == list(CG_CASES), 'CG cases differ')
        cg_checked = verify_cg(document)
    require(cg_checked['verified_models'] == 20 and cg_checked['parity_branches'] == CG_BRANCHES
            and cg_checked['total_dominant_cells'] == 103 and cg_checked['total_seed_cells'] == 170,
            'CG independent coverage')
    require(checked['verified'] and checked['finite_controls'] == 5
            and checked['primary_controls'] == 3 and checked['divergent_controls'] == 1
            and checked['upper_patterns'] == 21, 'independent coverage')
    require(hashes(SOURCES) == source_hashes and hashes(ARCHIVES) == archive_hashes,
            'protected files changed during reproduction')
    output = {
        'schema': 'integer-gap-limit-reproduction-v1', 'verified': True,
        'python': platform.python_version(), 'source_sha256': source_hashes,
        'archive_sha256': archive_hashes, 'all_certificate_bytes_identical': True,
        'manifest_identical_except_duration': True,
        'recorded_reproduction_checked': report is None,
        'max_simultaneous_computations': 1, 'process_limit_seconds': 590,
        'seed': None, 'floating_discovery_rerun': False,
        **{key: checked[key] for key in ('finite_controls', 'primary_controls',
                                         'divergent_controls', 'upper_patterns', 'primary_constants')},
        'commensurate_models': cg_checked['verified_models'],
        'commensurate_dominant_cells': cg_checked['total_dominant_cells'],
        'commensurate_seed_cells': cg_checked['total_seed_cells'],
        'commensurate_parity_branches': cg_checked['parity_branches'],
        'commensurate_check': cg_checked,
        'scope': checked['scope'], 'elapsed_seconds': time.perf_counter()-started,
    }
    if report is not None:
        with Path(report).open('x') as stream:
            stream.write(json.dumps(output, indent=2, sort_keys=True)+'\n')
    return output


def deadline(signum, frame):
    raise TimeoutError('round16 reproduction exceeded 590 seconds')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path)
    arguments = parser.parse_args()
    signal.signal(signal.SIGALRM, deadline)
    signal.alarm(590)
    try:
        output = run(arguments.report)
    finally:
        signal.alarm(0)
    print(json.dumps(output, indent=2, sort_keys=True))

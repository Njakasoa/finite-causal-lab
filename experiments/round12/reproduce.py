"""One-process, bounded reproduction of the frozen dense T=3 certificates.

Checks source/archive provenance, rebuilds only in a temporary directory,
compares exact bytes, then independently reruns the integer verifier.
"""

import argparse
from contextlib import redirect_stdout
from hashlib import sha256
import io
import json
from math import comb
from pathlib import Path
import platform
import signal
import sys
import tempfile
import time


ROOT=Path(__file__).resolve().parents[2]
BASE=Path(__file__).resolve().parent
SEARCH=ROOT/'experiments/round12_search'
sys.path.insert(0,str(ROOT))

SOURCES=('experiments/round12/reproduce.py',
         'experiments/round12_search/certify.py',
         'experiments/round12_search/explore.py',
         'experiments/round11_counterexamples/certify.py',
         'experiments/round11_counterexamples/explore.py',
         'tests/test_binary_three_round_certificates.py')
ARCHIVES=('experiments/round12_search/certificate.json',
          'experiments/round12_search/exploration_n9.json',
          'experiments/round12_search/exploration_n11.json',
          'experiments/round12_search/exploration_n13.json',
          'experiments/round12_search/build_diagnostics.json',
          'experiments/round12_search/manifest.json')


def hashes(names):
    return {name:sha256((ROOT/name).read_bytes()).hexdigest() for name in names}


def check_frozen_manifest():
    manifest=json.loads((SEARCH/'manifest.json').read_text())
    expected_names={'certificate.json',
                    'experiments/round11_counterexamples/certify.py',
                    'experiments/round11_counterexamples/explore.py',
                    'experiments/round12_search/certify.py',
                    'experiments/round12_search/explore.py',
                    'experiments/round12_search/exploration_n9.json',
                    'experiments/round12_search/exploration_n11.json',
                    'experiments/round12_search/exploration_n13.json'}
    if set(manifest['source_sha256']) != expected_names:
        raise ValueError('round12 frozen manifest coverage changed')
    for name,expected in manifest['source_sha256'].items():
        path=SEARCH/name if name=='certificate.json' else ROOT/name
        if sha256(path.read_bytes()).hexdigest()!=expected:
            raise ValueError('round12 frozen dependency changed: '+name)
    return manifest


def run(report_path=None):
    started=time.perf_counter()
    source_hashes,archive_hashes=hashes(SOURCES),hashes(ARCHIVES)
    frozen_manifest=check_frozen_manifest()
    if report_path is None:
        previous=json.loads((BASE/'reproduction.json').read_text())
        if previous['source_sha256']!=source_hashes or previous['archive_sha256']!=archive_hashes:
            raise ValueError('round12 recorded provenance changed')
    # Import only after verifying the frozen verifier and its exact dependency.
    from experiments.round12_search.certify import build, verify
    captured=io.StringIO()
    with tempfile.TemporaryDirectory(prefix='finite-causal-round12-') as temporary:
        build_started=time.perf_counter()
        with redirect_stdout(captured):
            fresh=build(output_dir=temporary)
        build_seconds=time.perf_counter()-build_started
        if fresh.read_bytes()!=(SEARCH/'certificate.json').read_bytes():
            raise ValueError('round12 regenerated certificate differs')
        if (Path(temporary)/'build_diagnostics.json').read_bytes()!=(SEARCH/'build_diagnostics.json').read_bytes():
            raise ValueError('round12 regenerated exact-rounding diagnostics differ')
        # This call reads only the completed certificate and uses exact powers;
        # it does not trust build()'s return value or its internal verification.
        verification_started=time.perf_counter()
        verified=verify(json.loads(fresh.read_text()))
        verification_seconds=time.perf_counter()-verification_started
    if verified!=frozen_manifest['verified']:
        raise ValueError('round12 exact results differ from frozen manifest')
    if hashes(SOURCES)!=source_hashes or hashes(ARCHIVES)!=archive_hashes:
        raise ValueError('round12 source or archive changed during reproduction')
    covered_tensors=sum(comb(n+7,7) for n in (9,11,13))
    if covered_tensors!=120784:
        raise ValueError('round12 raw tensor coverage changed')
    report={'schema':'binary-three-round-reproduction-v1','verified':True,
            'python':platform.python_version(),'workers':1,'process_limit_seconds':590,
            'seed':None,'floating_discovery_rerun':False,
            'frozen_manifest_checked':True,'recorded_reproduction_checked':report_path is None,
            'source_sha256':source_hashes,'archive_sha256':archive_hashes,
            'certificate_bytes_identical':True,'diagnostic_bytes_identical':True,
            'verified_types':sum(row['verified_types'] for row in verified),
            'excluded_types':sum(row['excluded_types'] for row in verified),
            'covered_tensors':covered_tensors,
            'finite_optimal_calendar_orbits':len(verified),
            'scope':'Three finite calendar classifications, not a universal theorem or a closed success formula.',
            'steps':['check frozen SHA-256 dependencies',
                     'build(output_dir=TemporaryDirectory) from frozen discovery archives',
                     'compare certificate and diagnostic bytes',
                     'verify regenerated certificate using exact integer powers',
                     'check all protected source and archive hashes again'],
            'build_stdout':captured.getvalue(),'independent_check':verified,
            'build_seconds':build_seconds,'verification_seconds':verification_seconds,
            'elapsed_seconds':time.perf_counter()-started}
    if report_path is not None:
        with Path(report_path).open('x') as stream:
            stream.write(json.dumps(report,indent=2,sort_keys=True)+'\n')
    return report


def deadline(signum,frame):
    raise TimeoutError('round12 reproduction exceeded its 590-second process limit')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report',type=Path)
    args=parser.parse_args()
    signal.signal(signal.SIGALRM,deadline)
    signal.alarm(590)
    result=run(args.report)
    signal.alarm(0)
    print(json.dumps(result,indent=2,sort_keys=True))

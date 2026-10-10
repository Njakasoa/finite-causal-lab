"""Regenerate in temporary storage, compare bytes, then verify independently."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import platform
import subprocess
import sys
from tempfile import TemporaryDirectory
import time

sys.dont_write_bytecode=True
BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[1]
SOURCES=[BASE/name for name in ('build.py','discover.py','audit.py','gap.py','gap_audit.py','reproduce.py')]
SOURCES.extend(ROOT/'certificates'/name for name in ('four_state_spectrum.py','rounded_spectral_gap.py'))
ARCHIVES=[BASE/name for name in ('certificate.json','gap_certificate.json')]
DISCOVERY=[BASE/name for name in ('discovery.json','timings.json','audit_results.json','gap_timings.json','gap_audit_results.json')]


def hashes(paths):
    return {str(path.relative_to(ROOT)):sha256(path.read_bytes()).hexdigest() for path in paths}


def run(report_path=None):
    start=time.monotonic()
    sources,archives,discovery=hashes(SOURCES),hashes(ARCHIVES),hashes(DISCOVERY)
    if report_path is None:
        expected=json.loads((BASE/'reproduction.json').read_text())
        if (expected['source_sha256']!=sources or expected['archive_sha256']!=archives
                or expected['discovery_sha256']!=discovery):
            raise ValueError('Round8 provenance differs')
    from .build import build
    from .gap import build as gap
    with TemporaryDirectory(prefix='finite-causal-round8-') as directory:
        for archive,builder in zip(ARCHIVES,(build,gap)):
            target=Path(directory)/archive.name
            target.write_text(json.dumps(builder(),indent=2,sort_keys=True)+'\n')
            if target.read_bytes()!=archive.read_bytes():
                raise ValueError('Round8 deterministic certificate differs: '+archive.name)
    commands=[]
    checks=[]
    for checker,archive in zip(('four_state_spectrum.py','rounded_spectral_gap.py'),ARCHIVES):
        command=[sys.executable,'-B',str(ROOT/'certificates'/checker),str(archive)]
        commands.append(command)
        process=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,timeout=600)
        if process.returncode:
            raise ValueError(process.stdout+process.stderr)
        checks.append(json.loads(process.stdout))
    independent,gap_check=checks
    if hashes(SOURCES)!=sources or hashes(ARCHIVES)!=archives or hashes(DISCOVERY)!=discovery:
        raise ValueError('Round8 files changed during reproduction')
    report={'schema':'four-state-reproduction-v1','verified':True,'verified_cases':0,
            'verified_global_matrix_optima':independent['verified_global_matrix_optima'],
            'covered_integer_matrices':independent['covered_integer_matrices'],
            'enumerated_fixed_margin_matrices':independent['enumerated_fixed_margin_matrices'],
            'verified_rounded_gap_instances':gap_check['verified_rounded_gap_instances'],
            'python':platform.python_version(),'workers':1,'seed':None,
            'elapsed_seconds':time.monotonic()-start,'source_sha256':sources,'archive_sha256':archives,
            'discovery_sha256':discovery,'provenance_checked':report_path is None,
            'commands':commands,'independent_check':independent,'independent_gap_check':gap_check,
            'scope':'Three exact matrix optima and five rounded-gap constructions; no new operational transducer model is counted.'}
    if report_path is not None:
        Path(report_path).write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    return report


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--report',type=Path)
    args=parser.parse_args()
    print(json.dumps(run(args.report),indent=2,sort_keys=True))

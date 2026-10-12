"""One sequential local replay of IC78 with exact canonical comparisons."""
import argparse
from contextlib import redirect_stdout
import hashlib
import json
from pathlib import Path
import signal
import time

from .discover_margin_certificates import run as discover
from .finite_profile_reduction import run as reduce
from .tighten_finite_bounds import run as tighten
from .check_finite_stationarity import run as stationary

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
IGNORED=frozenset(('elapsed_seconds','input_sha256','source_sha256','code_sha256'))


def scientific(data):
    return {key:value for key,value in data.items() if key not in IGNORED}


def check_manifest():
    path=HERE/'manifest.json';manifest=json.loads(path.read_text())
    mismatches=[]
    for relative,expected in manifest['sha256'].items():
        actual=hashlib.sha256((ROOT/relative).read_bytes()).hexdigest()
        if actual!=expected:mismatches.append(relative)
    assert not mismatches,('manifest mismatch',mismatches)
    return dict(path=str(path),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),files=len(manifest['sha256']))


def reproduce(output):
    started=time.monotonic();manifest=check_manifest()
    folder=output.parent/(output.stem+'_artifacts')
    folder.mkdir(parents=True,exist_ok=False)
    phases=[]
    def phase(name,operation):
        target=folder/name;begin=time.monotonic()
        with (folder/(target.stem+'.log')).open('w') as log,redirect_stdout(log):operation(target)
        actual=json.loads(target.read_text());canonical=json.loads((HERE/name).read_text())
        assert scientific(actual)==scientific(canonical),('scientific records differ',name)
        phases.append(dict(name=name,status='PASS_CANONICAL_SCIENTIFIC_EQUALITY',elapsed_seconds=time.monotonic()-begin,
                           canonical_sha256=hashlib.sha256((HERE/name).read_bytes()).hexdigest(),
                           replay_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
                           records=len(actual['records'])))
        return target
    margins=phase('margin_certificates.json',lambda target:discover(target))
    finite=phase('finite_profile_reduction.json',lambda target:reduce(margins,target,24))
    tightened=phase('tightened_profile_reduction.json',lambda target:tighten(finite,target))
    final=phase('finite_stationarity.json',lambda target:stationary(tightened,target))
    result=dict(status='PASS',scope='Sequential exact IC78 replay; identical scientific records; not a compiled formalization or priority audit',
                parameters=dict(max_seconds=540,one_compute_process=True,all_endpoints_and_singletons=True,
                                declared_zero_mass_cells_remain_tight=True),
                manifest=manifest,phases=phases,final_summary=json.loads(final.read_text())['summary'],
                elapsed_seconds=time.monotonic()-started)
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'reproduction'/'reproduction_verification.json')
    args=parser.parse_args();signal.alarm(540)
    output=args.output
    if output.is_dir() or not output.suffix:output=output/'reproduction_verification.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    reproduce(output)


if __name__=='__main__':main()

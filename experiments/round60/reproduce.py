"""Replay local alignment and fixed-potential stationarity certificates.
The degree-12 implication is analytic and conditional, not a universal bound.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import json
import signal
import subprocess
import sys
import tempfile
import time

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
BASE='8632264f4bc904452130c991c653fa878add620e'

def inventory():
    paths=[]
    for folder in ('round60','round60_rectangles','round60_review','round60_search'):
        paths.extend(p for p in (ROOT/'experiments'/folder).rglob('*')
                     if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc'
                     and not(folder=='round60' and p.name=='reproduction.json'))
    names=subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines()
    paths.extend(ROOT/name for name in names if name.startswith(('experiments/','proofs/'))
                 and name!='experiments/round4/entropy_provenance.json')
    paths.extend(ROOT/name for name in ('reports/round60_review.md','reports/round60_next_steps.md'))
    return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(set(paths))}

def main():
    signal.alarm(540)
    start=time.monotonic()
    parser=argparse.ArgumentParser()
    parser.add_argument('--report',type=Path)
    args=parser.parse_args()
    before=inventory()
    if args.report is None:
        assert before==json.loads((HERE/'reproduction.json').read_text())['sha256']
    manifest=json.loads((ROOT/'experiments/round60_review/manifest.json').read_text())
    assert manifest['status']=='FROZEN_FAVORABLE_EXACT_REVIEW'
    assert manifest['analytical_notes_status']=='PROVED_CONDITIONAL_IMPLICATIONS_ONLY'
    for entry in manifest['owned_files']+manifest['read_dependencies']:
        assert sha256((ROOT/entry['path']).read_bytes()).hexdigest()==entry['sha256'],entry['path']
    checks=[('round60_rectangles','check.py','verification.json'),
            ('round60_rectangles','check_scaled_exposure.py','scaled_exposure_verification.json'),
            ('round60_review','check_scaled_stationarity.py','scaled_stationarity_verification.json')]
    outputs=[]
    with tempfile.TemporaryDirectory(prefix='finite-causal-round60-') as folder:
        for i,(where,script,saved) in enumerate(checks):
            destination=Path(folder)/f'{i}.json'
            subprocess.run([sys.executable,'-B',str(ROOT/'experiments'/where/script),'--output',str(destination)],
                           cwd=ROOT,check=True,capture_output=True,text=True,timeout=120)
            result=json.loads(destination.read_text())
            saved_result=json.loads((ROOT/'experiments'/where/saved).read_text())
            assert {k:v for k,v in result.items() if k!='elapsed_seconds'}=={k:v for k,v in saved_result.items() if k!='elapsed_seconds'}
            outputs.append(result)
    assert [r['count'] for r in outputs[0]['results']]==[5,5,5]
    assert outputs[1]['stationarity_defect_lower_bound']=='151/640'
    assert outputs[1]['no_energy_optimal_completion_of_exposed_face']
    assert outputs[2]['stationarity_defect_lower_bound']=='151/640'
    assert outputs[2]['margin_rank']==6 and outputs[2]['nullity']==1
    assert inventory()==before
    out=dict(status='PASS',scope='Sufficient local alignment criterion and fixed-potential stationarity exclusion; degree12 only conditional',
             scientific_replays=len(outputs),alignment_rectangle_occurrences=15,
             stationarity_defect_lower_bound='151/640',universal_degree_bound=32,
             universal_alignment_proved=False,conditional_degree_bound=12,
             claude_new_calls=0,claude_output_imported=False,
             sha256=before,elapsed_seconds=time.monotonic()-start)
    if args.report:
        args.report.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps(out,indent=2,sort_keys=True))

if __name__=='__main__':
    main()

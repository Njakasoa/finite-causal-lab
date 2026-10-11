"""Exact replay of the positive-ray exclusion; numerical searches are provenance."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
BASE='dbe782d47ee4616ca56df4530f25a2177cd1d8be'
def inventory():
    paths=[]
    for folder in ('round61','round61_ray','round61_review','round61_search'):
        paths.extend(p for p in (ROOT/'experiments'/folder).rglob('*') if p.is_file()
                     and '__pycache__' not in p.parts and p.suffix!='.pyc'
                     and not(folder=='round61' and p.name=='reproduction.json'))
    for name in subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines():
        if name.startswith(('experiments/','proofs/')) and name!='experiments/round4/entropy_provenance.json':
            paths.append(ROOT/name)
    paths.extend(ROOT/name for name in ('reports/round61_review.md','reports/round61_next_steps.md'))
    return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(set(paths))}
def main():
    signal.alarm(540);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path);args=parser.parse_args()
    before=inventory()
    if args.report is None:assert before==json.loads((HERE/'reproduction.json').read_text())['sha256']
    manifest=json.loads((ROOT/'experiments/round61_review/manifest.json').read_text())
    assert manifest['status']=='FROZEN_FAVORABLE_EXACT_REVIEW'
    for entry in manifest['owned_files']+manifest['read_dependencies']:
        assert sha256((ROOT/entry['path']).read_bytes()).hexdigest()==entry['sha256'],entry['path']
    with tempfile.TemporaryDirectory(prefix='finite-causal-round61-') as folder:
        destination=Path(folder)/'verification.json'
        subprocess.run([sys.executable,'-B','-m','experiments.round61_ray.check','--output',str(destination)],cwd=ROOT,check=True,capture_output=True,text=True,timeout=120)
        result=json.loads(destination.read_text());assert result==json.loads((ROOT/'experiments/round61_ray/verification.json').read_text())
        destination2=Path(folder)/'independent.json'
        subprocess.run([sys.executable,'-B','-m','experiments.round61_review.check','--output',str(destination2)],cwd=ROOT,check=True,capture_output=True,text=True,timeout=120)
        independent=json.loads(destination2.read_text());saved=json.loads((ROOT/'experiments/round61_review/verification.json').read_text())
        assert {k:v for k,v in independent.items() if k!='elapsed_seconds'}=={k:v for k,v in saved.items() if k!='elapsed_seconds'}
        assert independent['ray']['contrast_response_gap']=='281/384'
        assert independent['ray']['vertex_counts']==[2,1]
        assert independent['t3_catalogue']['pure_cube_remaining']==[78,79,218,219]

    assert result['status']=='PASS_EXACT_POSITIVE_RAY_EXCLUSION'
    assert result['contrast_response_gap']=='281/384' and result['rational_extremum_certificates']==16
    assert inventory()==before
    out=dict(status='PASS',scope='All positive scales of one CT29 direction; no universal alignment theorem',scientific_replays=2,
             rational_extremum_certificates=16,contrast_response_gap='281/384',excluded_scales='all s>0',
             universal_alignment_proved=False,universal_degree_bound=32,claude_new_calls=0,
             sha256=before,elapsed_seconds=time.monotonic()-start)
    if args.report:args.report.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()

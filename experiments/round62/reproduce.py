"""Replay round62 exact finite checks and the independent margin review."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
BASE='73d82432132de2cc65dfd7ef344cf8cf0111bee3'


def inventory():
    paths=[]
    for folder in ('round62','round62_search','round62_pure_cube','round62_uniform'):
        paths.extend(p for p in (ROOT/'experiments'/folder).rglob('*') if p.is_file()
                     and '__pycache__' not in p.parts and p.suffix!='.pyc'
                     and not(folder=='round62' and p.name=='reproduction.json'))
    for name in subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines():
        if name.startswith(('experiments/','proofs/')) and name!='experiments/round4/entropy_provenance.json':paths.append(ROOT/name)
    paths.extend(ROOT/name for name in ('reports/round62_review.md','reports/round62_next_steps.md'))
    return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(set(paths))}


def stable(doc):return {k:v for k,v in doc.items() if k!='elapsed_seconds'}


def main():
    signal.alarm(540);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path);args=parser.parse_args()
    before=inventory()
    if args.report is None:assert before==json.loads((HERE/'reproduction.json').read_text())['sha256']
    manifest=json.loads((ROOT/'experiments/round62_pure_cube/manifest.json').read_text())
    assert manifest['status']=='FROZEN_FAVORABLE_EXACT_REVIEW'
    for entry in manifest['owned_files']+manifest['read_dependencies']:
        assert sha256((ROOT/entry['path']).read_bytes()).hexdigest()==entry['sha256'],entry['path']
    with tempfile.TemporaryDirectory(prefix='finite-causal-round62-') as folder:
        destination=Path(folder)/'root.json'
        subprocess.run([sys.executable,'-B','-m','experiments.round62.check_root','--output',str(destination)],cwd=ROOT,check=True,capture_output=True,text=True,timeout=180)
        root=json.loads(destination.read_text());assert stable(root)==stable(json.loads((HERE/'root_verification.json').read_text()))
        destination=Path(folder)/'independent.json'
        subprocess.run([sys.executable,'-B','-m','experiments.round62_pure_cube.check','--output',str(destination)],cwd=ROOT,check=True,capture_output=True,text=True,timeout=180)
        independent=json.loads(destination.read_text());assert stable(independent)==stable(json.loads((ROOT/'experiments/round62_pure_cube/verification.json').read_text()))
        destination=Path(folder)/'uniform.json'
        subprocess.run([sys.executable,'-B','-m','experiments.round62_uniform.check','--output',str(destination)],cwd=ROOT,check=True,capture_output=True,text=True,timeout=120)
        uniform=json.loads(destination.read_text());assert stable(uniform)==stable(json.loads((ROOT/'experiments/round62_uniform/verification.json').read_text()))
    assert root['status']=='PASS_ROOT62_REPLAY'
    assert independent['status'].startswith('PASS')
    assert uniform['status']=='PASS_INDEPENDENT_UNIFORM_CARD79' and uniform['coefficients']==256
    assert inventory()==before
    out={'status':'PASS','scope':'Finite exclusion on120CP profiles; uniform stationarity obstruction for card79, both signs',
         'exact_finite_profiles':120,'exact_finite_cards':480,'margin_infeasible':450,'stationary_exclusions':30,
         'uniform_energetic_exclusion_of_four_cards':False,'universal_alignment_proved':False,
         'universal_degree_bound':32,'claude_new_calls':0,'root_scientific_replays':4,
         'independent_replays':2,'uniform_card79_excluded_both_signs':True,'uniform_bernstein_coefficients':256,'sha256':before,'elapsed_seconds':time.monotonic()-start}
    if args.report:args.report.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()

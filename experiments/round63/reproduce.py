"""Replay uniform pure-cube exclusions with independent exact audits."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
BASE='f69554e3454c7e93b9fc3a49db14e23cf9ae567f'


def inventory():
    paths=[]
    for folder in ('round63','round63_gradient','round63_margins','round63_review'):
        paths.extend(p for p in (ROOT/'experiments'/folder).rglob('*') if p.is_file()
                     and '__pycache__' not in p.parts and p.suffix!='.pyc'
                     and not(folder=='round63' and p.name=='reproduction.json'))
    for name in subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines():
        if name.startswith(('experiments/','proofs/')) and name!='experiments/round4/entropy_provenance.json':paths.append(ROOT/name)
    paths.extend(ROOT/name for name in ('reports/round63_review.md','reports/round63_next_steps.md'))
    return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(set(paths))}


def stable(doc):return {k:v for k,v in doc.items() if k!='elapsed_seconds'}


def main():
    signal.alarm(540);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path);args=parser.parse_args()
    before=inventory()
    if args.report is None:assert before==json.loads((HERE/'reproduction.json').read_text())['sha256']
    manifest=json.loads((ROOT/'experiments/round63_margins/manifest.json').read_text())
    assert manifest['status']=='FROZEN_FAVORABLE_EXACT_REVIEW'
    for entry in manifest['owned_files']+manifest['read_dependencies']:
        assert sha256((ROOT/entry['path']).read_bytes()).hexdigest()==entry['sha256'],entry['path']
    specs=[('experiments.round63_margins.check','experiments/round63_margins/verification.json'),
           ('experiments.round63_review.check_transforms','experiments/round63_review/transforms_report.json'),
           ('experiments.round63_review.check_negative78','experiments/round63_review/negative78_report.json'),
           ('experiments.round62_uniform.check','experiments/round62_uniform/verification.json')]
    results=[]
    with tempfile.TemporaryDirectory(prefix='finite-causal-round63-') as folder:
        for i,(module,expected) in enumerate(specs):
            output=Path(folder)/f'check{i}.json'
            subprocess.run([sys.executable,'-B','-m',module,'--output',str(output)],cwd=ROOT,check=True,capture_output=True,text=True,timeout=240)
            result=json.loads(output.read_text());assert stable(result)==stable(json.loads((ROOT/expected).read_text())),module
            assert result['status'].startswith('PASS');results.append(result)
    agent,root,negative,old79=results
    for a,r in zip(agent['cases'],root['cases'][:4]):
        assert (a['index'],a['sign'])==(r['index'],r['sign'])
        assert a['power_polynomial_sha256']==r['polynomial_sha256']
        assert [v['coefficient_sha256'] for v in a['rows']]==[v['coefficient_sha256'] for v in r['rows']]
    assert agent['four_simplices']==83 and root['cases'][-1]['simplices']==6
    assert negative['geometry']['four_simplices']==17 and old79['coefficients']==256
    assert inventory()==before
    out={'status':'PASS','scope':'All four strict pure-cube1000 cards excluded for both signs under IG/CP/PB',
         'uniform_cards':[78,79,218,219],'signed_cases':8,'new_signed_cases':6,
         'new_profile_simplices':106,'new_bernstein_coefficients':1033032,'new_strict_simplex_faces':3286,
         'old_card79_coefficients_replayed':256,'scientific_replays':4,'new_claude_calls':0,
         'uses_finite_profile_grid_as_proof':False,'zero_masses_admitted':True,'singular_matrices_admitted':True,
         'universal_alignment_proved':False,'universal_degree_bound':32,'major_breakthrough_established':False,
         'sha256':before,'elapsed_seconds':time.monotonic()-start}
    if args.report:args.report.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()

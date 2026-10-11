"""Replay all fourteen strict double-link exclusions under IG/CP/PB."""
from pathlib import Path
from hashlib import sha256
import json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent

def stable(doc):return {k:v for k,v in doc.items() if k!='elapsed_seconds'}
def check_manifest():
    manifest=json.loads((HERE/'manifest.json').read_text());assert manifest['status']=='FROZEN_FAVORABLE_EXACT_REVIEW'
    for name,digest in manifest['sha256'].items():assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    return manifest['sha256']
def main():
    signal.alarm(540);start=time.monotonic();before=check_manifest()
    specs=[('experiments.round64_review.check','experiments/round64_review/verification.json'),
           ('experiments.round65_separator.check','experiments/round65_separator/verification.json'),
           ('experiments.round65_analytic.check','experiments/round65_analytic/verification.json')]
    results=[]
    with tempfile.TemporaryDirectory(prefix='finite-causal-round65-') as folder:
        for i,(module,expected) in enumerate(specs):
            output=Path(folder)/f'check{i}.json'
            subprocess.run([sys.executable,'-B','-m',module,'--output',str(output)],cwd=ROOT,check=True,capture_output=True,text=True,timeout=180)
            result=json.loads(output.read_text());assert stable(result)==stable(json.loads((ROOT/expected).read_text())),module
            assert result['status'].startswith('PASS');results.append(result)
    prior,root,independent=results
    assert len(prior['cases'])==14
    assert sum(c['sign_certificate_simplices']for c in prior['cases'])==80
    assert root['simplices']==33 and root['coefficient_slots']==independent['coefficient_total']==54450
    assert root['positive_coefficients']==independent['positive_coefficients']==36143
    assert len(root['rejected_mutations'])==3
    flattened=[(b['branch'],r)for b in root['branches']for r in b['cells']]
    for (branch,left),right in zip(flattened,independent['rows']):
        assert (branch,left['simplex'],left['c'],left['positive_coefficients'])==(right['branch'],right['simplex'],right['c'],right['positive_coefficients'])
    assert len(flattened)==len(independent['rows'])==33
    assert check_manifest()==before
    result={'status':'PASS','uniform_cards':[58,59,116,117,167,196,197],'signed_cases':14,
            'prior_sign_simplices':80,'new_integer_branch_simplices':33,'new_integer_branch_coefficients':54450,
            'new_positive_coefficients':36143,'scientific_replays':3,'rejected_mutations':3,
            'uses_finite_grid_as_proof':False,'zero_masses_admitted':True,'singular_matrices_admitted':True,
            'universal_alignment_proved':False,'universal_degree_bound':32,'major_breakthrough_established':False,
            'sha256':before,'elapsed_seconds':time.monotonic()-start}
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()

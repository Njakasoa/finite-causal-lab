"""Replay milestone69 science after all favorable freezes, in temporary outputs."""
from pathlib import Path
from hashlib import sha256
import json,signal,subprocess,sys,tempfile,time
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def stable(doc):
    return {k:v for k,v in doc.items()if k!='elapsed_seconds'}


def manifest():
    data=json.loads((HERE/'manifest.json').read_text())
    assert data['status']=='FROZEN_FAVORABLE_EXACT_REVIEW'
    for name,digest in data['sha256'].items():
        assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    return data['sha256']


def main():
    signal.alarm(540);started=time.monotonic();before=manifest()
    specs=[('experiments.round69.check_below','experiments/round69/verification_below.json'),
           ('experiments.round69.check_marginal_identities','experiments/round69/verification_marginal_identities.json'),
           ('experiments.round69.check_diagonal_resultant','experiments/round69/verification_diagonal_resultant.json'),
           ('experiments.round69_analytic.check','experiments/round69_analytic/verification.json'),
           ('experiments.round69_analytic.counterexample','experiments/round69_analytic/counterexample_verification.json'),
           ('experiments.round69_construct.check','experiments/round69_construct/verification.json'),
           ('experiments.round69_certificate_review.check','experiments/round69_certificate_review/verification.json')]
    results=[]
    with tempfile.TemporaryDirectory(prefix='finite-causal-round69-')as folder:
        for number,(module,expected)in enumerate(specs):
            output=Path(folder)/f'check{number}.json'
            subprocess.run([sys.executable,'-B','-m',module,'--output',str(output)],cwd=ROOT,
                           check=True,capture_output=True,text=True,timeout=420)
            result=json.loads(output.read_text())
            assert result['status'].startswith('PASS'),module
            assert stable(result)==stable(json.loads((ROOT/expected).read_text())),module
            results.append(result)
    root,margins,diagonal,analytic,counterexample,construct,independent=results
    for key in('cells','coefficient_slots','positive_coefficients','excluded_faces'):
        assert root[key]==independent[key],key
    assert(root['cells'],root['coefficient_slots'],root['positive_coefficients'],root['excluded_faces'])==(290,1133550,936124,1102)
    assert margins['identity_count']==8 and diagonal['coefficient_count']==35 and diagonal['inverse_basis_identity']
    assert diagonal['minimum_coefficient']=='1701/64'
    assert analytic['margin_coefficient_checks']==336
    assert construct['counters']['marginally_feasible_cases']==97
    assert construct['diagonal']['bernstein_slots']==35 and construct['diagonal']['minimum_bernstein']=='1701/64'
    assert construct['diagonal']['strict_positive'] and construct['diagonal']['no_stationary_a_for_any_t']
    assert counterexample['soft_AH_minus_SH']=='-299/1760'
    assert independent['inverse_basis_identities']==290 and independent['arithmetic_exceptional_faces']==0
    flattened=[(case,cell)for case in root['cases']for cell in case['cells']]
    assert len(flattened)==len(independent['rows'])==290
    for(case,left),right in zip(flattened,independent['rows']):
        for key in('index','sign','eh','lh','order'):assert case[key]==right[key],key
        for key in('number','simplex','orientation','coefficient_slots','positive_coefficients','rational_coefficient_sha256'):
            assert left[key]==right[key],(case['index'],case['sign'],key)
        for lf,rf in zip(left['excluded_faces_by_v_endpoint'],right['excluded_faces_by_v_endpoint']):
            assert[row['face']for row in lf]==[row['face']for row in rf]
    assert manifest()==before
    out={'status':'PASS','remaining_contexts':[[114,-1,1,0,1],[114,1,1,0,1],[115,1,1,0,1]],
         'remaining_contexts_require_l_not_equal_r':True,'signed_contexts_certified':14,
         'profile_cells':290,'coefficient_slots':1133550,'positive_coefficients':936124,
         'excluded_faces':1102,'arithmetic_exceptional_faces':0,'uniform_diagonal_coefficients':35,
         'diagonal_minimum_bernstein':'1701/64','scientific_replays':len(specs),
         'zero_masses_admitted':True,'singular_matrices_admitted':True,
         'universal_alignment_proved':False,'universal_degree_bound':32,'maximum_certified_degree':6,
         'major_breakthrough_established':False,'claude68_launched_at_freeze':False,
         'claude_specific_payload_approval_pending_at_freeze':True,'claude_timeout_seconds':3600,
         'sha256':before,'elapsed_seconds':time.monotonic()-started}
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()

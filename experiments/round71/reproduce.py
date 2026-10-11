"""Replay milestone71 after favorable scientific freezes, in temporary files."""
from pathlib import Path
from hashlib import sha256
import json,signal,subprocess,sys,tempfile,time
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
SPECS=(
 ('experiments.round71.check','experiments/round71/verification.json',()),
 ('experiments.round71.check_normal_model','experiments/round71/normal_model_verification.json',()),
 ('experiments.round71_analytic.export_model','experiments/round71_analytic/model.json',()),
 ('experiments.round71_analytic.check_signs','experiments/round71_analytic/signs_verification.json',()),
 ('experiments.round71_construct.check','experiments/round71_construct/verification.json',()),
 ('experiments.round71_review.check','experiments/round71_review/verification.json',
   ('--root-verification',str(ROOT/'experiments/round71/verification.json'))),
 ('experiments.round71_review.separator_check','experiments/round71_review/separator_verification.json',()),
 ('experiments.round71_review.probe','experiments/round71_review/probe.json',()))

def stable(doc):return {k:v for k,v in doc.items()if k!='elapsed_seconds'}

def manifest():
    data=json.loads((HERE/'manifest.json').read_text())
    assert data['status']=='FROZEN_FAVORABLE_EXACT_REVIEW'
    for name,digest in data['sha256'].items():
        assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    return data['sha256']

def main():
    signal.alarm(540);started=time.monotonic();before=manifest();results=[]
    with tempfile.TemporaryDirectory(prefix='finite-causal-round71-')as folder:
        for number,(module,expected,extra)in enumerate(SPECS):
            output=Path(folder)/f'check{number}.json'
            result=subprocess.run([sys.executable,'-B','-m',module,*extra,'--output',str(output)],
                cwd=ROOT,check=True,capture_output=True,text=True,timeout=420)
            doc=json.loads(output.read_text())
            assert stable(doc)==stable(json.loads((ROOT/expected).read_text())),module
            results.append(doc)
    root,normal,model,analytic,construct,independent,separators,pilot=results
    assert root['status']=='PASS_EXACT_INTEGER_PROFILE_REDUCTION_114_MINUS'
    assert (root['cells'],root['coefficient_slots'],root['positive_coefficients'],root['excluded_faces'])==(26,130130,67680,126)
    for key in('cells','coefficient_slots','positive_coefficients','excluded_faces'):
        assert root[key]==independent[key],key
    assert independent['inverse_basis_identities']==26 and independent['strict_anchor_faces']==680
    for left,right in zip(root['rows'],independent['rows']):
        for key in('branch','number','simplex','coefficient_slots','positive_coefficients','rational_coefficient_sha256'):
            assert left[key]==right[key],key
        leftfaces=sorted((tuple(r['face']),tuple(r['zero_constraints']))for r in left['excluded_faces'])
        rightfaces=sorted((tuple(r['face']),tuple(r['physical_zero_coordinates']))for r in right['excluded_faces'])
        assert leftfaces==rightfaces
    assert normal['status']=='PASS_EXACT_NORMAL_MODEL_MULTIPLICATION_BACK'and normal['identity_count']==46
    assert model['status']=='EXACT_REPARAMETRIZATION_NO_EXCLUSION'and len(model['cases'])==2
    assert analytic['strict_coefficient_slots']==2340 and len(analytic['old_CP_counterexamples'])==2
    assert len(analytic['rejected_mutations'])==3
    assert construct['boxes']==separators['boxes']==3
    assert construct['coefficient_slots']==construct['positive_coefficients']==2340
    assert separators['coefficient_slots']==separators['positive_coefficients']==2340
    assert separators['inverse_basis_identities']==6 and separators['all_coefficients_strict'] is True
    canonical=ROOT/'experiments/round71_construct/certificate.json'
    digest=sha256(canonical.read_bytes()).hexdigest()
    assert construct['certificate_sha256']==analytic['certificate_sha256']==digest
    comparison=separators['canonical_comparison']
    assert comparison['certificate_sha256']==digest and comparison['coefficients_compared']==2340
    cert=json.loads(canonical.read_text())
    for row,case in zip(construct['rows'],cert['cases']):
        assert row['number']==case['number']and row['k']==case['k']
        for poly in row['rows']:
            assert poly['coefficient_sha256']==case['coefficient_hashes'][poly['name']]
    assert manifest()==before
    output={'status':'PASS','integer_profile_cells':26,'integer_coefficient_slots':130130,
        'integer_positive_coefficients':67680,'integer_excluded_faces':126,
        'integer_anchor_faces':680,'strict_separator_boxes':3,'strict_separator_coefficients':2340,
        'normal_reconstruction_identities':46,'old_negative_Q_CP_profiles_preserved':2,
        'scientific_replays':len(SPECS),'proof_certificate_replays':5,'auxiliary_replays':3,
        'general_114_minus_exclusion_established_under_contract':True,
        'pure_line_labels_excluded_under_contract':[54,55,56,57,114,115,166,194,195],
        'remaining_pure_line_labels_under_contract':[],
        'zero_masses_admitted':True,'singular_matrices_admitted':True,'seven_soft_columns_tight_required':True,
        'universal_alignment_proved':False,'remaining_mixed_labels':42,'remaining_no_circuit_labels':158,
        'universal_degree_bound':32,'maximum_certified_degree':6,'major_breakthrough_established':False,
        'claude71_launched_at_freeze':False,'claude_specific_payload_approval_pending_at_freeze':True,
        'claude_timeout_seconds':3600,'sha256':before,'elapsed_seconds':time.monotonic()-started}
    print(json.dumps(output,indent=2,sort_keys=True))
if __name__=='__main__':main()

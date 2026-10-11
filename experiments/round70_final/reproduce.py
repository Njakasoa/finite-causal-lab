"""Replay milestone70 science after favorable freezes, in temporary outputs."""
from pathlib import Path
from hashlib import sha256
import json,signal,subprocess,sys,tempfile,time
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]

def stable(doc):return {k:v for k,v in doc.items()if k!='elapsed_seconds'}

def manifest():
    data=json.loads((HERE/'manifest.json').read_text());assert data['status']=='FROZEN_FAVORABLE_EXACT_REVIEW'
    for name,digest in data['sha256'].items():assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    return data['sha256']

def main():
    signal.alarm(540);started=time.monotonic();before=manifest()
    specs=[('experiments.round70.check','experiments/round70/verification.json',[]),
      ('experiments.round70.check_negative_points','experiments/round70/negative_points_verification.json',[]),
      ('experiments.round70_analytic.check','experiments/round70_analytic/verification.json',[]),
      ('experiments.round70_analytic.normal_reparam','experiments/round70_analytic/normal_verification.json',[]),
      ('experiments.round70_certificate_review.check','experiments/round70_certificate_review/verification.json',
         ['--candidate',str(ROOT/'experiments/round70/certificate.json')]),
      ('experiments.round70_certificate_review.integer_check','experiments/round70_certificate_review/integer_verification.json',[]),
      ('experiments.round70_certificate_review.derivative_check','experiments/round70_certificate_review/derivative_verification.json',[]),
      ('experiments.round70_certificate_review.pilot_check','experiments/round70_certificate_review/pilot_verification.json',[]),
      ('experiments.round70_construct.check','experiments/round70_construct/verification.json',[]),
      ('experiments.round70_final.point_replay','experiments/round70_construct/point_review.json',[]),
      ('experiments.round70_analytic.reduce_quotient','experiments/round70_analytic/quotient_reduction.json',[]),
      ('experiments.round70_analytic.asymptotic','experiments/round70_analytic/asymptotic.json',[]),
      ('experiments.round70_construct.check_large','experiments/round70_construct/verification_large.json',[])]
    results=[]
    with tempfile.TemporaryDirectory(prefix='finite-causal-round70-')as folder:
        for number,(module,expected,extra)in enumerate(specs):
            output=Path(folder)/f'check{number}.json'
            subprocess.run([sys.executable,'-B','-m',module,*extra,'--output',str(output)],cwd=ROOT,
              check=True,capture_output=True,text=True,timeout=420)
            result=json.loads(output.read_text())
            assert result['status'].startswith(('PASS','PARTIAL','EXACT_SUBSTITUTION','EXACT_EXPANSION')),module
            assert stable(result)==stable(json.loads((ROOT/expected).read_text())),module
            results.append(result)
    root,negative,analytic,normal,independent,integer,derivative,pilot,construct,point,quotient,asymptotic,large=results
    for key in('cells','coefficient_slots','positive_coefficients','excluded_faces'):
        assert root[key]==independent[key],key
    assert(root['cells'],root['coefficient_slots'],root['positive_coefficients'],root['excluded_faces'])==(5,25025,18060,19)
    assert independent['inverse_basis_identities']==5 and independent['strict_anchor_faces']==136
    assert root['arithmetic_exceptional_faces']==independent['arithmetic_exceptional_faces']==0
    assert len(negative['cases'])==2 and all(Fraction(r['Q'])<0 for r in negative['cases'])
    assert analytic['linear_margin_coefficient_checks']==168 and len(analytic['families'])==2
    assert normal['strict_positive_coefficients']==derivative['positive_coefficients']==30
    assert derivative['inverse_basis_identities']==2
    for left,right in zip(normal['cases'],derivative['rows']):
        assert left['k']==right['k'] and left['minimum_coefficient']==right['minimum_coefficient']
        table=left['coefficients_by_v_then_z']
        assert all(table[r['v_index']][r['z_index']]==r['coefficient']for r in right['coefficients'])
    assert integer['strict_cells']==22 and integer['cells']==25 and integer['negative_coefficients']==47
    assert pilot['strict_cells']==33 and pilot['cells']==36 and pilot['negative_coefficients']==17
    assert large['band_profiles']==1900 and large['band_stationary_roots']==large['band_exposure_rejections']==1479
    assert len(large['negative_Q_interior_examples'])==2
    assert construct['resultant_certificates']=={'strict_univariate_bernstein':7918}
    assert point['Q_at_a_1']=='17194453/622080000000'
    for left,right in zip(root['rows'],independent['rows']):
        for key in('index','sign','number','simplex','coefficient_slots','positive_coefficients','rational_coefficient_sha256'):
            assert left[key]==right[key],key
        assert[r['face']for r in left['excluded_faces']]==[r['face']for r in right['excluded_faces']]
    assert manifest()==before
    output={'status':'PASS','signed_contexts_certified':2,'profile_cells':5,'coefficient_slots':25025,
      'positive_coefficients':18060,'excluded_faces':19,'arithmetic_exceptional_faces':0,
      'negative_normal_slope_coefficients':30,'normal_slope_minima':['45','17919/64'],
      'remaining_pure_line_contexts':[[114,-1,1,0,1]],'remaining_requires_l_not_equal_r':True,
      'general_114_minus_exclusion_established':False,'integer_disjunction_branches':5,
      'bounded_zero_root_checks':7918,'bounded_large_band_CP_profiles':1900,'bounded_large_band_rejected_roots':1479,
      'scientific_replays':len(specs),'zero_masses_admitted':True,'singular_matrices_admitted':True,
      'universal_alignment_proved':False,'universal_degree_bound':32,'maximum_certified_degree':6,
      'major_breakthrough_established':False,'claude68_launched_at_freeze':False,
      'claude_specific_payload_approval_pending_at_freeze':True,'claude_timeout_seconds':3600,
      'sha256':before,'elapsed_seconds':time.monotonic()-started}
    print(json.dumps(output,indent=2,sort_keys=True))

from fractions import Fraction
if __name__=='__main__':main()

"""Replay the exact mixed-card certificates, with frozen inputs and output-only writes."""
from pathlib import Path
from hashlib import sha256
import json,signal,subprocess,sys,tempfile,time
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
EXCLUDED=[50,52,53,74,75,76,77,107,108,163,172,173]
SPECS=(
 ('experiments.round72.check_full_stationarity','experiments/round72/full_stationarity_verification.json'),
 ('experiments.round72_analytic.check','experiments/round72_analytic/verification.json'),
 ('experiments.round72_construct.check','experiments/round72_construct/verification.json'),
 ('experiments.round72_review.inventory','experiments/round72_review/inventory.json'),
 ('experiments.round72_review.check','experiments/round72_review/verification.json'),
 ('experiments.round72_review.point_check','experiments/round72_review/points.json'),
 ('experiments.round72_review.exposure_check','experiments/round72_review/exposure_verification.json'),
 ('experiments.round72_review.co_check','experiments/round72_review/co_verification.json'))
def stable(doc):return {k:v for k,v in doc.items() if k!='elapsed_seconds'}
def frozen():
    data=json.loads((HERE/'manifest.json').read_text())
    assert data['status']=='FROZEN_FAVORABLE_EXACT_REVIEW'
    for name,digest in data['sha256'].items():assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    return data['sha256']
def main():
    signal.alarm(540);start=time.monotonic();before=frozen();results=[]
    with tempfile.TemporaryDirectory(prefix='finite-causal-round72-') as folder:
        for number,(module,expected) in enumerate(SPECS):
            output=Path(folder)/f'check{number}.json'
            subprocess.run([sys.executable,'-B','-m',module,'--output',str(output)],cwd=ROOT,check=True,
                           capture_output=True,text=True,timeout=420)
            result=json.loads(output.read_text())
            assert stable(result)==stable(json.loads((ROOT/expected).read_text())),module
            results.append(result)
    full,analytic,construct,inventory,review,points,exposure,co=results
    assert full['explicitly_compared_identities']==2208 and full['mass_numerators']==1344
    assert full['signed_contexts']==review['normalized_signed_contexts']==construct['model_signed_source_contexts']==96
    assert full['physical_signed_contexts']==analytic['physical_signed_contexts']==review['physical_order_signed_contexts']==84
    assert analytic['excluded_labels']==co['labels']==EXCLUDED
    assert inventory['contexts']==80 and inventory['exposure_witnesses']==70 and inventory['exact_t_order_contradictions']==10
    assert exposure['ordered_domains_including_added_diagonals']==98 and exposure['off_support_slack_polynomials']==1372
    assert exposure['coefficient_slots']==6696 and exposure['positive_coefficients']==3682
    assert exposure['identically_zero_additional_slacks']==28
    assert co['category_pair_lower_bounds']==115 and co['coefficient_slots']==176 and co['positive_coefficients']==87
    assert co['conditional_CO_identities_including_both_free_mass_directions']==36 and co['diagonal_direct_obstructions']==12
    assert construct['exact_unique_stationary_roots_certified']==construct['exact_roots_necessarily_rejected']==9
    assert construct['exact_roots_in_physical_angular_square']==5 and construct['exact_roots_rejected_by_angular_domain']==4
    # Canonical polynomial and all mass-numerator hashes are compared by key, never by sampled values.
    r={(row['index'],row['sign'],tuple(row['context'])):row for row in full['rows']}
    for row in construct['rows']:
        other=r[(row['index'],row['sign'],tuple(row['context']))]
        assert row['polynomial_sha256']==other['polynomial_hashes']
        assert row['mass_numerator_sha256']==other['mass_numerator_hashes']
    assert frozen()==before
    out={'status':'PASS','scientific_replays':len(SPECS),'mixed_labels_excluded':EXCLUDED,
         'remaining_mixed_labels':30,'remaining_outside_alignment_mixed_labels':26,
         'remaining_alignment_compatible_labels':[113,161,164,165],
         'model_signed_contexts':96,'physical_signed_contexts':84,'mass_numerators':1344,
         'full_identities':2208,'support_domains':98,'off_support_slacks':1372,
         'support_bernstein_coefficients':6696,'support_positive_coefficients':3682,
         'diagonal_extra_columns_routed_to_DL65':28,'category_pair_bounds':115,
         'conditional_CO_identities':36,'bounded_exact_roots_rejected':9,'root_search_complete':False,
         'zero_masses_admitted':True,'singular_matrices_admitted':True,'seven_soft_columns_jointly_tight_required':True,
         'universal_alignment_proved':False,'remaining_no_circuit_labels':158,
         'universal_degree_bound':32,'maximum_certified_degree':6,'major_breakthrough_established':False,
         'compiled_formalization':False,'claude72_launched':False,'claude_precise_prompt68_approval_pending':True,
         'claude_timeout_seconds':3600,'sha256':before,'elapsed_seconds':time.monotonic()-start}
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()

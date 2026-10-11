"""Replay every new exact74 check in temporary outputs; no discovery scans."""
from pathlib import Path
from hashlib import sha256
import json,signal,subprocess,sys,tempfile,time
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
def frozen():
    data=json.loads((HERE/'manifest.json').read_text());assert data['status']=='FROZEN_REVIEWED_MIXED_MASS_OBSTRUCTIONS'
    for name,digest in data['sha256'].items():assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    return data['sha256']
def stable(value):
    if isinstance(value,dict):return {k:stable(v) for k,v in value.items() if k!='elapsed_seconds'}
    if isinstance(value,list):return [stable(v) for v in value]
    return value
def main():
    signal.alarm(540);start=time.monotonic();before=frozen();checks=[]
    tasks=(('experiments.round74_analytic.check_margin_certificate','experiments/round74_analytic/margin_verification.json'),
           ('experiments.round74_analytic.check_companion_witness','experiments/round74_analytic/companion_witness_verification.json'),
           ('experiments.round74_construct.check','experiments/round74_construct/verification.json'),
           ('experiments.round74_review.check','experiments/round74_review/verification.json'),
           ('experiments.round74_review.exposure','experiments/round74_review/exposure_verification.json'),
           ('experiments.round74_review.mutations','experiments/round74_review/mutation_verification.json'),
           ('experiments.round74.check_margin_covectors','experiments/round74/margin_covector_verification.json'),
           ('experiments.round74.check_pb_gauges','experiments/round74/pb_gauge_verification.json'))
    with tempfile.TemporaryDirectory(prefix='finite-causal-round74-') as directory:
        for number,(module,expected) in enumerate(tasks):
            output=Path(directory)/str(number)/Path(expected).name;output.parent.mkdir()
            destination=output.parent if module.startswith('experiments.round74_review.') else output
            subprocess.run([sys.executable,'-B','-m',module,'--output',str(destination)],cwd=ROOT,check=True,capture_output=True,text=True,timeout=540)
            result=json.loads(output.read_text());assert stable(result)==stable(json.loads((ROOT/expected).read_text())),module
            if module=='experiments.round74_review.check':
                assert (output.parent/'coefficients.json').read_bytes()==(ROOT/'experiments/round74_review/coefficients.json').read_bytes()
            assert result['status'].startswith('PASS');checks.append({'module':module,'status':result['status']})
    assert frozen()==before
    out={'status':'PASS','checks':checks,'actual_checks_replayed':len(checks),'signed_margin_obstructions':10,'fully_excluded_mixed_labels':[144,145],
         'profile_simplices':90,'bernstein_coefficient_slots':329670,'positive_coefficients':310915,'excluded_nonphysical_zero_faces':79,
         'remaining_mixed_labels':28,'remaining_outside_alignment_mixed_labels':24,'remaining_signed_contexts':47,'remaining_outside_alignment_signed_contexts':40,
         'independent_dual_domains':42,'independent_missing_columns_checked':294,'rejected_certificate_mutations':16,
         'independent_physical_gauge_contexts_checked':60,'pb_gauge_check_supplies_new_exclusion':False,
         'claude74_status':'APPROVAL_PENDING_NO_PROCESS_STARTED','claude74_transmitted':False,
         'lean_compiled':False,'universal_alignment_proved':False,'major_breakthrough_established':False,'sha256':before,'elapsed_seconds':time.monotonic()-start}
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()

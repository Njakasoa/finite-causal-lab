"""Replay both constructions and preserve all reviewed scientific artifacts."""
from pathlib import Path
from hashlib import sha256
import json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent

def stable(doc):return{k:v for k,v in doc.items()if k!='elapsed_seconds'}

def check_manifest():
 manifest=json.loads((HERE/'manifest.json').read_text());assert manifest['status']=='FROZEN_FAVORABLE_EXACT_REVIEW'
 for name,digest in manifest['sha256'].items():assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
 return manifest['sha256']

def main():
 signal.alarm(540);start=time.monotonic();before=check_manifest()
 specs=[('experiments.round67_co.check','experiments/round67_co/verification.json'),
        ('experiments.round67_review.check','experiments/round67_review/verification.json'),
        ('experiments.round67_review.check_certificate','experiments/round67_review/certificate_verification.json')]
 results=[]
 with tempfile.TemporaryDirectory(prefix='finite-causal-round67-')as folder:
  for i,(module,expected)in enumerate(specs):
   output=Path(folder)/f'check{i}.json'
   subprocess.run([sys.executable,'-B','-m',module,'--output',str(output)],cwd=ROOT,check=True,capture_output=True,text=True,timeout=180)
   result=json.loads(output.read_text());assert stable(result)==stable(json.loads((ROOT/expected).read_text())),module
   assert result['status'].startswith('PASS');results.append(result)
 root,models,independent=results
 for key in('cells','coefficient_slots','positive_coefficients','excluded_faces'):
  assert root[key]==independent[key],key
 assert(root['cells'],root['coefficient_slots'],root['positive_coefficients'],root['excluded_faces'])==(80,396000,335447,293)
 assert len(models['cases'])==3 and len(root['rejected_mutations'])==3
 assert len(independent['arithmetic_exceptional_faces'])==3
 flattened=[(case['index'],case['sign'],row)for case in root['cases']for row in case['cells']]
 assert len(flattened)==len(independent['rows'])==80
 for(index,sign,left),right in zip(flattened,independent['rows']):
  assert(index,sign)==(right['index'],right['sign'])
  for key in('simplex','orientation','c','d','coefficient_slots','positive_coefficients','rational_coefficient_sha256'):
   assert left[key]==right[key],(index,sign,key)
  for lf,rf in zip(left['excluded_faces_by_v_endpoint'],right['excluded_faces_by_v_endpoint']):
   assert[row['face']for row in lf]==[row['face']for row in rf]
 assert check_manifest()==before
 result={'status':'PASS','uniform_cards':[56,57],'signed_cases':4,'stationarity_signed_cases':3,
         'previous_marginal_obstruction':'57- from PL66',
         'independently_reconstructed_signed_contexts':3,'profile_cells':80,
         'coefficient_slots':396000,'positive_coefficients':335447,'excluded_faces':293,
         'arithmetic_exceptional_faces':3,'mass_inequalities':14,'nonnegative_inequalities':17,
         'scientific_replays':3,'rejected_mutations':3,
         'zero_masses_admitted':True,'singular_matrices_admitted':True,
         'remaining_pure_line_indices':[54,55,114,115],
         'universal_alignment_proved':False,'universal_degree_bound':32,'major_breakthrough_established':False,
         'claude67_terminal':True,'claude_timeout_seconds':3600,'claude_mathematical_conclusion_imported':False,
         'sha256':before,'elapsed_seconds':time.monotonic()-start}
 print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()

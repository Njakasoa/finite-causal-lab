"""Replay pure-line obstructions and preserve the reviewed historical state."""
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
 specs=[('experiments.round66_line.check','experiments/round66_line/verification.json'),
        ('experiments.round66_review.check_models','experiments/round66_review/models_verification.json'),
        ('experiments.round66_review.check','experiments/round66_review/verification.json')]
 results=[]
 with tempfile.TemporaryDirectory(prefix='finite-causal-round66-')as folder:
  for i,(module,expected)in enumerate(specs):
   output=Path(folder)/f'check{i}.json'
   subprocess.run([sys.executable,'-B','-m',module,'--output',str(output)],cwd=ROOT,check=True,capture_output=True,text=True,timeout=180)
   result=json.loads(output.read_text());assert stable(result)==stable(json.loads((ROOT/expected).read_text())),module
   assert result['status'].startswith('PASS');results.append(result)
 root,models,independent=results
 for key in ('cells','coefficient_slots','positive_coefficients','excluded_faces'):
  assert root[key]==independent[key],key
 assert(root['cells'],root['coefficient_slots'],root['positive_coefficients'],root['excluded_faces'])==(133,735570,658551,228)
 assert models['signed_contexts']==38 and len(root['rejected_mutations'])==3
 flattened=[(case['index'],case['sign'],row)for case in root['cases']for row in case['cells']]
 assert len(flattened)==len(independent['rows'])==133
 for(index,sign,left),right in zip(flattened,independent['rows']):
  assert(index,sign)==(right['index'],right['sign'])
  for key in ('simplex','c','v_degree','coefficient_slots','positive_coefficients','rational_coefficient_sha256'):
   assert left[key]==right[key],(index,sign,key)
  assert[leftface['face']for leftface in left['excluded_faces']]==[rightface['face']for rightface in right['excluded_faces']]
 assert check_manifest()==before
 result={'status':'PASS','uniform_cards':[166,194,195],'signed_cases':6,
         'stationarity_signed_cases':5,'marginally_unphysical_card':'195-','additional_empty_margins':'57-',
         'independently_reconstructed_signed_contexts':38,'profile_cells':133,
         'coefficient_slots':735570,'positive_coefficients':658551,'excluded_faces':228,
         'scientific_replays':3,'rejected_mutations':3,
         'zero_masses_admitted':True,'singular_matrices_admitted':True,'unbounded_t_certificate':True,
         'remaining_pure_line_indices':[54,55,56,57,114,115],
         'universal_alignment_proved':False,'universal_degree_bound':32,'major_breakthrough_established':False,
         'sha256':before,'elapsed_seconds':time.monotonic()-start}
 print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()

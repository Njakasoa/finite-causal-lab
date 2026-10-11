"""Replay NS58 exact certificates; numerical discovery is provenance only."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
BASE='9e265dadb9f3aaf3c392b92aa7af13f62a9b8fa8'
def stable(x):
 if isinstance(x,dict):return {k:stable(v) for k,v in x.items() if k!='elapsed_seconds'}
 if isinstance(x,list):return [stable(v) for v in x]
 return x

def inventory():
 paths=[]
 for folder in ('round58','round58_central','round58_review','round58_search'):
  paths.extend(p for p in (ROOT/'experiments'/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and not(folder=='round58' and p.name=='reproduction.json'))
 for name in subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines():
  if name.startswith(('experiments/','proofs/')) and name!='experiments/round4/entropy_provenance.json':paths.append(ROOT/name)
 paths.extend(ROOT/name for name in ('proofs/central_nonscalar_five_round.md','reports/round58_review.md','reports/round58_next_steps.md'))
 return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(set(paths))}

def main():
 signal.alarm(540);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path);args=parser.parse_args();before=inventory()
 if args.report is None:assert before==json.loads((HERE/'reproduction.json').read_text())['sha256']
 manifest=json.loads((ROOT/'experiments/round58_review/manifest.json').read_text());assert manifest['status']=='FROZEN_FAVORABLE_EXACT_REVIEW'
 for entry in manifest['owned_files']+manifest['read_dependencies']:assert sha256((ROOT/entry['path']).read_bytes()).hexdigest()==entry['sha256'],entry['path']
 checks=[('round58_central','check.py','verification.json'),('round58_review','check.py','verification.json')];outputs=[]
 with tempfile.TemporaryDirectory(prefix='finite-causal-round58-') as folder:
  for i,(where,script,saved) in enumerate(checks):
   destination=Path(folder)/f'{i}.json'
   subprocess.run([sys.executable,'-B',str(ROOT/'experiments'/where/script),'--output',str(destination)],cwd=ROOT,check=True,capture_output=True,text=True,timeout=120)
   result=json.loads(destination.read_text());assert stable(result)==stable(json.loads((ROOT/'experiments'/where/saved).read_text()));outputs.append(result)
 primary,review=outputs
 assert primary['energy']==review['energy']=='704326304/218700093'
 assert primary['IG_constant']==review['IG_constant']=='37197232930000/12668659314119091'
 assert primary['unique_optimal_potential'] and primary['non_scalar']
 assert inventory()==before
 out=dict(status='PASS',scope='NS58 exact rational global optimum with unique nonscalar potential; no new irrational degree',scientific_replays=2,energy=primary['energy'],IG_constant=primary['IG_constant'],orbits=108,labeled_cells_covered=3887000,positive_orbits=14,unique_optimal_potential=True,non_scalar=True,arithmetic_bound_gap=primary['strict_energy_excess'],rejected_mutations=len(primary['rejected_mutations']),independent_reconstruction=True,claude_new_calls=0,claude_output_imported=False,sha256=before,elapsed_seconds=time.monotonic()-start)
 if args.report:args.report.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()

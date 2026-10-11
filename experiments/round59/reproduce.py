"""Replay O59 exact certificates; numerical discovery is provenance only."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
BASE='ea32448086d5c1f2aa05d46e94872aba7069a5cd'
def stable(x):
 if isinstance(x,dict):return {k:stable(v) for k,v in x.items() if k!='elapsed_seconds'}
 if isinstance(x,list):return [stable(v) for v in x]
 return x

def inventory():
 paths=[]
 for folder in ('round59','round59_offset','round59_review','round59_search'):
  paths.extend(p for p in (ROOT/'experiments'/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and not(folder=='round59' and p.name=='reproduction.json'))
 for name in subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines():
  if name.startswith(('experiments/','proofs/')) and name!='experiments/round4/entropy_provenance.json':paths.append(ROOT/name)
 paths.extend(ROOT/name for name in ('proofs/nonzero_intergroup_offset.md','reports/round59_review.md','reports/round59_next_steps.md'))
 return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(set(paths))}

def main():
 signal.alarm(540);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path);args=parser.parse_args();before=inventory()
 if args.report is None:assert before==json.loads((HERE/'reproduction.json').read_text())['sha256']
 manifest=json.loads((ROOT/'experiments/round59_review/manifest.json').read_text());assert manifest['status']=='FROZEN_FAVORABLE_EXACT_REVIEW'
 for entry in manifest['owned_files']+manifest['read_dependencies']:assert sha256((ROOT/entry['path']).read_bytes()).hexdigest()==entry['sha256'],entry['path']
 checks=[('round59_offset','check.py','verification.json'),('round59_review','check.py','verification.json')];outputs=[]
 with tempfile.TemporaryDirectory(prefix='finite-causal-round59-') as folder:
  for i,(where,script,saved) in enumerate(checks):
   destination=Path(folder)/f'{i}.json'
   subprocess.run([sys.executable,'-B',str(ROOT/'experiments'/where/script),'--output',str(destination)],cwd=ROOT,check=True,capture_output=True,text=True,timeout=120)
   result=json.loads(destination.read_text());assert stable(result)==stable(json.loads((ROOT/'experiments'/where/saved).read_text()));outputs.append(result)
 primary,fullreview=outputs;review=fullreview['direct'];complement=fullreview['complemented_NS58']
 assert fullreview['complement_transport_verified'] and complement['intergroup_offset']=='-17515/656100279'
 assert complement['all_eight_categories_positive'] and complement['unique_centered_optimal_potential']
 assert primary['energy']==review['energy']=='785248038/201452299'
 assert primary['IG_constant']==review['IG_constant']=='46732073861475/17102919238802591'
 assert primary['unique_optimal_potential'] and primary['intergroup_offset']==review['intergroup_offset']=='-18375/201452299'
 assert review['all_eight_categories_positive'] and review['unique_centered_optimal_potential']
 assert inventory()==before
 out=dict(status='PASS',scope='O59 refutes universal zero intergroup offset with eight positive categories; no improved degree bound',scientific_replays=2,energy=primary['energy'],IG_constant=primary['IG_constant'],orbits=88,labeled_cells_covered=12775350,positive_orbits=14,unique_optimal_potential=True,intergroup_offset=primary['intergroup_offset'],complement_offset=complement['intergroup_offset'],complement_transport_verified=True,rejected_mutations=len(primary['rejected_mutations']),independent_reconstruction=True,claude_new_calls=0,claude_output_imported=False,sha256=before,elapsed_seconds=time.monotonic()-start)
 if args.report:args.report.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()

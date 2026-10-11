"""Replay four finite exact checks for CR56/EF56 and audit frozen sources."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
BASE='6258af201f00124ce2ad4c756fbb76cedb98fd76'
def stable(x):
 if isinstance(x,dict):return {k:stable(v) for k,v in x.items() if k!='elapsed_seconds'}
 if isinstance(x,list):return [stable(v) for v in x]
 return x

def inventory():
 paths=[]
 for folder in ('round56','round56_cp','round56_exposure_search','round56_review','round56_stationarity'):
  paths.extend(p for p in (ROOT/'experiments'/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and not(folder=='round56' and p.name=='reproduction.json'))
 for name in subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines():
  if name.startswith(('experiments/','proofs/')) and name!='experiments/round4/entropy_provenance.json':paths.append(ROOT/name)
 paths.extend(ROOT/name for name in ('proofs/exposed_rank_five_circuit.md','reports/round56_review.md','reports/round56_next_steps.md'))
 return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(set(paths))}

def main():
 signal.alarm(540);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path);args=parser.parse_args();before=inventory()
 if args.report is None:assert before==json.loads((HERE/'reproduction.json').read_text())['sha256']
 manifest=json.loads((ROOT/'experiments/round56_review/manifest.json').read_text());assert manifest['status']=='FROZEN_FAVORABLE_EXACT_REVIEW'
 for entry in manifest['owned_files']+manifest['read_dependencies']:assert sha256((ROOT/entry['path']).read_bytes()).hexdigest()==entry['sha256'],entry['path']
 checks=[('round56_cp','check.py','verification.json'),('round56_exposure_search','check.py','verification.json'),('round56_review','check.py','verification.json'),('round56_review','strict_check.py','strict_verification.json')]
 outputs=[]
 with tempfile.TemporaryDirectory(prefix='finite-causal-round56-') as folder:
  for i,(where,script,saved) in enumerate(checks):
   destination=Path(folder)/f'{i}.json'
   subprocess.run([sys.executable,'-B',str(ROOT/'experiments'/where/script),'--output',str(destination)],cwd=ROOT,check=True,capture_output=True,text=True,timeout=120)
   result=json.loads(destination.read_text());assert stable(result)==stable(json.loads((ROOT/'experiments'/where/saved).read_text()));outputs.append(result)
 cp,exposed,oldreview,newreview=outputs
 assert cp['midpoint_move']['strictly_improved']
 assert exposed['moment_rank']==newreview['moment_rank']==5
 assert exposed['dual']==newreview['dual'] and exposed['strict_slack_lower_bound']==newreview['strict_slack_lower_bound']
 assert exposed['tight_count']==newreview['tight_orbits']==7 and exposed['strict_slack_count']==newreview['strict_orbits']==27
 assert newreview['useful_projection_preserves_all_slacks'] and not newreview['stationarity_checked']
 assert inventory()==before
 claude=json.loads((HERE/'claude_status.json').read_text());assert claude['calls_started']==0
 out=dict(status='PASS',scope='Finite CP, midpoint obstruction and strict exposed circuit only; not global energy optimality or a value of degree greater than six',scientific_replays=4,moment_rank=5,tight_orbits=7,strict_orbits=27,strict_slack_lower_bound=exposed['strict_slack_lower_bound'],rejected_mutations=cp['rejected_mutations']+exposed['rejected_mutations'],independent_reconstruction=True,claude_calls=0,claude_authorization_pending=True,sha256=before,elapsed_seconds=time.monotonic()-start)
 if args.report:args.report.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()

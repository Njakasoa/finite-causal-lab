"""Audit analytical UW55 provenance and replay the separate finite CR55 circuit."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
BASE='6377a8c6fe4756a63ec6104e9e9ffc7d5ea1181b'
def stable(x):
 if isinstance(x,dict):return {k:stable(v)for k,v in x.items()if k!='elapsed_seconds'}
 if isinstance(x,list):return [stable(v)for v in x]
 return x

def inventory():
 paths=[]
 for name in ('round55','round55_review','round55_claude','round55_rank5'):
  paths.extend(p for p in (ROOT/'experiments'/name).rglob('*')if p.is_file()and '__pycache__'not in p.parts and p.suffix!='.pyc'and not(name=='round55'and p.name=='reproduction.json'))
 for p in subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines():
  if p.startswith(('experiments/','proofs/'))and p!='experiments/round4/entropy_provenance.json':paths.append(ROOT/p)
 paths.extend(ROOT/p for p in ('proofs/universal_algebraic_witnesses.md','literature/round55.md','reports/round55_review.md','reports/round55_next_steps.md'))
 return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest()for p in sorted(set(paths))}

def main():
 signal.alarm(540);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path);args=parser.parse_args();before=inventory()
 if args.report is None:assert before==json.loads((HERE/'reproduction.json').read_text())['sha256']
 meta=json.loads((ROOT/'experiments/round55_claude/provenance.json').read_text());assert meta['calls']==1 and meta['timeout_seconds'] is None and meta['run']['returncode']==0
 for name,h in meta['sha256'].items():assert sha256((ROOT/'experiments/round55_claude'/name).read_bytes()).hexdigest()==h
 manifest=json.loads((ROOT/'experiments/round55_review/manifest.json').read_text());assert manifest['status']=='FROZEN_FAVORABLE_ANALYTIC_REVIEW'
 for entry in manifest['owned_files']+manifest['read_dependencies']:assert sha256((ROOT/entry['path']).read_bytes()).hexdigest()==entry['sha256'],entry['path']
 with tempfile.TemporaryDirectory(prefix='finite-causal-cr55-')as folder:
  output=Path(folder)/'verification.json';subprocess.run([sys.executable,'-B',str(ROOT/'experiments/round55_rank5/check.py'),'--output',str(output)],cwd=ROOT,check=True,capture_output=True,text=True,timeout=120)
  circuit=json.loads(output.read_text());assert stable(circuit)==stable(json.loads((ROOT/'experiments/round55_rank5/verification.json').read_text()))
 assert inventory()==before
 out=dict(status='PASS',scope='UW55 analytical proof: provenance only. Separate exact CR55 circuit replay, not an IG optimum or a universal proof.',analytical_joint_degree_bound=32,analytical_orbit_bound=16,scientific_replays=1,circuit_moment_rank=circuit['moment_rank'],circuit_rank_minor=circuit['moment_rank_minor']['determinant'],rejected_mutations=circuit['rejected_mutations'],claude_calls=1,claude_elapsed_seconds=meta['run']['elapsed_seconds'],claude_timeout_seconds=None,sha256=before,elapsed_seconds=time.monotonic()-start)
 if args.report:args.report.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()

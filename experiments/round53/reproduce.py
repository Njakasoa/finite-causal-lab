"""Targeted NP53 reproduction; analytical claims remain separate from finite checks."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
BASE='39f0f1421124df8bd1ad404843628b65a2f1a215'
COMMANDS=[('round53_precision/check.py','round53_precision/verification.json'),('round53_periodic/check.py','round53_periodic/verification.json')]
def stable(x):
 if isinstance(x,dict):return {k:stable(v)for k,v in x.items()if k!='elapsed_seconds'}
 if isinstance(x,list):return [stable(v)for v in x]
 return x

def inventory():
 paths=[]
 for name in ('round53','round53_precision','round53_periodic','round53_claude'):
  paths.extend(p for p in (ROOT/'experiments'/name).rglob('*')if p.is_file()and '__pycache__'not in p.parts and p.suffix!='.pyc'and not(name=='round53'and p.name=='reproduction.json'))
 for p in subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines():
  if p.startswith(('experiments/','proofs/'))and p!='experiments/round4/entropy_provenance.json':paths.append(ROOT/p)
 paths.extend(ROOT/p for p in ('proofs/nonperiodic_sharp_integer_gap.md','literature/round53.md','reports/round53_review.md','reports/round53_next_steps.md'))
 return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest()for p in sorted(set(paths))}

def main():
 signal.alarm(590);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path);args=parser.parse_args();before=inventory()
 if args.report is None:assert before==json.loads((HERE/'reproduction.json').read_text())['sha256']
 with tempfile.TemporaryDirectory(prefix='finite-causal-np53-')as folder:
  for i,(script,archived)in enumerate(COMMANDS):
   output=Path(folder)/f'{i}.json';subprocess.run([sys.executable,'-B',str(ROOT/'experiments'/script),'--output',str(output)],cwd=ROOT,check=True,capture_output=True,text=True,timeout=540)
   assert stable(json.loads(output.read_text()))==stable(json.loads((ROOT/'experiments'/archived).read_text())),archived
 meta=json.loads((ROOT/'experiments/round53_claude/provenance.json').read_text());assert meta['calls']==1 and meta['timeout_seconds'] is None and meta['run']['returncode']==0
 for name,h in meta['sha256'].items():assert sha256((ROOT/'experiments/round53_claude'/name).read_bytes()).hexdigest()==h
 manifest=json.loads((ROOT/'experiments/round53_periodic/manifest.json').read_text());assert manifest['status']=='FROZEN_PASS'
 for entry in manifest['owned_files']+manifest['read_dependencies']:assert sha256((ROOT/entry['path']).read_bytes()).hexdigest()==entry['sha256'],entry['path']
 assert inventory()==before
 root=json.loads((ROOT/'experiments/round53_precision/verification.json').read_text());review=json.loads((ROOT/'experiments/round53_periodic/verification.json').read_text())
 assert root['algebraic_degree']==review['field']['field_degree']==6
 assert review['singular_coupling']['restricted_rank']==44
 assert review['singular_coupling']['nonestimable_mutation_rejected']
 out=dict(status='PASS',scope='NP53 analytical proof with targeted exact field, height and singular-coupling checks; no finite test substitutes for universal proof',scientific_replays=len(COMMANDS),field_degree=6,gap_exponent=root['gap_exponent'],singular_cells=720,singular_rank=44,nonestimable_mutation_rejected=True,claude_calls=1,claude_elapsed_seconds=meta['run']['elapsed_seconds'],claude_timeout_seconds=None,sha256=before,elapsed_seconds=time.monotonic()-start)
 if args.report:args.report.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()

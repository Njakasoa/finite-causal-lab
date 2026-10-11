"""Audit DG54 provenance and degree arithmetic; not a machine proof of DG54."""
from pathlib import Path
from hashlib import sha256
from math import comb
import argparse,json,signal,subprocess,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
BASE='df5e4f8b69ae508cc9cccb20d7ab71dcdd8351ec'
def inventory():
 paths=[]
 for name in ('round54','round54_review','round54_claude'):
  paths.extend(p for p in (ROOT/'experiments'/name).rglob('*')if p.is_file()and '__pycache__'not in p.parts and p.suffix!='.pyc'and not(name=='round54'and p.name=='reproduction.json'))
 for p in subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines():
  if p.startswith(('experiments/','proofs/'))and p!='experiments/round4/entropy_provenance.json':paths.append(ROOT/p)
 paths.extend(ROOT/p for p in ('proofs/universal_degree_thirty_two.md','literature/round54.md','reports/round54_review.md','reports/round54_next_steps.md'))
 return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest()for p in sorted(set(paths))}
def main():
 signal.alarm(540);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path);args=parser.parse_args();before=inventory()
 if args.report is None:assert before==json.loads((HERE/'reproduction.json').read_text())['sha256']
 rows=[[2**a*comb(k,a) for a in range(k+1)]for k in range(5)]
 assert rows[-1]==[1,8,24,32,16] and list(map(max,rows))==[1,2,4,12,32]
 meta=json.loads((ROOT/'experiments/round54_claude/provenance.json').read_text());assert meta['calls']==1 and meta['timeout_seconds'] is None and meta['run']['returncode']==0
 for name,h in meta['sha256'].items():assert sha256((ROOT/'experiments/round54_claude'/name).read_bytes()).hexdigest()==h
 manifest=json.loads((ROOT/'experiments/round54_review/manifest.json').read_text());assert manifest['status']=='FROZEN_FAVORABLE_ANALYTIC_REVIEW'
 for entry in manifest['owned_files']+manifest['read_dependencies']:assert sha256((ROOT/entry['path']).read_bytes()).hexdigest()==entry['sha256'],entry['path']
 assert inventory()==before
 out=dict(status='PASS',scope='Provenance, frozen dependencies and finite binomial arithmetic only; DG54 is an analytical proof, not a computational universal certificate',analytical_degree_bound=32,degree_rows=rows,numerical_searches=0,new_scientific_test_replays=0,claude_calls=1,claude_elapsed_seconds=meta['run']['elapsed_seconds'],claude_timeout_seconds=None,sha256=before,elapsed_seconds=time.monotonic()-start)
 if args.report:args.report.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()

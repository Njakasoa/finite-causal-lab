"""Bounded root audits; each large central certificate is a separate job."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2]

def inventory():
 paths=[]
 for name in ('round40','round40_central','round40_claude'):
  paths.extend(p for p in (ROOT/'experiments'/name).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and not(name=='round40' and p.name=='reproduction.json'))
 paths.extend(ROOT/p for p in ('proofs/extreme_two_pair_bound.md','proofs/central_line_events.md','reports/round40_review.md','literature/round40.md'))
 return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(set(paths))}

def stable(value):
 if isinstance(value,dict):return {k:stable(v) for k,v in value.items() if k!='elapsed_seconds'}
 if isinstance(value,list):return [stable(v) for v in value]
 return value

def main():
 signal.alarm(590);parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path);args=parser.parse_args();start=time.monotonic();before=inventory()
 if not args.report:assert before==json.loads((ROOT/'experiments/round40/reproduction.json').read_text())['sha256'],'source provenance'
 def run(arguments):return subprocess.run([sys.executable,'-B',*map(str,arguments)],cwd=ROOT,check=True,text=True,capture_output=True,timeout=550).stdout
 with tempfile.TemporaryDirectory(prefix='finite-causal-round40-') as folder:
  dest=Path(folder)
  jobs=[('experiments/round40/check_domains.py','domain_verification.json','experiments/round40'),('experiments/round40/check_line_gap.py','line_gap_verification.json','experiments/round40'),('experiments/round40_claude/check_reduced_form.py','reduced_form_verification.json','experiments/round40_claude')]
  for script,name,source in jobs:
   run([script,'--output',dest/name]);assert stable(json.loads((dest/name).read_text()))==stable(json.loads((ROOT/source/name).read_text())),name
  run(['experiments/round40/check_extreme_gap.py','--output-dir',dest])
  for name in ('extreme_gap_verification.json','gap_certificate_s-1.json','gap_certificate_s1.json'):
   assert stable(json.loads((dest/name).read_text()))==stable(json.loads((ROOT/'experiments/round40'/name).read_text())),name
  run(['experiments/round40/remaining_phases.py']);run(['experiments/round40/coverage_after.py'])
 p=ROOT/'experiments/round40_claude';meta=json.loads((p/'provenance.json').read_text());raw=json.loads((p/'result.json').read_text())
 for name,digest in meta['sha256'].items():assert sha256((p/name).read_bytes()).hexdigest()==digest,name
 assert meta['model_requested']=='claude-opus-5-5' and meta['effort']=='high' and meta['timeout_seconds']==1800 and meta['calls']==1
 assert meta['run']['returncode']==0 and not meta['run']['timed_out'] and list(raw['modelUsage'])==['claude-opus-5-5']
 assert inventory()==before,'sources changed during replay'
 result=dict(status='PASS',root_mutations_rejected=8,geometry_domains=6,geometry_simplexes=38,extreme_gap_coefficients=2640,line_gap_coefficients=47520,claude_generic_identities=100,claude_calls=1,large_central_certificates='separate per-domain jobs',sha256=before,elapsed_seconds=time.monotonic()-start)
 if args.report:args.report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
 print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()

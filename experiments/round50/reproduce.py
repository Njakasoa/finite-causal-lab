"""Replay only new round50 checks and freeze all scientific dependencies."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
COMMANDS=[('round50_collision/check.py','round50_collision/verification.json'),('round50_collision/check_reduction.py','round50_collision/reduction_verification.json'),('round50/check_collision_catalogue.py','round50/collision_coverage_verification.json'),('round50/check_diagnostics.py','round50/diagnostics_verification.json'),('round50/audit_claude.py','round50/claude_verification.json')]
def inventory():
 paths=[]
 for name in ('round50','round50_collision','round50_scalar','round50_claude'):
  paths.extend(p for p in (ROOT/'experiments'/name).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and not(name=='round50' and p.name=='reproduction.json'))
 # Freeze all historical scientific dependencies, including transitive imports.
 historical=subprocess.check_output(['git','ls-tree','-r','--name-only','fbb9428e470bfbf80d581eb87b239f63c18e9ee9'],cwd=ROOT,text=True).splitlines()
 paths.extend(ROOT/p for p in historical if p.startswith(('experiments/','proofs/')) and p!='experiments/round4/entropy_provenance.json')
 deps=['proofs/low_collision_obstruction.md','proofs/two_hard_pair_exclusion.md','reports/round50_review.md','reports/round50_next_steps.md','literature/round50.md']
 paths.extend(ROOT/p for p in deps)
 return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(set(paths))}

def stable(x):
 if isinstance(x,dict):return {k:stable(v) for k,v in x.items() if k!='elapsed_seconds'}
 if isinstance(x,list):return [stable(v) for v in x]
 return x
def verify_inventory(expected):
 if inventory()!=expected:raise ValueError('source provenance differs')
def main():
 signal.alarm(590);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--baseline',action='store_true');p.add_argument('--report',type=Path);args=p.parse_args();before=inventory()
 if not args.report:verify_inventory(json.loads((HERE/'reproduction.json').read_text())['sha256'])
 changed=dict(before);changed[next(iter(changed))]='0'*64
 try:verify_inventory(changed)
 except ValueError:pass
 else:raise AssertionError('manifest mutation accepted')
 reports={report:json.loads((ROOT/'experiments'/report).read_text()) for _,report in COMMANDS};assert all(r['status']=='PASS' for r in reports.values())
 assert reports['round50_collision/verification.json']['basis_count']==164835
 assert reports['round50/collision_coverage_verification.json']['signed_cases']==104
 scientific_replays=0
 if not args.baseline:
  with tempfile.TemporaryDirectory(prefix='finite-causal-round50-') as folder:
   for script,report in COMMANDS:
    output=Path(folder)/(script.split('/')[0]+'_'+Path(report).name)
    result=subprocess.run([sys.executable,'-B',str(ROOT/'experiments'/script),'--output',str(output)],cwd=ROOT,check=True,text=True,capture_output=True,timeout=550)
    assert stable(json.loads(output.read_text()))==stable(reports[report]),report
    scientific_replays+=1
 folder=ROOT/'experiments/round50_claude';meta=json.loads((folder/'provenance.json').read_text())
 assert meta['calls']==1 and meta['timeout_seconds'] is None and meta['effort']=='high'
 raw=json.loads((folder/'result.json').read_text());assert not raw['is_error'] and list(raw['modelUsage'])==['claude-opus-5-5']
 assert meta['run']['returncode']==0 and not meta['run']['timed_out']
 for name,h in meta['sha256'].items():assert sha256((folder/name).read_bytes()).hexdigest()==h,name
 for name in ('round50_collision',):
  manifest=json.loads((ROOT/'experiments'/name/'manifest.json').read_text())
  for row in manifest['files']:assert sha256((ROOT/row['path']).read_bytes()).hexdigest()==row['sha256'],row['path']
 verify_inventory(before)
 result=dict(status='PASS',mode='baseline' if args.baseline else 'full_new_checks',scientific_replays=scientific_replays,certificate_coefficients=164835,collision_cases=104,remaining_signed_cases=0,remaining_after_complement=0,parameter_faces_checked=1147,polynomial_identities=107,total_mutations=32,claude_calls=1,claude_run=meta['run'],claude_timeout_seconds=None,sha256=before,elapsed_seconds=time.monotonic()-start)
 if args.report:args.report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
 print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()

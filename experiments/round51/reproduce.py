"""Replay only new round51 checks and freeze all scientific dependencies."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
COMMANDS=[('round51_single_pair/check.py','round51_single_pair/verification.json'),('round51/check_orders.py','round51/orders_verification.json'),('round51/exact_rejection.py','round51/exact_rejection.json'),('round51/audit_claude.py','round51/claude_verification.json'),('round51/check_ig_realization.py','round51/ig_realization.json'),('round51_circuits/check.py','round51_circuits/verification.json')]
def inventory():
 paths=[]
 for name in ('round51','round51_single_pair','round51_circuits','round51_claude'):
  paths.extend(p for p in (ROOT/'experiments'/name).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and not(name=='round51' and p.name=='reproduction.json'))
 # Freeze all historical scientific dependencies, including transitive imports.
 historical=subprocess.check_output(['git','ls-tree','-r','--name-only','07b583de96f03697749ddab4869eb40cb4fe0052'],cwd=ROOT,text=True).splitlines()
 paths.extend(ROOT/p for p in historical if p.startswith(('experiments/','proofs/')) and p!='experiments/round4/entropy_provenance.json')
 deps=['proofs/single_pair_support_reduction.md','proofs/single_pair_soft_catalogue.md','reports/round51_review.md','reports/round51_next_steps.md','literature/round51.md']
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
 reports={report:json.loads((ROOT/'experiments'/report).read_text()) for _,report in COMMANDS};assert all(r['status'].startswith('PASS') for r in reports.values())
 assert reports['round51/orders_verification.json']['affine_supports']==222
 assert reports['round51_single_pair/verification.json']['bernstein_coefficients']==512
 scientific_replays=0
 if not args.baseline:
  with tempfile.TemporaryDirectory(prefix='finite-causal-round51-') as folder:
   for script,report in COMMANDS:
    output=Path(folder)/(script.split('/')[0]+'_'+Path(report).name)
    result=subprocess.run([sys.executable,'-B',str(ROOT/'experiments'/script),'--output',str(output)],cwd=ROOT,check=True,text=True,capture_output=True,timeout=550)
    assert stable(json.loads(output.read_text()))==stable(reports[report]),report
    scientific_replays+=1
 folder=ROOT/'experiments/round51_claude';meta=json.loads((folder/'provenance.json').read_text())
 assert meta['calls']==1 and meta['timeout_seconds'] is None and meta['effort']=='high'
 raw=json.loads((folder/'result.json').read_text());assert not raw['is_error'] and list(raw['modelUsage'])==['claude-opus-5-5']
 assert meta['run']['returncode']==0 and not meta['run']['timed_out']
 for name,h in meta['sha256'].items():assert sha256((folder/name).read_bytes()).hexdigest()==h,name
 for name in ('round51_single_pair','round51_circuits'):
  manifest=json.loads((ROOT/'experiments'/name/'manifest.json').read_text())
  for category in ('owned_files','read_dependencies'):
   for path,h in manifest[category].items():assert sha256((ROOT/path).read_bytes()).hexdigest()==h,path
 verify_inventory(before)
 result=dict(status='PASS',mode='baseline' if args.baseline else 'full_new_checks',scientific_replays=scientific_replays,structural_bernstein_coefficients=512,soft_supports=222,nontrivial_soft_supports=64,minimal_soft_circuits=78,projected_polarizations=696,remaining_nontrivial_combinatorial_supports=62,weak_orders=260,phase_instances=7800,claude_polynomial_identities=28,exact_rejected_ig_profiles=1,total_mutations=1+sum(len(r.get('mutations_rejected',[])) for r in reports.values()),claude_calls=1,claude_run=meta['run'],claude_timeout_seconds=None,sha256=before,elapsed_seconds=time.monotonic()-start)
 if args.report:args.report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
 print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()

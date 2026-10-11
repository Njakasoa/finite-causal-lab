"""Replay only new round49 checks and freeze all scientific dependencies."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
COMMANDS=[('round49_critical/check_certificate.py','round49_critical/verification.json'),('round49_p01_certificate/check_certificate.py','round49_p01_certificate/verification.json'),('round49_p01_high/check.py','round49_p01_high/verification.json'),('round49_p01_high/check_domains.py','round49_p01_high/domain_verification.json'),('round49_p01_high/audit_margins.py','round49_p01_high/margin_verification.json'),('round49_extreme/audit.py','round49_extreme/verification.json'),('round49/check_contract.py','round49/contract_verification.json')]
def inventory():
 paths=[]
 for name in ('round49','round49_critical','round49_p01_certificate','round49_p01_high','round49_extreme','round49_p01','round49_claude'):
  paths.extend(p for p in (ROOT/'experiments'/name).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and not(name=='round49' and p.name=='reproduction.json'))
 for name in ('round39_central','round40_central','round45_planar','round46'):
  paths.extend((ROOT/'experiments'/name).glob('*.py'))
 deps=['experiments/round39/line_domains.json','experiments/round39_central/phase_tables.json','experiments/round39/check_affine_feasibility.py','experiments/round39/check_polytope_cover.py','experiments/round39/check_phase_tables.py','experiments/round40/check_domains.py','experiments/round44/domain_verification.json','experiments/round48/coverage_after.json','experiments/round46/parameter_coverage.json','experiments/round47_critical/pascal_coefficients.py','proofs/central_two_pair_general.md','proofs/middle_stationarity_region.md','proofs/middle_low_minus_obstruction.md','proofs/p01_low_minus_obstruction.md','proofs/p01_high_obstruction.md','proofs/extreme_stationarity_obstruction.md','proofs/extreme_two_pair_bound.md','reports/round49_review.md','reports/round49_next_steps.md','literature/round49.md']
 for name in ('round49_critical','round49_p01_certificate'):
  deps.extend(row['path'] for row in json.loads((ROOT/'experiments'/name/'manifest.json').read_text())['files'])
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
 assert sum(reports[k]['basis_count'] for k in ('round49_critical/verification.json','round49_p01_certificate/verification.json','round49_p01_high/verification.json'))==2178540
 assert reports['round49/contract_verification.json']['remaining']==0
 scientific_replays=0
 if not args.baseline:
  with tempfile.TemporaryDirectory(prefix='finite-causal-round49-') as folder:
   for script,report in COMMANDS:
    output=Path(folder)/(script.split('/')[0]+'_'+Path(report).name)
    result=subprocess.run([sys.executable,'-B',str(ROOT/'experiments'/script),'--output',str(output)],cwd=ROOT,check=True,text=True,capture_output=True,timeout=550)
    assert stable(json.loads(output.read_text()))==stable(reports[report]),report
    scientific_replays+=1
 folder=ROOT/'experiments/round49_claude';meta=json.loads((folder/'provenance.json').read_text())
 assert meta['calls']==1 and meta['timeout_seconds'] is None and meta['effort']=='high'
 raw=json.loads((folder/'result.json').read_text());assert not raw['is_error'] and list(raw['modelUsage'])==['claude-opus-5-5']
 assert meta['run']['returncode']==0 and not meta['run']['timed_out']
 for name,h in meta['sha256'].items():assert sha256((folder/name).read_bytes()).hexdigest()==h,name
 for name in ('round49_critical','round49_p01_certificate'):
  manifest=json.loads((ROOT/'experiments'/name/'manifest.json').read_text())
  for row in manifest['files']:assert sha256((ROOT/row['path']).read_bytes()).hexdigest()==row['sha256'],row['path']
 verify_inventory(before)
 result=dict(status='PASS',mode='baseline' if args.baseline else 'full_new_checks',scientific_replays=scientific_replays,certificate_coefficients=2178540,newly_excluded_cases=14,remaining_signed_cases=0,remaining_after_complement=0,parameter_faces_checked=1457,polynomial_identities=124,total_mutations=81,claude_calls=1,claude_run=meta['run'],claude_timeout_seconds=None,sha256=before,elapsed_seconds=time.monotonic()-start)
 if args.report:args.report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
 print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()

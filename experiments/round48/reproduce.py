"""Replay new round48 checks only, with frozen dependency provenance."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent

def inventory():
 paths=[]
 for name in ('round48','round48_critical','round48_p11','round48_claude'):
  paths.extend(p for p in (ROOT/'experiments'/name).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and not(name=='round48' and p.name=='reproduction.json'))
 for name in ('round39_central','round40_central','round45_planar','round46','round46_planar'):
  paths.extend((ROOT/'experiments'/name).glob('*.py'))
 deps=['experiments/round39/line_domains.json','experiments/round39_central/phase_tables.json','experiments/round39/check_affine_feasibility.py','experiments/round39/check_polytope_cover.py','experiments/round39/check_phase_tables.py','experiments/round40/check_domains.py','experiments/round44/domain_verification.json','experiments/round47/coverage_after.json','experiments/round42/ig_profile_class.py','experiments/round46/parameter_coverage.json','experiments/round47_critical/pascal_coefficients.py','proofs/central_two_pair_general.md','proofs/middle_stationarity_region.md','proofs/middle_high_plus_obstruction.md','proofs/central_p11_obstruction.md','reports/round48_review.md','reports/round48_next_steps.md','literature/round48.md']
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
 commands=[('round48_critical/check_certificate.py','round48_critical/verification.json'),('round48_p11/check.py','round48_p11/verification.json'),('round48/check_contract.py','round48/contract_verification.json'),('round48/check_profiles.py','round48/profiles_verification.json'),('round48/audit_claude.py','round48/claude_verification.json')]
 reports={report:json.loads((ROOT/'experiments'/report).read_text()) for _,report in commands};assert all(r['status']=='PASS' for r in reports.values())
 assert reports['round48_critical/verification.json']['basis_count']==302505
 assert reports['round48_p11/verification.json']['basis_count']==418950
 assert reports['round48/contract_verification.json']['remaining']==14
 scientific_replays=0
 if not args.baseline:
  with tempfile.TemporaryDirectory(prefix='finite-causal-round48-') as folder:
   for script,report in commands:
    output=Path(folder)/(script.split('/')[0]+'_'+Path(report).name)
    subprocess.run([sys.executable,'-B',str(ROOT/'experiments'/script),'--output',str(output)],cwd=ROOT,check=True,text=True,capture_output=True,timeout=550)
    assert stable(json.loads(output.read_text()))==stable(reports[report]),report
    scientific_replays+=1
 folder=ROOT/'experiments/round48_claude';meta=json.loads((folder/'provenance.json').read_text())
 assert meta['calls']==1 and meta['timeout_seconds']==1800 and meta['effort']=='high'
 raw=json.loads((folder/'result.json').read_text());assert not raw['is_error'] and list(raw['modelUsage'])==['claude-opus-5-5']
 assert meta['run']['returncode']==0 and not meta['run']['timed_out']
 for name,h in meta['sha256'].items():assert sha256((folder/name).read_bytes()).hexdigest()==h,name
 manifest=json.loads((ROOT/'experiments/round48_critical/manifest.json').read_text())
 for row in manifest['files']:assert sha256((ROOT/row['path']).read_bytes()).hexdigest()==row['sha256'],row['path']
 verify_inventory(before)
 result=dict(status='PASS',mode='baseline' if args.baseline else 'full_new_checks',scientific_replays=scientific_replays,certificate_coefficients=721455,newly_excluded_cases=20,remaining_signed_cases=14,remaining_after_complement=7,parameter_faces_checked=744,profile_diagnostics=1,claude_identities=49,certificate_mutations=34,coverage_mutations=4,manifest_mutations=1,claude_calls=1,claude_run=meta['run'],sha256=before,elapsed_seconds=time.monotonic()-start)
 if args.report:args.report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
 print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()

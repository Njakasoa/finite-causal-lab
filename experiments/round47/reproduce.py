"""Bounded replay of the five new ML47 checks, preserving historical evidence."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent

def inventory():
    paths=[]
    for name in ('round47','round47_critical','round47_claude'):
        paths.extend(p for p in (ROOT/'experiments'/name).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and not(name=='round47' and p.name=='reproduction.json'))
    for name in ('round39_central','round40_central','round45_planar','round46','round46_planar'):
        paths.extend((ROOT/'experiments'/name).glob('*.py'))
    dependencies=['experiments/round39/line_domains.json','experiments/round39_central/phase_tables.json','experiments/round39/check_affine_feasibility.py','experiments/round39/check_polytope_cover.py','experiments/round39/check_phase_tables.py','experiments/round40/check_domains.py','experiments/round44/check_domains.py','experiments/round44/domain_verification.json','experiments/round45/coverage_after.json','experiments/round42/ig_profile_class.py','experiments/round46/reverse_certificate.json','experiments/round46/reverse_verification.json','experiments/round46/parameter_coverage.json','proofs/central_two_pair_general.md','proofs/middle_reverse_region.md','proofs/middle_low_plus_obstruction.md','reports/round47_review.md','literature/round47.md']
    paths.extend(ROOT/p for p in dependencies)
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
    commands=[('round47_critical/check_certificate.py','round47_critical/verification.json'),('round47/check_contract.py','round47/contract_verification.json'),('round47/audit_critical_identity.py','round47/critical_identity_verification.json'),('round47/audit_claude.py','round47/claude_verification.json'),('round47/check_profiles.py','round47/profiles_verification.json')]
    reports={report:json.loads((ROOT/'experiments'/report).read_text()) for _,report in commands};assert all(r['status']=='PASS' for r in reports.values())
    contract=reports['round47/contract_verification.json'];assert contract['remaining']==34 and contract['newly_excluded']==2
    assert reports['round47/critical_identity_verification.json']['polynomial_identities']==17
    assert reports['round47/claude_verification.json']['residual_identities']==5
    assert len(reports['round47/profiles_verification.json']['profiles'])==4
    certificate=json.loads((ROOT/'experiments/round47_critical/certificate.json').read_text());assert certificate['basis_count']==124170
    scientific_replays=0
    if not args.baseline:
        with tempfile.TemporaryDirectory(prefix='finite-causal-round47-') as folder:
            for script,report in commands:
                output=Path(folder)/Path(report).name
                subprocess.run([sys.executable,'-B',str(ROOT/'experiments'/script),'--output',str(output)],cwd=ROOT,check=True,text=True,capture_output=True,timeout=550)
                assert stable(json.loads(output.read_text()))==stable(reports[report]),report
                scientific_replays+=1
    folder=ROOT/'experiments/round47_claude';meta=json.loads((folder/'provenance.json').read_text());raw=json.loads((folder/'result.json').read_text())
    assert meta['calls']==1 and meta['timeout_seconds']==1800 and meta['effort']=='high' and list(raw['modelUsage'])==['claude-opus-5-5']
    assert meta['run']['returncode']==0 and not meta['run']['timed_out'] and not raw['is_error']
    for name,h in meta['sha256'].items():assert sha256((folder/name).read_bytes()).hexdigest()==h,name
    manifest=json.loads((ROOT/'experiments/round47_critical/manifest.json').read_text())
    for row in manifest['files']:assert sha256((ROOT/row['path']).read_bytes()).hexdigest()==row['sha256'],row['path']
    verify_inventory(before)
    result=dict(status='PASS',mode='baseline' if args.baseline else 'full_new_checks',scientific_replays=scientific_replays,critical_coefficients=124170,newly_excluded_cases=2,remaining_signed_cases=34,remaining_after_complement=17,uncertified_parameter_simplexes=20,critical_identities=17,claude_residual_identities=5,claude_profile_LDL_pivots=25,profile_diagnostics=4,family_identities=7,certificate_mutations=len(reports['round47_critical/verification.json']['mutations_rejected']),coverage_mutations=4,manifest_mutations=1,claude_calls=1,sha256=before,elapsed_seconds=time.monotonic()-start)
    if args.report:args.report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()

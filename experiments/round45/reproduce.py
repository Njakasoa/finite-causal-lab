"""Bounded replay of MP45 with independent checks and frozen provenance."""
from pathlib import Path
from hashlib import sha256
import argparse, json, signal, subprocess, sys, tempfile, time
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent

def inventory():
    paths=[]
    for name in ('round45','round45_planar','round45_claude'):
        paths.extend(p for p in (ROOT/'experiments'/name).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and not(name=='round45' and p.name=='reproduction.json'))
    for name in ('round39_central','round40_central'):
        paths.extend((ROOT/'experiments'/name).glob('*.py'))
    dependencies=['experiments/round39/line_domains.json','experiments/round39_central/phase_tables.json','experiments/round39/check_affine_feasibility.py','experiments/round39/check_polytope_cover.py','experiments/round39/check_phase_tables.py','experiments/round40/check_domains.py','experiments/round42/ig_profile_class.py','experiments/round43/coverage_after.json','experiments/round44/check_domains.py','experiments/round44/domain_verification.json','experiments/round44/candidate_diagnostic.json','proofs/central_two_pair_general.md','proofs/middle_planar_obstruction.md','reports/round45_review.md','literature/round45.md']
    paths.extend(ROOT/p for p in dependencies)
    return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(set(paths))}

def stable(x):
    if isinstance(x,dict):return {k:stable(v) for k,v in x.items() if k!='elapsed_seconds'}
    if isinstance(x,list):return [stable(v) for v in x]
    return x

def verify_inventory(expected):
    if inventory()!=expected:raise ValueError('source provenance differs')

def main():
    signal.alarm(590); start=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument('--baseline',action='store_true');parser.add_argument('--report',type=Path);args=parser.parse_args()
    before=inventory()
    if not args.report:verify_inventory(json.loads((HERE/'reproduction.json').read_text())['sha256'])
    mutated=dict(before);mutated[next(iter(mutated))]='0'*64
    try:verify_inventory(mutated)
    except ValueError:pass
    else:raise AssertionError('manifest mutation accepted')
    commands=[('round45_planar/check_high_minus.py','round45_planar/high_minus_verification.json'),('round45/check_contract.py','round45/contract_verification.json'),('round45_planar/audit_claude.py','round45_planar/claude_formula_audit.json'),('round45/check_claude_endpoint.py','round45/claude_endpoint_verification.json')]
    reports={report:json.loads((ROOT/'experiments'/report).read_text()) for _,report in commands}
    assert all(r['status']=='PASS' for r in reports.values())
    main_report=reports['round45_planar/high_minus_verification.json']
    assert main_report['basis_count']==3780 and len(main_report['mutations_rejected'])==10
    assert reports['round45/contract_verification.json']['newly_excluded']==4
    assert len(reports['round45/contract_verification.json']['mutations_rejected'])==4
    assert reports['round45_planar/claude_formula_audit.json']['identities_passed']==82
    assert reports['round45/claude_endpoint_verification.json']['coefficients']==840
    scientific_replays=0
    if not args.baseline:
        with tempfile.TemporaryDirectory(prefix='finite-causal-round45-') as folder:
            for script,report in commands:
                output=Path(folder)/Path(report).name
                subprocess.run([sys.executable,'-B',str(ROOT/'experiments'/script),'--output',str(output)],cwd=ROOT,check=True,text=True,capture_output=True,timeout=550)
                assert stable(json.loads(output.read_text()))==stable(reports[report]),report
                scientific_replays+=1
            subprocess.run([sys.executable,'-B',str(HERE/'coverage_after.py')],cwd=ROOT,check=True,text=True,capture_output=True,timeout=30)
    p=ROOT/'experiments/round45_claude';meta=json.loads((p/'provenance.json').read_text());raw=json.loads((p/'result.json').read_text())
    assert meta['calls']==1 and meta['timeout_seconds']==1800 and meta['effort']=='high' and list(raw['modelUsage'])==['claude-opus-5-5']
    assert meta['run']['returncode']==0 and not meta['run']['timed_out']
    for name,h in meta['sha256'].items():assert sha256((p/name).read_bytes()).hexdigest()==h,name
    verify_inventory(before)
    result=dict(status='PASS',mode='baseline' if args.baseline else 'full_new_checks',scientific_replays=scientific_replays,obstruction_coefficients=3780,obstruction_charts=6,claude_endpoint_coefficients=840,claude_identities=82,certificate_mutations=10,coverage_mutations=4,manifest_mutations=1,newly_excluded_cases=4,remaining_signed_cases=36,claude_calls=1,sha256=before,elapsed_seconds=time.monotonic()-start)
    if args.report:args.report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()

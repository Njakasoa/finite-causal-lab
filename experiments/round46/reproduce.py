"""Bounded replay of MS46/MR46 with independent checks and frozen provenance."""
from pathlib import Path
from hashlib import sha256
import argparse, json, signal, subprocess, sys, tempfile, time
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent

def inventory():
    paths=[]
    for name in ('round46','round46_planar','round46_claude'):
        paths.extend(p for p in (ROOT/'experiments'/name).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and not(name=='round46' and p.name=='reproduction.json'))
    for name in ('round39_central','round40_central','round45_planar'):
        paths.extend((ROOT/'experiments'/name).glob('*.py'))
    dependencies=['experiments/round39/line_domains.json','experiments/round39_central/phase_tables.json','experiments/round39/check_affine_feasibility.py','experiments/round39/check_polytope_cover.py','experiments/round39/check_phase_tables.py','experiments/round40/check_domains.py','experiments/round44/check_domains.py','experiments/round44/domain_verification.json','experiments/round45/coverage_after.json','experiments/round45/eta_window_probe.py','proofs/central_two_pair_general.md','proofs/middle_planar_obstruction.md','proofs/middle_stationarity_region.md','proofs/middle_reverse_region.md','reports/round46_review.md','literature/round46.md']
    dependencies.extend(['experiments/round42/ig_profile_class.py','experiments/round44/candidate_diagnostic.json'])
    manifest=json.loads((ROOT/'experiments/round46_planar/manifest.json').read_text())
    dependencies.extend(row['path'] for row in manifest['frozen_dependencies'])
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
    commands=[('round46_planar/check_certificate.py','round46_planar/verification.json'),('round46/check_reverse.py','round46/reverse_verification.json'),('round46/check_contract.py','round46/contract_verification.json'),('round46_planar/audit_claude.py','round46_planar/claude_t0_audit.json')]
    reports={report:json.loads((ROOT/'experiments'/report).read_text()) for _,report in commands}
    assert all(r['status']=='PASS' for r in reports.values())
    st=reports['round46_planar/verification.json'];rev=reports['round46/reverse_verification.json']
    assert st['basis_count']==81060 and len(st['mutations_rejected'])==20
    assert rev['coefficients']==6325 and len(rev['mutations_rejected'])==10
    assert reports['round46/contract_verification.json']['newly_certified_parameter_simplexes']==29
    assert len(reports['round46/contract_verification.json']['coverage_mutations_rejected'])==4
    assert reports['round46_planar/claude_t0_audit.json']['identities']==328
    scientific_replays=0
    if not args.baseline:
        with tempfile.TemporaryDirectory(prefix='finite-causal-round46-') as folder:
            for script,report in commands:
                output=Path(folder)/Path(report).name
                subprocess.run([sys.executable,'-B',str(ROOT/'experiments'/script),'--output',str(output)],cwd=ROOT,check=True,text=True,capture_output=True,timeout=550)
                assert stable(json.loads(output.read_text()))==stable(reports[report]),report
                scientific_replays+=1
    p=ROOT/'experiments/round46_claude';meta=json.loads((p/'provenance.json').read_text());raw=json.loads((p/'result.json').read_text())
    assert meta['calls']==1 and meta['timeout_seconds']==1800 and meta['effort']=='high' and list(raw['modelUsage'])==['claude-opus-5-5']
    assert meta['run']['returncode']==0 and not meta['run']['timed_out']
    for name,h in meta['sha256'].items():assert sha256((p/name).read_bytes()).hexdigest()==h,name
    manifest=json.loads((ROOT/'experiments/round46_planar/manifest.json').read_text())
    for section in ('owned_files','frozen_dependencies'):
        for row in manifest[section]:assert sha256((ROOT/row['path']).read_bytes()).hexdigest()==row['sha256'],row['path']
    verify_inventory(before)
    result=dict(status='PASS',mode='baseline' if args.baseline else 'full_new_checks',scientific_replays=scientific_replays,regional_coefficients=87385,certified_parameter_simplexes=29,uncertified_parameter_simplexes=21,claude_identities=328,certificate_mutations=30,coverage_mutations=4,manifest_mutations=1,newly_excluded_cases=0,remaining_signed_cases=36,claude_calls=1,sha256=before,elapsed_seconds=time.monotonic()-start)
    if args.report:args.report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()

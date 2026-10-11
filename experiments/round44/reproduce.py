"""Bounded replay of MD44 with independent checks and frozen provenance."""
from pathlib import Path
from hashlib import sha256
import argparse, json, signal, subprocess, sys, tempfile, time
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent

def inventory():
    paths=[]
    for name in ('round44','round44_middle','round44_claude'):
        paths.extend(p for p in (ROOT/'experiments'/name).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and not(name=='round44' and p.name=='reproduction.json'))
    for name in ('round39_central','round40_central'):
        paths.extend((ROOT/'experiments'/name).glob('*.py'))
    dependencies=['experiments/round39/line_domains.json','experiments/round39_central/phase_tables.json','experiments/round39/check_affine_feasibility.py','experiments/round39/check_polytope_cover.py','experiments/round39/check_phase_tables.py','experiments/round40/check_domains.py','experiments/round40/check_extreme_gap.py','experiments/round42/ig_profile_class.py','experiments/round43/check_gap_zero.py','experiments/round43/coverage_after.json','proofs/middle_support_determinant.md','reports/round44_review.md','literature/round44.md']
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
    reports={name:json.loads((HERE/name).read_text()) for name in ['domain_verification.json','determinant_verification_-1.json','determinant_verification_1.json','physical_model_verification.json','claude_example_verification.json']}
    assert all(r['status']=='PASS' for r in reports.values())
    ds=[reports['determinant_verification_'+str(s)+'.json'] for s in (-1,1)]
    assert sum(r['coefficients'] for r in ds)==92400 and sum(len(r['mutations_rejected']) for r in ds)==24
    assert sum(len(r['charts']) for r in ds)==56
    assert reports['claude_example_verification.json']['IG_class']['status']=='INCOMPATIBLE'
    scientific_replays=0
    if not args.baseline:
        with tempfile.TemporaryDirectory(prefix='finite-causal-round44-') as folder:
            commands=[('check_domains.py',[],'domain_verification.json'),('check_determinant.py',['--sign','-1'],'determinant_verification_-1.json'),('check_determinant.py',['--sign','1'],'determinant_verification_1.json'),('check_physical_model.py',[],'physical_model_verification.json'),('check_claude_example.py',[],'claude_example_verification.json')]
            for script,extra,report in commands:
                output=Path(folder)/report
                subprocess.run([sys.executable,'-B',str(HERE/script),*extra,'--output',str(output)],cwd=ROOT,check=True,text=True,capture_output=True,timeout=550)
                assert stable(json.loads(output.read_text()))==stable(reports[report]),report
                scientific_replays+=1
    p=ROOT/'experiments/round44_claude';meta=json.loads((p/'provenance.json').read_text());raw=json.loads((p/'result.json').read_text())
    assert meta['calls']==1 and meta['timeout_seconds']==1800 and meta['effort']=='high' and list(raw['modelUsage'])==['claude-opus-5-5']
    assert meta['run']['returncode']==0 and not meta['run']['timed_out']
    for name,h in meta['sha256'].items():assert sha256((p/name).read_bytes()).hexdigest()==h,name
    verify_inventory(before)
    result=dict(status='PASS',mode='baseline' if args.baseline else 'full_new_checks',scientific_replays=scientific_replays,determinant_coefficients=92400,determinant_charts=56,certificate_mutations=24,geometry_mutations=4,manifest_mutations=1,newly_excluded_cases=0,remaining_signed_cases=40,claude_calls=1,claude_prompt_correction='v0_y=r, original prompt l retained; no incorrect-model result accepted',sha256=before,elapsed_seconds=time.monotonic()-start)
    if args.report:args.report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()

"""Reproduce H43 and its context; baseline verifies frozen, already checked outputs."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2]

def inventory():
    paths=[]
    for name in ('round43','round43_lower','round43_claude'):
        paths.extend(p for p in (ROOT/'experiments'/name).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and not(name=='round43' and p.name=='reproduction.json'))
    paths.extend(ROOT/p for p in ('proofs/lower_physical_obstruction.md','reports/round43_review.md','literature/round43.md'))
    return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(set(paths))}

def stable(value):
    if isinstance(value,dict):return {k:stable(v) for k,v in value.items() if k!='elapsed_seconds'}
    if isinstance(value,list):return [stable(v) for v in value]
    return value

def main():
    signal.alarm(590);parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path);parser.add_argument('--baseline',action='store_true');args=parser.parse_args();start=time.monotonic();before=inventory()
    if not args.report:assert before==json.loads((ROOT/'experiments/round43/reproduction.json').read_text())['sha256'],'source provenance'
    def run(arguments):return subprocess.run([sys.executable,'-B',*map(str,arguments)],cwd=ROOT,check=True,text=True,capture_output=True,timeout=550).stdout
    h=json.loads((ROOT/'experiments/round43/gap_zero_verification.json').read_text())
    assert h['status']=='PASS' and h['charts']==42 and h['coefficients']==55440 and h['mutations_rejected']==14
    assert h['certificate_sha256']==sha256((ROOT/'experiments/round43/gap_zero_certificate.json').read_bytes()).hexdigest()
    if not args.baseline:
        with tempfile.TemporaryDirectory(prefix='finite-causal-round43-') as folder:
            dest=Path(folder)/'h_verification.json';run(['experiments/round43/check_gap_zero.py','--output',dest]);assert stable(json.loads(dest.read_text()))==stable(h)
    run(['experiments/round43/coverage_after.py'])
    coverage=json.loads((ROOT/'experiments/round43/coverage_after.json').read_text())
    assert coverage['status_counts']['excluded_by_LB43']==24 and coverage['status_counts']['unresolved']==40
    p=ROOT/'experiments/round43_claude';meta=json.loads((p/'provenance.json').read_text());raw=json.loads((p/'result.json').read_text())
    for name,digest in meta['sha256'].items():assert sha256((p/name).read_bytes()).hexdigest()==digest,name
    assert meta['model_requested']=='claude-opus-5-5' and meta['effort']=='high' and meta['timeout_seconds']==1800 and meta['calls']==1
    assert meta['run']['returncode']==0 and not meta['run']['timed_out'] and list(raw['modelUsage'])==['claude-opus-5-5']
    assert inventory()==before,'sources changed during replay'
    result=dict(status='PASS',mode='baseline' if args.baseline else 'full_H_replay',H_mathematical_replay_performed=not args.baseline,
                H_preceding_verified_coefficients=55440,H_preceding_mutations_rejected=14,polynomial_and_degree_identities=22,
                newly_excluded_signed_cases=24,remaining_signed_cases=40,claude_calls=1,
                terminal_certificates='separate manifest-checked terminal job',sha256=before,elapsed_seconds=time.monotonic()-start)
    if args.report:args.report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()

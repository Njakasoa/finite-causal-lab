"""Bounded root audits; the LP42 coefficient audit is a separate job."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2]

def inventory():
    paths=[]
    for name in ('round42','round42_lower','round42_claude'):
        paths.extend(p for p in (ROOT/'experiments'/name).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and not(name=='round42' and p.name=='reproduction.json'))
    paths.extend(ROOT/p for p in ('proofs/lower_support_determinant.md','proofs/lower_support_obstruction.md','reports/round42_review.md','literature/round42.md'))
    return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(set(paths))}

def stable(value):
    if isinstance(value,dict):return {k:stable(v) for k,v in value.items() if k!='elapsed_seconds'}
    if isinstance(value,list):return [stable(v) for v in value]
    return value

def main():
    signal.alarm(590);parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path);args=parser.parse_args();start=time.monotonic();before=inventory()
    if not args.report:assert before==json.loads((ROOT/'experiments/round42/reproduction.json').read_text())['sha256'],'source provenance'
    def run(arguments):return subprocess.run([sys.executable,'-B',*map(str,arguments)],cwd=ROOT,check=True,text=True,capture_output=True,timeout=550).stdout
    jobs=[('experiments/round42/check_domains.py','domain_verification.json','experiments/round42',[]),
          ('experiments/round42/check_determinant.py','determinant_verification.json','experiments/round42',[]),
          ('experiments/round42/check_contract.py','contract_verification.json','experiments/round42',[]),
          ('experiments/round42/check_sign_counterexamples.py','sign_counterexample_verification.json','experiments/round42',[]),
          ('experiments/round42/ig_profile_class.py','ig_class_verification.json','experiments/round42',['--verify']),
          ('experiments/round42_claude/check_candidates.py','candidate_verification.json','experiments/round42_claude',[])]
    with tempfile.TemporaryDirectory(prefix='finite-causal-round42-') as folder:
        dest=Path(folder)
        for script,name,source,extra in jobs:
            run([script,*extra,'--output',dest/name])
            assert stable(json.loads((dest/name).read_text()))==stable(json.loads((ROOT/source/name).read_text())),name
    p=ROOT/'experiments/round42_claude';meta=json.loads((p/'provenance.json').read_text());raw=json.loads((p/'result.json').read_text())
    for name,digest in meta['sha256'].items():assert sha256((p/name).read_bytes()).hexdigest()==digest,name
    assert meta['model_requested']=='claude-opus-5-5' and meta['effort']=='high' and meta['timeout_seconds']==1800 and meta['calls']==1
    assert meta['run']['returncode']==0 and not meta['run']['timed_out'] and list(raw['modelUsage'])==['claude-opus-5-5']
    assert inventory()==before,'sources changed during replay'
    result=dict(status='PASS',root_mutations_rejected=4,geometry_domains=4,geometry_simplexes=42,determinant_coefficients=69300,
                support_margin_identities=12,support_order_contracts=4,actual_ig_sign_counterexamples=2,sign_evaluations=4,
                bounded_calendar_cases=6969,claude_endpoint_examples=2,claude_calls=1,
                critical_polynomial_certificates='separate all-domain job',sha256=before,elapsed_seconds=time.monotonic()-start)
    if args.report:args.report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()

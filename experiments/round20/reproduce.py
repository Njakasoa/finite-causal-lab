"""Bounded local regeneration of FC/FX plus the independent Claude audit."""
from hashlib import sha256
from pathlib import Path
import argparse,json,platform,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))


def inventory():
    paths=[]
    for directory in ('experiments/round20','experiments/round20_family','experiments/round20_claude'):
        for p in (ROOT/directory).iterdir():
            if p.is_file() and p != ROOT/'experiments/round20/reproduction.json':paths.append(p)
    paths.extend(ROOT/p for p in ('certificates/forced_family_exact.py','tests/test_forced_family_exact.py',
                 'proofs/forced_covariance_family.md','proofs/forced_covariance_exact.md',
                 'proofs/quantitative_covariance_gap.md','literature/round20.md',
                 'experiments/round19/explore_attainment.py','experiments/round19/analyze_obstruction.py'))
    return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(paths)}


def run(report=None):
    start=time.monotonic();before=inventory()
    if report is None:
        old=json.loads((ROOT/'experiments/round20/reproduction.json').read_text())
        if old['sha256']!=before:raise ValueError('provenance changed')
    from certificates.forced_family_exact import verify
    from experiments.round20.audit_claude import check
    with tempfile.TemporaryDirectory(prefix='finite-causal-round20-') as temp:
        path=Path(temp)/'certificate.json'
        subprocess.run([sys.executable,'-B','experiments/round20/symbolic_family.py',str(path)],
                       cwd=ROOT,check=True,capture_output=True,timeout=580)
        if path.read_bytes()!=(ROOT/'experiments/round20/symbolic_family_candidate.json').read_bytes():
            raise ValueError('universal certificate bytes changed')
        universal=verify(json.loads(path.read_text()))
    coefficient_review=subprocess.run([sys.executable,'-B','experiments/round20_family/review_coefficients.py'],
                                     cwd=ROOT,check=True,capture_output=True,text=True,timeout=580)
    family=subprocess.run([sys.executable,'-B','experiments/round20_family/reproduce.py'],
                          cwd=ROOT,check=True,capture_output=True,text=True,timeout=580)
    if before!=inventory():raise ValueError('files changed during reproduction')
    result=dict(status='PASS',universal=universal,coefficient_review=json.loads(coefficient_review.stdout),family=json.loads(family.stdout),claude_audit=check(),
                regenerated_certificates=2,all_certificate_bytes_identical=True,sha256=before,
                python=platform.python_version(),elapsed_seconds=time.monotonic()-start,
                max_simultaneous_computations=1,process_limit_seconds=590,
                proof_scope='FX universal identities and signs; integer limit additionally uses FC,IG,ES,EL')
    if report:
        with report.open('x') as f:f.write(json.dumps(result,sort_keys=True,indent=2)+'\n')
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path);args=parser.parse_args()
    signal.alarm(590)
    print(json.dumps(run(args.report),sort_keys=True,indent=2))

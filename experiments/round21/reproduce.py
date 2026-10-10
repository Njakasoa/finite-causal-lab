"""Regenerate fixed-profile witnesses and check the frozen round21 evidence."""
from hashlib import sha256
from pathlib import Path
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))


def inventory():
    paths=[]
    for name in ('experiments/round21','experiments/round21_escape','experiments/round21_claude'):
        for p in (ROOT/name).iterdir():
            if p.is_file() and p!=ROOT/'experiments/round21/reproduction.json':paths.append(p)
    paths.extend(ROOT/p for p in ('proofs/variance_escape_profiles.md','certificates/variance_escape_profiles.py',
                                 'tests/test_variance_escape_profiles.py','tests/test_central_profile_feasibility.py',
                                 'proofs/variance_escape.md','literature/round21.md'))
    return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(paths)}


def run(report=None):
    start=time.monotonic();before=inventory()
    if report is None:
        previous=json.loads((ROOT/'experiments/round21/reproduction.json').read_text())
        if before!=previous['sha256']:raise ValueError('provenance changed')
    manifest=json.loads((ROOT/'experiments/round21_escape/manifest.json').read_text())
    for section in ('input_sha256','protected_sha256'):
        for path,digest in manifest[section].items():
            if sha256((ROOT/path).read_bytes()).hexdigest()!=digest:raise ValueError('agent provenance changed: '+path)
    from certificates.variance_escape_profiles import verify
    from experiments.round21_escape.verify_profiles import verify_object
    from experiments.round21_escape.verify_bounds import verify as verify_bound
    from experiments.round21.check_finite_fibres import run as verify_fibres
    with tempfile.TemporaryDirectory(prefix='finite-causal-round21-') as tmp:
        p=Path(tmp)/'profiles.json'
        subprocess.run([sys.executable,'-B','experiments/round21/build_profiles.py',str(p)],cwd=ROOT,check=True,timeout=580)
        if p.read_bytes()!=(ROOT/'experiments/round21/profile_certificate.json').read_bytes():raise ValueError('certificate bytes changed')
        checked=verify(json.loads(p.read_text()))
        cp=Path(tmp)/'central.json'
        subprocess.run([sys.executable,'-B','experiments/round21_escape/build_profiles.py',str(cp)],cwd=ROOT,check=True,timeout=580,capture_output=True)
        if cp.read_bytes()!=(ROOT/'experiments/round21_escape/profile_feasibility.json').read_bytes():raise ValueError('central certificate bytes changed')
        central=verify_object(json.loads(cp.read_text()))
        bp=Path(tmp)/'bounds.json'
        subprocess.run([sys.executable,'-B','experiments/round21_escape/build_bounds.py',str(bp),
                        str(ROOT/'experiments/round21_escape/ternary_new.jsonl'),'--exact-only','--limit','20'],
                       cwd=ROOT,check=True,timeout=580,capture_output=True)
        if bp.read_bytes()!=(ROOT/'experiments/round21_escape/exact_bounds.json').read_bytes():raise ValueError('bound certificate bytes changed')
        bounds=[verify_bound(record) for record in json.loads(bp.read_text())['records']]
        if len(bounds)!=20 or not all(b['exact'] for b in bounds):raise ValueError('bound coverage')
        audit=json.loads(subprocess.run([sys.executable,'-B','experiments/round21_escape/audit_checks.py'],
                                        cwd=ROOT,check=True,timeout=580,capture_output=True,text=True).stdout)
        if not audit['verified'] or audit['rejected']!=8:raise ValueError('corruption audit')
        fibres=verify_fibres()
        if json.dumps(fibres,indent=2,sort_keys=True)+'\n'!=(ROOT/'experiments/round21/finite_fibres.json').read_text():raise ValueError('exhaustive certificate changed')
    if before!=inventory():raise ValueError('sources changed during verification')
    result=dict(status='PASS',profiles=checked,central=central,exact_minimal_face_optima=len(bounds),additional_corruptions_rejected=audit['rejected'],
                exhaustive_multisets=fibres['total_multisets'],exhaustive_profiles=fibres['total_profiles'],all_certificate_bytes_identical=True,sha256=before,
                max_simultaneous_computations=1,process_limit_seconds=590,elapsed_seconds=time.monotonic()-start)
    if report:
        with report.open('x') as f:f.write(json.dumps(result,sort_keys=True,indent=2)+'\n')
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path);args=parser.parse_args()
    signal.alarm(590);print(json.dumps(run(args.report),sort_keys=True,indent=2))

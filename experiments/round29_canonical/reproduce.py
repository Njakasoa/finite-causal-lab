"""Sequential reproduction with one bounded calculation child at a time."""
from pathlib import Path
import hashlib,json,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent


def run(args,success=True):
    result=subprocess.run([sys.executable,'-B',*map(str,args)],cwd=ROOT,
                          capture_output=True,text=True,timeout=460)
    if success and result.returncode:
        raise RuntimeError(result.stdout+result.stderr)
    if not success and result.returncode==0:raise AssertionError('failed archive accepted')
    return result


def main():
    start=time.monotonic();manifest=json.loads((HERE/'manifest.json').read_text())
    for entry in manifest['files']:
        data=(ROOT/entry['path']).read_bytes()
        assert hashlib.sha256(data).hexdigest()==entry['sha256'],entry['path']
    with tempfile.TemporaryDirectory(prefix='finite-causal-round29-')as td:
        td=Path(td);certificate=td/'certificate.json';verification=td/'verification.json'
        run([HERE/'build.py',certificate])
        assert certificate.read_bytes()==(HERE/'certificate.json').read_bytes()
        run([HERE/'check.py',certificate,verification])
        assert verification.read_bytes()==(HERE/'verification.json').read_bytes()
        run([HERE/'check.py',HERE/'failed_projection.json'],success=False)
        report=json.loads(verification.read_text())
    print(json.dumps(dict(status='PASS',checked_hashes=len(manifest['files']),
       deterministic_certificate=True,deterministic_verification=True,
       global_cases=2,label_cells=sum(c['label_cells']for c in report['cases']),
       curved_active=report['obstruction']['active'],distinct_projections=14,
       conditional_strata=4,rejected_mutations=len(report['rejected_mutations']),
       rejected_archived_failure=1,seconds=round(time.monotonic()-start,6)),sort_keys=True))

if __name__=='__main__':main()

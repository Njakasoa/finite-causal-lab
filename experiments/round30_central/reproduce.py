"""Sequential byte-for-byte regeneration; discovery archives are hash-only."""
from pathlib import Path
import hashlib,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2]
LOT=Path(__file__).resolve().parent


def run():
    manifest=json.loads((LOT/'manifest.json').read_text())
    for path,expected in manifest['files'].items():
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==expected,('hash mismatch',path)
    with tempfile.TemporaryDirectory(prefix='finite-causal-central30-')as folder:
        target=Path(folder);cert=target/'certificate.json';verified=target/'verification.json'
        subprocess.run([sys.executable,'-B',str(LOT/'build.py'),str(cert)],cwd=ROOT,check=True,timeout=465,capture_output=True)
        assert cert.read_bytes()==(LOT/'certificate.json').read_bytes(),'certificate regeneration'
        subprocess.run([sys.executable,'-B',str(LOT/'check.py'),str(cert),str(verified)],cwd=ROOT,check=True,timeout=465,capture_output=True)
        assert verified.read_bytes()==(LOT/'verification.json').read_bytes(),'verification regeneration'
        result=json.loads(verified.read_text())
    result.update(checked_hashes=len(manifest['files']),deterministic_certificate=True,deterministic_verification=True)
    return result


if __name__=='__main__':
    signal.alarm(470);start=time.monotonic();result=run();result['seconds']=time.monotonic()-start
    print(json.dumps(result,sort_keys=True))

"""Deterministic reproduction with sequential child computations only."""
from pathlib import Path
import hashlib,json,signal,subprocess,sys,tempfile,time

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent


def run(script,path):
    return subprocess.run([sys.executable,str(HERE/script),str(path)],cwd=ROOT,
                          capture_output=True,text=True,check=True,timeout=470).stdout


def main():
    started=time.monotonic();manifest=json.loads((HERE/'manifest.json').read_text())
    for path,digest in manifest['sha256'].items():
        if hashlib.sha256((ROOT/path).read_bytes()).hexdigest()!=digest:
            raise AssertionError('manifest mismatch '+path)
    with tempfile.TemporaryDirectory(prefix='round27_profiles_') as temporary:
        regenerated=Path(temporary)/'cases.json'
        run('build.py',regenerated)
        if regenerated.read_bytes()!=(HERE/'cases.json').read_bytes():
            raise AssertionError('nondeterministic certificate')
        checked=json.loads(run('check.py',regenerated))
    checked.pop('seconds')
    if checked!=json.loads((HERE/'verification.json').read_text()):
        raise AssertionError('verification summary differs')
    print(json.dumps(dict(status='PASS',selected_classes=3,minimal_profiles=16,
                          arithmetic_attainers=3,farkas_separations=13,
                          integer_cp_seeds=6,invalid_mutations=8,
                          checked_hashes=len(manifest['sha256']),
                          deterministic_certificate=True,
                          seconds=time.monotonic()-started),sort_keys=True))


if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('470seconds')))
    signal.alarm(470);main()

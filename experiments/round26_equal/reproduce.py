"""Reproduce the three selected scalar-equality classes; sequential children."""
from pathlib import Path
import hashlib, json, signal, subprocess, sys, tempfile, time

ROOT=Path(__file__).resolve().parents[2]
DIRECTORY=Path(__file__).resolve().parent


def run(script,argument):
    result=subprocess.run([sys.executable,str(DIRECTORY/script),str(argument)],
                          cwd=ROOT,check=True,capture_output=True,text=True,timeout=470)
    return result.stdout


def main():
    started=time.monotonic()
    manifest=json.loads((DIRECTORY/'manifest.json').read_text())
    for relative,digest in manifest['sha256'].items():
        actual=hashlib.sha256((ROOT/relative).read_bytes()).hexdigest()
        if actual!=digest:
            raise AssertionError('manifest mismatch: '+relative)
    with tempfile.TemporaryDirectory(prefix='round26_equal_') as temporary:
        regenerated=Path(temporary)/'cases.json'
        discovery=run('build_cases.py',regenerated)
        if regenerated.read_bytes()!=(DIRECTORY/'cases.json').read_bytes():
            raise AssertionError('nonreproducible exact certificate')
        verification=json.loads(run('check_cases.py',regenerated))
    verification.pop('seconds')
    archived=json.loads((DIRECTORY/'verification.json').read_text())
    if verification!=archived:
        raise AssertionError('verification summary differs from archive')
    print(json.dumps(dict(status='PASS',selected_classes=3,profiles=5,
                          rational_scalar_attainers=3,farkas_separations=2,
                          integer_cp_seeds=6,invalid_mutations=8,
                          checked_hashes=len(manifest['sha256']),
                          deterministic_certificate=True,
                          seconds=time.monotonic()-started),sort_keys=True))


if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('470seconds')))
    signal.alarm(470)
    main()

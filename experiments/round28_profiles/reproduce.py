"""Verify hashes, regenerate bytes, then check in sequential children."""
from pathlib import Path
import hashlib, json, signal, subprocess, sys, tempfile, time

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent


def run(script,path):
    return subprocess.run([sys.executable,str(HERE/script),str(path)],cwd=ROOT,
                          capture_output=True,text=True,check=True,timeout=470).stdout


def main():
    started=time.monotonic()
    manifest=json.loads((HERE/'manifest.json').read_text())
    for path,digest in manifest['sha256'].items():
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest,path
    with tempfile.TemporaryDirectory(prefix='round28_profiles_') as temporary:
        regenerated=Path(temporary)/'certificate.json'
        run('build.py',regenerated)
        assert regenerated.read_bytes()==(HERE/'certificate.json').read_bytes()
        checked=json.loads(run('check.py',regenerated))
    checked.pop('seconds')
    assert checked==json.loads((HERE/'verification.json').read_text())
    print(json.dumps(dict(status='PASS',checked_hashes=len(manifest['sha256']),
                          deterministic_certificate=True,profiles=checked['profiles'],
                          asymmetric_profiles=checked['asymmetric_profiles'],
                          dual_cells=checked['dual_cells'],
                          reference_primal_cells=checked['reference_primal_cells'],
                          invalid_mutations=checked['invalid_mutations'],
                          rejected_unbounded_extension=checked['rejected_unbounded_extension'],
                          seconds=time.monotonic()-started),sort_keys=True))


if __name__=='__main__':
    signal.alarm(470);main()

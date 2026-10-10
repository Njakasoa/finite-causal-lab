"""Sequential deterministic reproduction; discovery iterates are not rerun."""
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import json
import signal
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent


def run(script,*args):
    result=subprocess.run([sys.executable,'-B',str(HERE/script),*map(str,args)],
        cwd=ROOT,capture_output=True,text=True,timeout=460)
    if result.returncode:
        raise ValueError(result.stdout+result.stderr)


def main():
    start=time.monotonic()
    manifest=json.loads((HERE/'manifest.json').read_text())
    for item in manifest['files']:
        data=(ROOT/item['path']).read_bytes()
        if len(data)!=item['bytes'] or hashlib.sha256(data).hexdigest()!=item['sha256']:
            raise ValueError('changed file '+item['path'])
    with TemporaryDirectory(prefix='finite-causal-round31-') as temp:
        temp=Path(temp); cert=temp/'certificate.json'; check=temp/'verification.json'
        archive=temp/'archive_review.json'
        run('build.py',cert)
        if cert.read_bytes()!=(HERE/'certificate.json').read_bytes():
            raise ValueError('nondeterministic certificate')
        run('check.py',cert,check)
        if check.read_bytes()!=(HERE/'verification.json').read_bytes():
            raise ValueError('nondeterministic independent verification')
        run('archive_review.py',archive)
        if archive.read_bytes()!=(HERE/'archive_review.json').read_bytes():
            raise ValueError('nondeterministic archive extraction')
        result=json.loads(check.read_text())
    result.update(checked_hashes=len(manifest['files']),
                  deterministic_certificate=True,deterministic_verification=True,
                  deterministic_archive_review=True,seconds=time.monotonic()-start)
    print(json.dumps(result,sort_keys=True))


if __name__=='__main__':
    signal.alarm(460)
    main()

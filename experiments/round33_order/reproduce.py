"""Rebuild and verify one exact case sequentially; no discovery rerun."""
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
    if result.returncode: raise ValueError(result.stdout+result.stderr)


def main():
    start=time.monotonic()
    manifest=json.loads((HERE/'manifest.json').read_text())
    for item in manifest['files']:
        data=(ROOT/item['path']).read_bytes()
        if len(data)!=item['bytes'] or hashlib.sha256(data).hexdigest()!=item['sha256']:
            raise ValueError('changed file '+item['path'])
    with TemporaryDirectory(prefix='finite-causal-round33-') as temp:
        temp=Path(temp); cert=temp/'certificate.json'; check=temp/'verification.json'
        run('build.py',cert)
        if cert.read_bytes()!=(HERE/'certificate.json').read_bytes():
            raise ValueError('nondeterministic certificate')
        run('check.py',cert,check)
        if check.read_bytes()!=(HERE/'verification.json').read_bytes():
            raise ValueError('nondeterministic independent verification')
        result=json.loads(check.read_text())
    result.update(checked_hashes=len(manifest['files']),
                  deterministic_certificate=True,deterministic_verification=True,
                  seconds=time.monotonic()-start)
    print(json.dumps(result,sort_keys=True))


if __name__=='__main__':
    signal.alarm(460)
    main()

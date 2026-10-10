"""Hash checks followed by one independent exhaustive verification child."""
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


def main():
    start=time.monotonic()
    manifest=json.loads((HERE/'manifest.json').read_text())
    for item in manifest['files']:
        data=(ROOT/item['path']).read_bytes()
        if len(data)!=item['bytes'] or hashlib.sha256(data).hexdigest()!=item['sha256']:
            raise ValueError('changed file '+item['path'])
    with TemporaryDirectory(prefix='finite-causal-full33-') as temp:
        output=Path(temp)/'verification.json'
        child=subprocess.run([sys.executable,'-B',str(HERE/'check.py'),
            str(ROOT/'experiments/round33/full_circuits.json'),str(output)],
            cwd=ROOT,capture_output=True,text=True,timeout=580)
        if child.returncode: raise ValueError(child.stdout+child.stderr)
        if output.read_bytes()!=(HERE/'verification.json').read_bytes():
            raise ValueError('nondeterministic independent verification')
        result=json.loads(output.read_text())
    print(json.dumps(dict(status='PASS',circuits=result['circuits'],
        checked_hashes=len(manifest['files']),rejected_mutations=len(result['rejected_mutations']),
        parity_tetrahedra=result['parity_tetrahedra'],
        exhaustive_subsets=sum(row['subsets'] for row in result['layers']),
        deterministic_verification=True,seconds=time.monotonic()-start),sort_keys=True))


if __name__=='__main__':
    signal.alarm(590)
    main()

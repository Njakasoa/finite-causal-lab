"""Replay the three newly reviewed round79 controls offline and sequentially."""
from pathlib import Path
from hashlib import sha256
import json
import signal
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def stable(value):
    if isinstance(value, dict):
        return {k: stable(v) for k, v in value.items() if k != 'elapsed_seconds'}
    if isinstance(value, list):
        return [stable(v) for v in value]
    return value


def main():
    signal.alarm(540)
    started = time.monotonic()
    manifest_path = HERE / 'manifest.json'
    manifest_hash = sha256(manifest_path.read_bytes()).hexdigest()
    manifest = json.loads(manifest_path.read_text())
    assert manifest['status'] == 'FROZEN_REVIEWED_ROUND79'
    for path, digest in manifest['sha256'].items():
        assert sha256((ROOT / path).read_bytes()).hexdigest() == digest, path
    checks = []
    with tempfile.TemporaryDirectory(prefix='fcl79_replay_') as temporary:
        for index, item in enumerate(manifest['checks']):
            output = Path(temporary) / f'check{index}.json'
            command = [sys.executable, '-B', '-m', item['module'], '--output', str(output)]
            process = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=540)
            if process.returncode:
                archive = HERE / ('replay_failure_' + str(time.time_ns()) + '.json')
                archive.write_text(json.dumps(dict(command=command, returncode=process.returncode,
                                                  stdout=process.stdout, stderr=process.stderr), indent=2) + '\n')
                raise AssertionError(str(archive))
            actual = json.loads(output.read_text())
            expected = json.loads((ROOT / item['expected']).read_text())
            assert actual['status'].startswith('PASS') and stable(actual) == stable(expected), item['module']
            checks.append(dict(module=item['module'], status=actual['status'],
                               elapsed_seconds=actual.get('elapsed_seconds')))
    for path, digest in manifest['sha256'].items():
        assert sha256((ROOT / path).read_bytes()).hexdigest() == digest, ('post-replay mutation', path)
    assert sha256(manifest_path.read_bytes()).hexdigest() == manifest_hash
    result = dict(status='PASS', part='round79', actual_checks_replayed=len(checks), checks=checks,
                  scientific_summary=manifest['scientific_summary'], sha256=manifest['sha256'],
                  root_manifest_sha256=manifest_hash, claude_relaunched=False,
                  historical_tests_relaunched=False, elapsed_seconds=time.monotonic() - started)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()

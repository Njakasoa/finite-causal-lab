#!/usr/bin/env python3
"""Local bounded PB-return compilation with one shared Lean-process lock."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

SESSION = Path(__file__).resolve().parent
ROOT = SESSION.parents[1] / 'formal/degree_six'
module = sys.argv[1]
source = ROOT / (module.replace('.', '/') + '.lean')
base = SESSION / f'general_return_attempt_{time.time_ns()}_{module.replace(".", "_")}'
snapshot = base.with_suffix('.lean')
snapshot.write_bytes(source.read_bytes())
output = ROOT / '.lake/build/lib/lean' / (module.replace('.', '/') + '.olean')
output.parent.mkdir(parents=True, exist_ok=True)
env = os.environ.copy()
env['PATH'] = str(ROOT / '.tools/lean-4.34.1-linux/bin') + ':' + env['PATH']
env['LEAN_NUM_THREADS'] = '2'
cmd = ['lake', 'env', 'lean', '-j2', '-T4000000', '-o', str(output), str(source)]
start = time.monotonic()
lock = open('/tmp/finite_causal_lab_lean.lock', 'a')
acquired = False
while time.monotonic() - start < 45:
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        acquired = True
        break
    except BlockingIOError:
        time.sleep(0.2)
with base.with_suffix('.log').open('w') as log:
    if not acquired:
        code = 75
        log.write('Shared Lean lock not acquired within 45 seconds; no compiler started.\n')
    else:
        proc = subprocess.Popen(cmd, cwd=ROOT, env=env, stdout=log,
                                stderr=subprocess.STDOUT, start_new_session=True)
        try:
            code = proc.wait(timeout=540)
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGTERM)
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGKILL)
                proc.wait()
            code = 124
if acquired:
    fcntl.flock(lock, fcntl.LOCK_UN)
lock.close()
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
report = {'module': module, 'command': cmd, 'cwd': str(ROOT), 'returncode': code,
          'elapsed_seconds': time.monotonic() - start, 'timeout_seconds': 540,
          'lock_timeout_seconds': 45, 'lock_acquired': acquired, 'lean_threads': 2,
          'source_sha256': sha(snapshot), 'log_sha256': sha(base.with_suffix('.log'))}
if code == 0:
    report['olean_sha256'] = sha(output)
base.with_suffix('.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report))
print(base.with_suffix('.log').read_text()[:18000])
sys.exit(code)

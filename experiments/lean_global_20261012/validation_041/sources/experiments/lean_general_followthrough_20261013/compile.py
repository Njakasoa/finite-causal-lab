#!/usr/bin/env python3
"""Archive every local Lean attempt; use the shared external flock before calling."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import signal
import subprocess
import sys
import time

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
ROOT = REPO / 'formal/degree_six'
parser = argparse.ArgumentParser()
parser.add_argument('module')
parser.add_argument('--tag', default='root')
args = parser.parse_args()
assert args.tag.replace('_', '').isalnum()
source = ROOT / (args.module.replace('.', '/') + '.lean')
stem = args.tag + '_attempt_' + str(time.time_ns()) + '_' + args.module.replace('.', '_')
base = SESSION / stem
snapshot = base.with_suffix('.lean')
snapshot.write_bytes(source.read_bytes())
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
output = ROOT / '.lake/build/lib/lean' / (args.module.replace('.', '/') + '.olean')
output.parent.mkdir(parents=True, exist_ok=True)
env = os.environ.copy()
env['PATH'] = str(ROOT / '.tools/lean-4.34.1-linux/bin') + ':' + env['PATH']
env['LEAN_NUM_THREADS'] = '2'
command = ['lake', 'env', 'lean', '-j2', '-T4000000', '-o', str(output), str(source)]
start = time.monotonic()
with base.with_suffix('.log').open('w') as log:
    proc = subprocess.Popen(command, cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT,
                            start_new_session=True)
    try:
        code = proc.wait(timeout=540)
    except subprocess.TimeoutExpired:
        os.killpg(proc.pid, signal.SIGTERM)
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGKILL); proc.wait()
        code = 124
report = {'module': args.module, 'command': command, 'cwd': str(ROOT), 'returncode': code,
          'elapsed_seconds': time.monotonic() - start, 'timeout_seconds': 540, 'lean_threads': 2,
          'source_sha256': sha(snapshot), 'source_snapshot': str(snapshot.relative_to(REPO)),
          'log_sha256': sha(base.with_suffix('.log')), 'source_unchanged_during_compilation': sha(source) == sha(snapshot)}
base.with_suffix('.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(report), flush=True)
if code:
    print(base.with_suffix('.log').read_text()[-12000:])
sys.exit(code)

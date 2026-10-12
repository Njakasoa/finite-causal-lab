#!/usr/bin/env python3
"""Compile one local module with a bounded process and retain every attempt."""
from pathlib import Path
import hashlib
import json
import os
import signal
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
LOGS = ROOT.parent.parent / "experiments/lean_degree_six_20261012"
module = sys.argv[1]
source = ROOT / (module.replace(".", "/") + ".lean")
attempts = sorted(LOGS.glob("compile_*.lean"))
prefix = LOGS / f"compile_{len(attempts)+1:03d}"
snapshot = prefix.with_suffix(".lean")
snapshot.write_bytes(source.read_bytes())
output = ROOT / ".lake/build/lib/lean" / (module.replace(".", "/") + ".olean")
output.parent.mkdir(parents=True, exist_ok=True)
env = os.environ.copy()
env["PATH"] = str(ROOT / ".tools/lean-4.34.1-linux/bin") + ":" + env["PATH"]
env["LEAN_NUM_THREADS"] = "2"
cmd = ["lake", "env", "lean", "-j2", "-T4000000", "-o", str(output), str(source)]
start = time.monotonic()
with prefix.with_suffix(".log").open("w") as f:
    proc = subprocess.Popen(cmd, cwd=ROOT, env=env, stdout=f,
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

report = {"module": module, "command": cmd, "cwd": str(ROOT), "timeout_seconds": 540,
          "lean_threads": 2, "elapsed_seconds": time.monotonic()-start, "returncode": code,
          "source_sha256": hashlib.sha256(snapshot.read_bytes()).hexdigest(),
          "snapshot": str(snapshot.relative_to(ROOT.parent.parent))}
prefix.with_suffix(".json").write_text(json.dumps(report, indent=2)+"\n")
print(json.dumps(report))
print(prefix.with_suffix(".log").read_text())
sys.exit(code)

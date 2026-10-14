#!/usr/bin/env python3
"""Sequential offline Lean attempts for the new general canonical modules."""
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

SESSION = Path(__file__).resolve().parent
ROOT = SESSION.parents[1] / "formal/degree_six"
module = sys.argv[1]
assert module.startswith("DegreeSix.GeneralPBCanonical")
source = ROOT / (module.replace(".", "/") + ".lean")
ids = [int(p.name.split("_")[3]) for p in SESSION.glob("general_canonical_attempt_[0-9][0-9][0-9]_*.lean")]
base = SESSION / (f"general_canonical_attempt_{max(ids, default=0)+1:03d}_" + module.replace(".", "_"))
snapshot = base.with_suffix(".lean")
snapshot.write_bytes(source.read_bytes())
output = ROOT / ".lake/build/lib/lean" / (module.replace(".", "/") + ".olean")
output.parent.mkdir(parents=True, exist_ok=True)
env = os.environ.copy()
env["PATH"] = str(ROOT / ".tools/lean-4.34.1-linux/bin") + ":" + env["PATH"]
env["LEAN_NUM_THREADS"] = "2"
command = ["lake", "env", "lean", "-j2", "-T4000000", "-o", str(output), str(source)]
started = time.monotonic()
with base.with_suffix(".log").open("w") as log:
    proc = subprocess.Popen(command, cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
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
report = {
    "module": module,
    "command": command,
    "cwd": str(ROOT),
    "returncode": code,
    "elapsed_seconds": time.monotonic() - started,
    "timeout_seconds": 540,
    "lean_threads": 2,
    "source_sha256": hashlib.sha256(snapshot.read_bytes()).hexdigest(),
    "log_sha256": hashlib.sha256(base.with_suffix(".log").read_bytes()).hexdigest(),
}
if code == 0:
    report["olean_sha256"] = hashlib.sha256(output.read_bytes()).hexdigest()
base.with_suffix(".json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report))
print(base.with_suffix(".log").read_text()[:24000])
sys.exit(code)

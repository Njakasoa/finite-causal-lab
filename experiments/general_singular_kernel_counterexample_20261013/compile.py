#!/usr/bin/env python3
"""Archive and compile one isolated Lean scratch attempt under the external flock."""
from pathlib import Path
import hashlib
import json
import os
import signal
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
ROOT = REPO / "formal/degree_six"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    assert len(sys.argv) == 2 and sys.argv[1].replace("_", "").isalnum()
    tag = sys.argv[1]
    name = "ExceptionalKernelCounterexampleAudit" if tag == "audit" else "ExceptionalKernelCounterexample"
    source = HERE / f"{name}.lean"
    stem = f"{tag}_attempt_{time.time_ns()}"
    snapshot = HERE / f"{stem}.lean"
    log = HERE / f"{stem}.log"
    report_path = HERE / f"{stem}.json"
    output = HERE / "build" / f"{name}.olean"
    output.parent.mkdir(exist_ok=True)
    snapshot.write_bytes(source.read_bytes())
    env = os.environ.copy()
    env["PATH"] = str(ROOT / ".tools/lean-4.34.1-linux/bin") + ":" + env["PATH"]
    env["LEAN_NUM_THREADS"] = "2"
    cmd = ["lake", "env", "lean", "-j2", "-T4000000", "-R", str(REPO),
           "-o", str(output), str(source)]
    start = time.monotonic()
    with log.open("w") as stream:
        proc = subprocess.Popen(cmd, cwd=ROOT, env=env, stdout=stream,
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
    report = {
        "source": str(source.relative_to(REPO)),
        "source_snapshot": str(snapshot.relative_to(REPO)),
        "source_sha256": sha(snapshot),
        "source_unchanged_during_compilation": sha(snapshot) == sha(source),
        "log": str(log.relative_to(REPO)),
        "log_sha256": sha(log),
        "command": cmd,
        "cwd": str(ROOT),
        "returncode": code,
        "elapsed_seconds": time.monotonic() - start,
        "timeout_seconds": 540,
        "lean_threads": 2,
        "olean": str(output.relative_to(REPO)) if output.exists() and code == 0 else None,
        "olean_sha256": sha(output) if output.exists() and code == 0 else None,
    }
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(report, ensure_ascii=False), flush=True)
    if code:
        print(log.read_text()[-15000:])
    sys.exit(code)


if __name__ == "__main__":
    main()

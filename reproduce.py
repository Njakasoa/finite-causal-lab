"""One-command, dependency-free, bounded reproduction of the archived milestone."""

from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parent


def command(arguments):
    print("RUN", " ".join(arguments), flush=True)
    result = subprocess.run([sys.executable, *arguments], cwd=ROOT,
                            env={**os.environ, "PYTHONPATH": str(ROOT / "src")},
                            capture_output=True, text=True, timeout=600)
    if result.stdout:
        print(result.stdout, end="")
    if result.stderr:
        print(result.stderr, end="")
    if result.returncode:
        raise RuntimeError(f"command failed with exit status {result.returncode}")
    return result.stdout


def main():
    started = time.perf_counter()
    print("Python", sys.version.split()[0], "| one child process at a time | 600s timeout per command")
    command(["-m", "unittest", "discover", "-s", "tests", "-v"])
    archived = ROOT / "experiments/results/certificate.json"
    run = json.loads(archived.with_name("run.json").read_text())
    for relative, expected in run["source_sha256"].items():
        path = (ROOT / relative).resolve()
        if not path.is_relative_to(ROOT) or sha256(path.read_bytes()).hexdigest() != expected:
            raise RuntimeError("archived generator source provenance differs: " + relative)
    with tempfile.TemporaryDirectory(prefix="finite-causal-reproduction-") as directory:
        command(["-m", "experiments.run", "--output", directory])
        fresh = Path(directory) / "certificate.json"
        if fresh.read_bytes() != archived.read_bytes():
            raise RuntimeError("regenerated certificate differs byte-for-byte from the archive")
        result = json.loads(command(["certificates/verify.py", str(fresh)]))
    print(json.dumps({"status": "PASS", "certificate_sha256": result["certificate_sha256"],
                      "verified_cases": len(result["verified_cases"]), "exhaustive_pairs": 256,
                      "verifier_sha256": sha256((ROOT / "certificates/verify.py").read_bytes()).hexdigest(),
                      "total_seconds": round(time.perf_counter() - started, 3)}, indent=2))


if __name__ == "__main__":
    main()

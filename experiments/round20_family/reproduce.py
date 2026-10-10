"""Rebuild bytes and run the distinct checker, one child process at a time."""

from pathlib import Path
import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
import time


ROOT = Path(__file__).resolve().parents[2]
DIRECTORY = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    started = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="reproduction-", dir=DIRECTORY) as temporary:
        generated = Path(temporary) / "certificate.json"
        build = subprocess.run([sys.executable, "-B", str(DIRECTORY / "build.py"), "--output", str(generated)],
                               cwd=ROOT, capture_output=True, text=True, timeout=590, check=True)
        expected = (DIRECTORY / "certificate.json").read_bytes()
        observed = generated.read_bytes()
        if expected != observed:
            raise ValueError("regenerated certificate differs from the archive")
        remaining = max(1, 590 - (time.monotonic() - started))
        verification = subprocess.run([sys.executable, "-B", str(DIRECTORY / "verify.py"), str(generated)],
                                      cwd=ROOT, capture_output=True, text=True, timeout=remaining, check=True)
        result = {
            "status": "PASS", "identical_bytes": True, "bytes": len(observed),
            "sha256": hashlib.sha256(observed).hexdigest(),
            "elapsed_seconds": time.monotonic() - started,
            "build_stdout": build.stdout, "verification": json.loads(verification.stdout),
        }
    encoded = json.dumps(result, sort_keys=True, indent=2) + "\n"
    if args.report is not None:
        with args.report.open("x") as report:
            report.write(encoded)
    print(encoded, end="")


if __name__ == "__main__":
    main()

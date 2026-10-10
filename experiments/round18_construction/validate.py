"""Reproduce bytes in memory, run the independent checker, record hashes."""

from hashlib import sha256
import json
from pathlib import Path
import platform
import runpy
import signal
import sys
import time


def run(output):
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError("590 seconds")))
    signal.alarm(590)
    folder = Path(__file__).resolve().parent
    root = folder.parent.parent
    certificate = folder / "certificate.json"
    started = time.perf_counter()
    namespace = runpy.run_path(str(folder / "build.py"), run_name="construction_reproduction")
    rebuilt = (json.dumps(namespace["run"](), indent=2, sort_keys=True) + "\n").encode("utf-8")
    original = certificate.read_bytes()
    if rebuilt != original:
        raise ValueError("certificate reproduction differs")
    reproduction_seconds = time.perf_counter() - started
    check_started = time.perf_counter()
    independent = runpy.run_path(str(folder / "check.py"), run_name="independent_verification")
    checks = independent["check"](certificate)
    check_seconds = time.perf_counter() - check_started
    paths = [root / "proofs" / "ternary_four_construction.md"] + [folder / filename for filename in
             ("build.py", "check.py", "validate.py", "certificate.json", "RESULTS.md")]
    fingerprints = {str(path.relative_to(root)): {"bytes": path.stat().st_size,
                    "sha256": sha256(path.read_bytes()).hexdigest()} for path in paths}
    report = {"schema": 1, "status": "PASS", "base_commit": "b666860",
              "python": platform.python_version(), "processes": 1, "time_limit_seconds": 590,
              "parameters": {"m": 3, "T": 4, "r": 1, "period": 4},
              "commands": [
                  "python3 -B experiments/round18_construction/build.py experiments/round18_construction/certificate.json",
                  "python3 -B experiments/round18_construction/check.py experiments/round18_construction/certificate.json",
                  "python3 -B experiments/round18_construction/validate.py experiments/round18_construction/validation.json"],
              "reproduction": {"bytes_identical": True, "seconds": reproduction_seconds},
              "independent_verification": {**checks, "seconds": check_seconds},
              "source_and_archive_fingerprints": fingerprints,
              "mathematical_failures": [],
              "technical_incidents": [{"issue": "default sandbox executable unavailable",
                  "detail": "codex-linux-sandbox missing; initial read commands could not start",
                  "resolution": "explicit /bin/bash and working directory, local actions authorized by auto-review"}],
              "scope": "finite exact identities and combinatorial witnesses; asymptotics require analytic proofs",
              "compiled_formalization": False, "novelty_established": False}
    with Path(output).open("x", encoding="utf-8") as stream:
        stream.write(json.dumps(report, indent=2, sort_keys=True) + "\n")
    return {"status": report["status"], "reproduction_seconds": reproduction_seconds,
            "independent_check_seconds": check_seconds,
            "certificate_bytes": len(original), "sha256": sha256(original).hexdigest(),
            "checks": checks}


if __name__ == "__main__":
    print(json.dumps(run(sys.argv[1]), indent=2, sort_keys=True))

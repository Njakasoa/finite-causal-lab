"""Read-only deterministic reproduction of robust informed preparations."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import platform
import subprocess
import sys
from tempfile import TemporaryDirectory
import time

sys.dont_write_bytecode = True
BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[1]
SOURCES = [BASE/name for name in ("build.py", "shared_seed.py", "spectral.py", "reproduce.py")]
SOURCES += [ROOT/"certificates"/name for name in ("robust_preparations.py", "robust_spectral.py")]
ARCHIVES = [BASE/name for name in ("certificate.json", "shared_seed_certificate.json", "spectral_certificate.json")]


def hashes(paths):
    return {str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest() for path in paths}


def run(report_path=None):
    start = time.monotonic()
    sources, archives = hashes(SOURCES), hashes(ARCHIVES)
    if report_path is None:
        expected = json.loads((BASE/"reproduction.json").read_text())
        if expected["source_sha256"] != sources or expected["archive_sha256"] != archives:
            raise ValueError("round6 source or archive provenance differs")
    from .build import build
    from .shared_seed import build as shared_seed
    from .spectral import build as spectral
    with TemporaryDirectory(prefix="finite-causal-round6-") as directory:
        for name, builder in (("certificate.json", build), ("shared_seed_certificate.json", shared_seed),
                              ("spectral_certificate.json", spectral)):
            path = Path(directory)/name
            path.write_text(json.dumps(builder(), indent=2, sort_keys=True)+"\n")
            if path.read_bytes() != (BASE/name).read_bytes():
                raise ValueError(f"robust preparation certificate regeneration differs: {name}")
    command = [sys.executable, "-B", str(ROOT/"certificates/robust_preparations.py"), str(ARCHIVES[0])]
    process = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=120)
    if process.returncode:
        raise ValueError(process.stdout+process.stderr)
    independent = json.loads(process.stdout)
    shared_command = [sys.executable, "-B", str(ROOT/"certificates/robust_preparations.py"),
                      "--shared-seed", str(ARCHIVES[1])]
    shared_process = subprocess.run(shared_command, cwd=ROOT, capture_output=True, text=True, timeout=120)
    if shared_process.returncode:
        raise ValueError(shared_process.stdout+shared_process.stderr)
    shared_check = json.loads(shared_process.stdout)
    spectral_command = [sys.executable, "-B", str(ROOT/"certificates/robust_spectral.py"), str(ARCHIVES[2])]
    spectral_process = subprocess.run(spectral_command, cwd=ROOT, capture_output=True, text=True, timeout=120)
    if spectral_process.returncode:
        raise ValueError(spectral_process.stdout+spectral_process.stderr)
    spectral_check = json.loads(spectral_process.stdout)
    if hashes(SOURCES) != sources or hashes(ARCHIVES) != archives:
        raise ValueError("round6 files changed during reproduction")
    report = {"schema": "robust-preparations-reproduction-v1", "verified": True, "verified_cases": 4,
              "preparation_laws_verified": independent["preparation_laws_verified"],
              "controlled_extrema_verified": independent["controlled_extrema_verified"],
              "shared_seed_counterexamples": 1, "shared_seed_check": shared_check,
              "spectral_models": spectral_check["spectral_models"], "spectral_check": spectral_check,
              "spectral_preparation_laws_verified": spectral_check["preparation_laws_verified"],
              "python": platform.python_version(), "workers": 1, "random_seed": None,
              "elapsed_seconds": time.monotonic()-start, "source_sha256": sources, "archive_sha256": archives,
              "provenance_checked": report_path is None, "command": command, "independent_check": independent,
              "scope": "finite informed-encoder witnesses and exact controller checks; global optimality is analytical"}
    if report_path is not None:
        Path(report_path).write_text(json.dumps(report, indent=2, sort_keys=True)+"\n")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    print(json.dumps(run(args.report), indent=2, sort_keys=True))

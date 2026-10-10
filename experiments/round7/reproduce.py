"""Read-only reproduction of the exact census and rational operational models."""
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
SOURCES = [BASE/name for name in ("build.py", "discover.py", "audit.py", "operational.py", "reproduce.py")]
SOURCES += [ROOT/"certificates"/name for name in
            ("integer_matrix_spectrum.py", "integer_matrix_models.py", "robust_spectral.py", "robust_preparations.py")]
SOURCES += [ROOT/"experiments/round6"/name for name in ("spectral.py", "build.py")]
ARCHIVES = [BASE/name for name in ("certificate.json", "operational_certificate.json")]
DISCOVERY = [BASE/name for name in ("discovery.json", "discovery_extension.json", "calculation2.json", "audit_results.json")]


def hashes(paths):
    return {str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest() for path in paths}


def run(report_path=None):
    start = time.monotonic()
    sources, archives, discovery = hashes(SOURCES), hashes(ARCHIVES), hashes(DISCOVERY)
    if report_path is None:
        expected = json.loads((BASE/"reproduction.json").read_text())
        if (expected["source_sha256"] != sources or expected["archive_sha256"] != archives
                or expected["discovery_sha256"] != discovery):
            raise ValueError("round7 source or archive provenance differs")
    from .build import build
    from .operational import build as operational
    with TemporaryDirectory(prefix="finite-causal-round7-") as directory:
        for name, builder in (("certificate.json", build), ("operational_certificate.json", operational)):
            target = Path(directory)/name
            target.write_text(json.dumps(builder(), indent=2, sort_keys=True)+"\n")
            if target.read_bytes() != (BASE/name).read_bytes():
                raise ValueError(f"round7 regeneration differs: {name}")
    checks = []
    commands = []
    for checker, archive in zip(("integer_matrix_spectrum.py", "integer_matrix_models.py"), ARCHIVES):
        command = [sys.executable, "-B", str(ROOT/"certificates"/checker), str(archive)]
        commands.append(command)
        result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=600)
        if result.returncode:
            raise ValueError(result.stdout+result.stderr)
        checks.append(json.loads(result.stdout))
    if hashes(SOURCES) != sources or hashes(ARCHIVES) != archives or hashes(DISCOVERY) != discovery:
        raise ValueError("round7 files changed during reproduction")
    report = {"schema": "integer-matrix-reproduction-v1", "verified": True,
              "verified_cases": 3, "preparation_laws_verified": 23,
              "verified_global_matrix_optima": checks[0]["verified_global_matrix_optima"],
              "verified_binary_restrictions": checks[0]["verified_binary_restrictions"],
              "covered_matrices": checks[0]["covered_matrices"],
              "python": platform.python_version(), "workers": 1, "random_seed": None,
              "elapsed_seconds": time.monotonic()-start, "source_sha256": sources,
              "archive_sha256": archives, "discovery_sha256": discovery,
              "provenance_checked": report_path is None, "commands": commands,
              "independent_spectrum_check": checks[0], "independent_operational_check": checks[1],
              "scope": "Exhaustive exact finite matrix optima and complete conditional laws; the link to all common-encoder models uses the analytic spectral reduction."}
    if report_path is not None:
        Path(report_path).write_text(json.dumps(report, indent=2, sort_keys=True)+"\n")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    print(json.dumps(run(args.report), indent=2, sort_keys=True))

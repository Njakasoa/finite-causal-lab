"""Read-only reproduction of the nonuniform certificates and source provenance."""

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
SOURCES = [BASE/name for name in ("search.py", "certify.py", "optimal_counts.py", "reproduce.py")]
SOURCES += [ROOT/"certificates"/name for name in ("nonuniform.py", "nonuniform_optima.py")]
ARCHIVES = [BASE/name for name in ("search_results.json", "certificate.json", "optimal_counts.json")]


def hashes(paths):
    return {str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest() for path in paths}


def run(report_path=None):
    start = time.monotonic()
    source_hashes, archive_hashes = hashes(SOURCES), hashes(ARCHIVES)
    if report_path is None:
        expected = json.loads((BASE/"reproduction.json").read_text())
        if expected["source_sha256"] != source_hashes or expected["archive_sha256"] != archive_hashes:
            raise ValueError("round5 source or archive provenance differs")
    from .certify import build
    from .optimal_counts import build as optimal_counts
    with TemporaryDirectory(prefix="finite-causal-round5-") as folder:
        for name, builder in (("certificate.json", build), ("optimal_counts.json", optimal_counts)):
            temporary = Path(folder)/name
            temporary.write_text(json.dumps(builder(), indent=2, sort_keys=True)+"\n")
            if temporary.read_bytes() != (BASE/name).read_bytes():
                raise ValueError(f"nonuniform certificate regeneration differs: {name}")
    command = [sys.executable, "-B", str(ROOT/"certificates/nonuniform.py"), str(BASE/"certificate.json")]
    result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, timeout=600)
    if result.returncode:
        raise ValueError(result.stdout+result.stderr)
    verified = json.loads(result.stdout)
    optimal_command = [sys.executable, "-B", str(ROOT/"certificates/nonuniform_optima.py"), str(BASE/"optimal_counts.json")]
    optimal_result = subprocess.run(optimal_command, cwd=ROOT, text=True, capture_output=True, timeout=600)
    if optimal_result.returncode:
        raise ValueError(optimal_result.stdout+optimal_result.stderr)
    optimal_verified = json.loads(optimal_result.stdout)
    if source_hashes != hashes(SOURCES) or archive_hashes != hashes(ARCHIVES):
        raise ValueError("round5 sources or archives changed during reproduction")
    report = {"schema": "nonuniform-reproduction-v1", "verified": True,
              "verified_witnesses": verified["verified_witnesses"], "nonuniform_instances": 40,
              "verified_balanced_exclusions": 1, "integer_dual_witnesses": 9,
              "certified_global_optima": optimal_verified["certified_global_optima"],
              "python": platform.python_version(), "workers": 1, "elapsed_seconds": time.monotonic()-start,
              "provenance_checked": report_path is None, "source_sha256": source_hashes,
              "archive_sha256": archive_hashes, "command": command, "independent_check": verified,
              "optimal_count_command": optimal_command, "optimal_count_check": optimal_verified,
              "scope": "finite witnesses, balanced-class exclusion, and global count optima conditional on analytical scalar characterization"}
    if report_path is not None:
        Path(report_path).write_text(json.dumps(report, indent=2, sort_keys=True)+"\n")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    print(json.dumps(run(args.report), indent=2, sort_keys=True))

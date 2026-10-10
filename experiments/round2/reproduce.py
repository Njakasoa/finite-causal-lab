"""Regenerate round-two certificates byte-for-byte and run independent checkers."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "src"))
try:
    from .models import archive_witness
    from .controlled import build
    from .search_star import build_certificate
except ImportError:
    from models import archive_witness
    from controlled import build
    from search_star import build_certificate


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", type=Path, help="explicitly save a new provenance manifest")
    args = parser.parse_args()
    started = time.monotonic()
    source_paths = list(HERE.glob("*.py")) + [ROOT / "src/finite_causal/core.py",
                                              ROOT / "src/finite_causal/__init__.py",
                                              ROOT / "certificates/verify.py"]
    hashes = {str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest()
              for path in sorted(source_paths)}
    manifest_path = HERE / "reproduction.json"
    provenance_verified = False
    if args.report is None and manifest_path.exists():
        expected = json.loads(manifest_path.read_text())
        if expected["source_sha256"] != hashes:
            raise ValueError("source provenance differs from archived reproduction.json")
        provenance_verified = True
    with tempfile.TemporaryDirectory(prefix=".regenerate-", dir=HERE) as directory:
        regenerated = Path(directory) / "switching_witness.json"
        archive_witness(regenerated)
        if regenerated.read_bytes() != (HERE / regenerated.name).read_bytes():
            raise ValueError("switching witness did not regenerate identically")
        controlled = Path(directory) / "controlled_certificates.json"
        controlled.write_text(json.dumps(build(), indent=2, sort_keys=True) + "\n")
        if controlled.read_bytes() != (HERE / controlled.name).read_bytes():
            raise ValueError("controlled certificates did not regenerate identically")
        stars = Path(directory) / "star_certificates.json"
        stars.write_text(json.dumps(build_certificate(), indent=2, sort_keys=True) + "\n")
        if stars.read_bytes() != (HERE / stars.name).read_bytes():
            raise ValueError("star certificates did not regenerate identically")
    verified = []
    for script in ("verify_witness.py", "verify_controlled.py", "verify_star.py"):
        result = subprocess.run([sys.executable, "-B", str(HERE / script)], check=True,
                                capture_output=True, text=True, timeout=600)
        verified.append(json.loads(result.stdout))
    report = {"status": "PASS", "command": "PYTHONPATH=src python3 -m experiments.round2.reproduce",
              "python": platform.python_version(), "workers": 1,
              "provenance_verified_against_archive": provenance_verified,
              "byte_identical_regeneration": True, "verified": verified,
              "elapsed_seconds": time.monotonic() - started,
              "source_sha256": hashes}
    if args.report is not None:
        args.report.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

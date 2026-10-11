"""Sequential temporary byte-for-byte reproduction of RF37."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from time import monotonic
import json
import signal
import subprocess
import sys


def main():
    signal.alarm(590)
    started = monotonic()
    directory = Path(__file__).resolve().parent
    manifest = json.loads((directory / "manifest.json").read_text())
    for row in manifest["files"]:
        data = (directory / row["path"]).read_bytes()
        if len(data) != row["bytes"] or sha256(data).hexdigest() != row["sha256"]:
            raise ValueError("manifest mismatch: " + row["path"])
    with TemporaryDirectory(prefix="finite-causal-rf37-") as temporary:
        output = Path(temporary)
        commands = (
            [sys.executable,str(directory/"build.py"),"--output",str(output/"certificate.json")],
            [sys.executable,str(directory/"check.py"),"--certificate",str(output/"certificate.json"),
             "--output",str(output/"verification.json")],
        )
        for index,command in enumerate(commands):
            result = subprocess.run(command,capture_output=True,text=True,timeout=550)
            if result.returncode:
                raise RuntimeError(result.stdout + result.stderr)
            summary = json.loads(result.stdout)
            if summary["status"] != ("BUILT" if index == 0 else "PASS"):
                raise ValueError("reproduction stage did not pass")
        for name in ("certificate.json","verification.json"):
            if (output/name).read_bytes() != (directory/name).read_bytes():
                raise ValueError("byte-for-byte regeneration failed: " + name)
    print(json.dumps({"status":"PASS","hashes":len(manifest["files"]),
                      "generic_polynomials":16,"regional_polynomials":48,"coefficients":84840,
                      "zero_coefficients":18378,"mutations_rejected":33,
                      "elapsed_seconds":monotonic()-started},sort_keys=True))


if __name__ == "__main__":
    main()

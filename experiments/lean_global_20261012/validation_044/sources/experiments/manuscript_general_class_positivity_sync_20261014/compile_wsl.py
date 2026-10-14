#!/usr/bin/env python3
"""Render accepted 0.17 only after ROOT_RELEASE_G040, offline in WSL.

No download/install action is implemented. Each actual render retains source,
command, logs, any PDF and metadata, including failed or timed-out attempts.
"""
from pathlib import Path
import json
import os
import platform
import signal
import subprocess
import sys
import time

from prepare import (KEY, OLD, RELEASE, REPO, SESSION, TARGET, accepted_report,
                     audit_render, frozen_baseline, read, render, sha, write)

TOOL = Path("/tmp/finite-causal-tex-wsl/tectonic")
TOOLCHAIN = REPO / "experiments/manuscript_pdf_wsl_20261012/toolchain.json"
EXPECTED_TOOL_SHA256 = "a98aa59ad5c1df39a6c9e56cbfc5088f2b11d6c179c0130b97998e4bd46a46da"


def latest_preparation():
    folders = sorted(SESSION.glob("prepare_attempt[0-9][0-9][0-9]"))
    assert folders, "Accepted G040 final preparation snapshot required"
    folder = folders[-1]
    info = read(folder / "preparation.json")
    assert info["status"] == "CERTIFICATE_SYNCHRONIZED"
    assert info["lean_validation_sha256"] == sha(REPO / info["lean_validation"])
    assert info["root_release_sha256"] == sha(RELEASE)
    assert info["source_sha256"] == sha(TARGET) == sha(folder / TARGET.name)
    assert info["new_identifiers_checked_against_accepted_G040_audit"] is True
    return folder


def main():
    assert sys.argv[1:] == [KEY], "Run only after accepted G040 and root signal"
    previous, _, _, _ = frozen_baseline()
    report = accepted_report(previous)
    source = TARGET.read_text()
    assert source == render(OLD.read_text(), report)
    audit_render(source, OLD.read_text(), report)
    latest_preparation()
    toolchain = read(TOOLCHAIN)
    assert toolchain["release"] == "tectonic@0.17.0"
    assert toolchain["executable_sha256"] == EXPECTED_TOOL_SHA256
    assert sha(TOOL) == EXPECTED_TOOL_SHA256
    assert "WSL2" in platform.release()
    assert not (SESSION / "verification.json").exists(), "Installed 0.17 certificate is immutable"
    ids = [int(path.name[7:]) for path in SESSION.glob("attempt[0-9][0-9][0-9]")]
    folder = SESSION / f"attempt{max(ids, default=0)+1:03d}"
    folder.mkdir()
    snapshot = folder / TARGET.name
    snapshot.write_bytes(TARGET.read_bytes())
    env = os.environ.copy()
    env.update(XDG_CACHE_HOME="/tmp/finite-causal-tex-cache",
               XDG_CONFIG_HOME="/tmp/finite-causal-tex-config",
               TECTONIC_CACHE_DIR="/tmp/finite-causal-tex-cache/tectonic")
    command = [str(TOOL), "--untrusted", "--only-cached", "--keep-logs",
               "--outdir", str(folder), str(snapshot)]
    console = folder / "console.log"
    start = time.monotonic()
    with console.open("w") as stream:
        proc = subprocess.Popen(command, cwd=REPO, env=env, stdout=stream,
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
    pdf = folder / TARGET.with_suffix(".pdf").name
    tex_log = folder / TARGET.with_suffix(".log").name
    result = {
        "command": command, "cwd": str(REPO), "returncode": code,
        "elapsed_seconds": time.monotonic()-start, "timeout_seconds": 540,
        "source_sha256": sha(snapshot), "source_snapshot": str(snapshot.relative_to(REPO)),
        "source_unchanged_during_compilation": sha(TARGET) == sha(snapshot),
        "root_release_sha256": sha(RELEASE),
        "console_sha256": sha(console), "tool_sha256": sha(TOOL),
        "toolchain": toolchain["release"], "os_release": platform.release(),
        "only_cached": True, "shell_escape_disabled": True,
        "document_uploaded": False, "external_publication": False,
        "cache_environment": toolchain["cache_environment"],
    }
    if pdf.exists():
        result.update(pdf_sha256=sha(pdf), pdf_bytes=pdf.stat().st_size)
    if tex_log.exists():
        result["tex_log_sha256"] = sha(tex_log)
    write(folder / "compilation.json", result)
    print(json.dumps({"folder": str(folder.relative_to(REPO)), **result}, ensure_ascii=False), flush=True)
    if code:
        print(console.read_text()[-12000:])
    assert result["source_unchanged_during_compilation"]
    frozen_baseline()
    sys.exit(code)


if __name__ == "__main__":
    main()

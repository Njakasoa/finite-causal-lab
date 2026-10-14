#!/usr/bin/env python3
"""Render a candidate 0.18 PDF only after accepted G041 and root release.

The pinned WSL Tectonic executable runs offline and untrusted. Every actual
attempt archives its source, release, command, logs, output and timeout state.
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
                     audit_render, frozen_baseline, next_folder, read,
                     relative, release_identity, render, sha, write)

TOOL = Path("/tmp/finite-causal-tex-wsl/tectonic")
TOOLCHAIN = REPO / "experiments/manuscript_pdf_wsl_20261012/toolchain.json"
EXPECTED_TOOL_SHA256 = "a98aa59ad5c1df39a6c9e56cbfc5088f2b11d6c179c0130b97998e4bd46a46da"
CACHE_ENVIRONMENT = {
    "XDG_CACHE_HOME": "/tmp/finite-causal-tex-cache",
    "XDG_CONFIG_HOME": "/tmp/finite-causal-tex-config",
    "TECTONIC_CACHE_DIR": "/tmp/finite-causal-tex-cache/tectonic",
}


def latest_preparation():
    folders = sorted(SESSION.glob("prepare_attempt[0-9][0-9][0-9]"))
    assert folders, "Accepted G041 final preparation snapshot required"
    folder = folders[-1]
    info = read(folder / "preparation.json")
    assert info["status"] == "CERTIFICATE_SYNCHRONIZED"
    assert info["lean_validation_sha256"] == sha(REPO / info["lean_validation"])
    assert info["root_release_identity"] == release_identity()
    assert sha(folder / RELEASE.name) == info["root_release_sha256"]
    assert release_identity(read(folder / RELEASE.name)) == release_identity()
    assert info["source_sha256"] == sha(TARGET) == sha(folder / TARGET.name)
    assert info["new_identifiers_checked_against_accepted_G041_audit"] is True
    return folder


def latest_attempt():
    folders = sorted(SESSION.glob("attempt[0-9][0-9][0-9]"))
    assert folders, "No candidate PDF compilation attempt"
    folder = folders[-1]
    assert (folder / "compilation.json").is_file(), "A render is still alive; do not relaunch it"
    return folder


def main():
    assert sys.argv[1:] == [KEY], "Accepted G041 and explicit candidate-render gate required"
    previous, _, _, _ = frozen_baseline()
    report = accepted_report(previous, "allow_candidate_render")
    source = TARGET.read_text()
    assert source == render(OLD.read_text(), report)
    audit_render(source, OLD.read_text(), report)
    latest_preparation()
    previous_attempts = sorted(SESSION.glob("attempt[0-9][0-9][0-9]"))
    assert not previous_attempts or (previous_attempts[-1] / "compilation.json").is_file(), "A render is still alive"
    toolchain = read(TOOLCHAIN)
    assert toolchain["release"] == "tectonic@0.17.0"
    assert toolchain["executable_sha256"] == sha(TOOL) == EXPECTED_TOOL_SHA256
    assert toolchain["cache_environment"] == CACHE_ENVIRONMENT
    assert "WSL2" in platform.release()
    assert not (SESSION / "verification.json").exists(), "An installed certificate is immutable"
    folder = next_folder("attempt")
    snapshot = folder / TARGET.name
    snapshot.write_bytes(TARGET.read_bytes())
    (folder / RELEASE.name).write_bytes(RELEASE.read_bytes())
    env = os.environ.copy()
    env.update(CACHE_ENVIRONMENT)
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
    result = {"command": command, "cwd": str(REPO), "returncode": code,
        "elapsed_seconds": time.monotonic()-start, "timeout_seconds": 540,
        "source_sha256": sha(snapshot), "source_snapshot": relative(snapshot),
        "source_unchanged_during_compilation": sha(TARGET) == sha(snapshot),
        "lean_validation_sha256": sha(REPO / read(RELEASE)["lean_validation"]),
        "root_release_sha256": sha(folder / RELEASE.name),
        "root_release_identity": release_identity(read(folder / RELEASE.name)),
        "console_sha256": sha(console), "tool_sha256": sha(TOOL),
        "toolchain": toolchain["release"], "os_release": platform.release(),
        "only_cached": True, "shell_escape_disabled": True,
        "document_uploaded": False, "external_publication": False,
        "cache_environment": CACHE_ENVIRONMENT}
    if pdf.exists():
        result.update(pdf_sha256=sha(pdf), pdf_bytes=pdf.stat().st_size)
    if tex_log.exists():
        result["tex_log_sha256"] = sha(tex_log)
    write(folder / "compilation.json", result)
    print(json.dumps({"folder": relative(folder), **result}, ensure_ascii=False), flush=True)
    if code:
        print(console.read_text()[-12000:])
    assert result["source_unchanged_during_compilation"]
    frozen_baseline()
    sys.exit(code)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Render one local 0.19 candidate with pinned offline WSL Tectonic.

The root release is an internal evidence gate, not a new user approval.
Every actual process attempt has an immutable source, command and result.
"""
from pathlib import Path
import argparse
import fcntl
import json
import os
import platform
import signal
import subprocess
import sys
import time
import traceback
from common import (CACHE_ENVIRONMENT, EXPECTED_TOOL_SHA256, KEY, LEAN_MAP, PDF,
                    RELEASE, REPORT_SHA256, REPO, SESSION, TARGET, TOOL,
                    check_release, check_toolchain, file, next_folder,
                    preservation, read, relative, release_identity, sha, write)

ACTIVE_PROCESS = None
DEADLINE = None
CURRENT_ATTEMPT = None
RENDER_LOCK = None


def deadline_expired(_signal, _frame):
    if ACTIVE_PROCESS is not None:
        try:
            os.killpg(ACTIVE_PROCESS.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    raise TimeoutError("The entire render reached its 590-second deadline")


def latest_attempt(name=None):
    if name is not None:
        assert name.startswith("attempt") and len(name) == 10 and name[7:].isdigit(), name
        folder = SESSION / name
        assert folder.is_dir(), folder
    else:
        folders = sorted(SESSION.glob("attempt[0-9][0-9][0-9]"))
        assert folders, "No candidate render attempt"
        folder = folders[-1]
    assert (folder / "compilation.json").is_file(), "An unfinished attempt must be investigated before relaunch"
    return folder


def main():
    global ACTIVE_PROCESS, DEADLINE, CURRENT_ATTEMPT, RENDER_LOCK
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("validation", choices=(KEY,))
    parser.parse_args()
    start = time.monotonic()
    DEADLINE = start + 585
    signal.signal(signal.SIGALRM, deadline_expired)
    signal.alarm(590)
    _, _, _, release, source = check_release("allow_candidate_render")
    toolchain = check_toolchain()
    assert "WSL2" in platform.release()
    assert not (SESSION / "verification.json").exists(), "The installed manuscript certificate is immutable"
    RENDER_LOCK = (SESSION / "render.lock").open("a")
    fcntl.flock(RENDER_LOCK, fcntl.LOCK_EX | fcntl.LOCK_NB)
    attempts = sorted(SESSION.glob("attempt[0-9][0-9][0-9]"))
    for previous in attempts:
        assert (previous / "compilation.json").is_file(), "Do not relaunch an unfinished or running render"
    folder = next_folder("attempt")
    CURRENT_ATTEMPT = folder
    snapshot = folder / TARGET.name
    snapshot.write_bytes(TARGET.read_bytes())
    for path in (RELEASE, LEAN_MAP, file(release["claude_editorial_manifest"])):
        target = folder / path.name
        assert not target.exists(), target
        target.write_bytes(path.read_bytes())
    limit = min(540, DEADLINE - time.monotonic() - 5)
    assert limit > 0
    command = [str(TOOL), "--untrusted", "--only-cached", "--keep-logs",
               "--outdir", str(folder), str(snapshot)]
    write(folder / "command.json", {"command": command, "cwd": str(REPO), "timeout_seconds": limit,
          "maximum_timeout_seconds": 540, "source_sha256": sha(snapshot),
          "root_release_sha256": sha(folder / RELEASE.name), "root_release_identity": release_identity(release),
          "tool_sha256": EXPECTED_TOOL_SHA256, "toolchain": toolchain["release"],
          "cache_environment": CACHE_ENVIRONMENT, "global_timeout_seconds": 590})
    env = os.environ.copy()
    env.update(CACHE_ENVIRONMENT)
    console = folder / "console.log"
    code, error = 127, None
    process_start = time.monotonic()
    try:
        with console.open("w") as output:
            proc = subprocess.Popen(command, cwd=REPO, env=env, stdout=output,
                                    stderr=subprocess.STDOUT, start_new_session=True)
            ACTIVE_PROCESS = proc
            try:
                code = proc.wait(timeout=limit)
            except (subprocess.TimeoutExpired, TimeoutError) as exc:
                error = repr(exc)
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                proc.wait(timeout=2)
                code = 124
            finally:
                ACTIVE_PROCESS = None
    except Exception as exc:
        error = repr(exc)
        (folder / "process_error.log").write_text(traceback.format_exc())
    output_pdf, tex_log = folder / PDF.name, folder / TARGET.with_suffix(".log").name
    result = {"command": command, "cwd": str(REPO), "returncode": code,
        "elapsed_seconds": time.monotonic() - process_start, "timeout_seconds": limit,
        "maximum_timeout_seconds": 540, "global_timeout_seconds": 590,
        "source_sha256": sha(snapshot), "source_snapshot": relative(snapshot),
        "source_unchanged_during_compilation": sha(TARGET) == sha(snapshot),
        "lean_validation_sha256": REPORT_SHA256,
        "root_release_sha256": sha(folder / RELEASE.name), "root_release_identity": release_identity(release),
        "lean_identifier_map_sha256": sha(LEAN_MAP), "tool_sha256": sha(TOOL),
        "claude_editorial_manifest_snapshot": relative(folder / file(release["claude_editorial_manifest"]).name),
        "claude_editorial_manifest_sha256": release["claude_editorial_manifest_sha256"],
        "toolchain": toolchain["release"], "os_release": platform.release(),
        "only_cached": True, "shell_escape_disabled": True,
        "document_uploaded": False, "external_publication": False,
        "cache_environment": CACHE_ENVIRONMENT, "error": error,
        "command_record_sha256": sha(folder / "command.json"), "console_sha256": sha(console)}
    if output_pdf.is_file():
        result.update(pdf_sha256=sha(output_pdf), pdf_bytes=output_pdf.stat().st_size)
    if tex_log.is_file():
        result["tex_log_sha256"] = sha(tex_log)
    if error is not None:
        write(folder / "error.json", {"error": error, "returncode": code, "source_sha256": sha(snapshot)})
    write(folder / "compilation.json", result)
    assert result["source_sha256"] == source["source_sha256"]
    assert result["source_unchanged_during_compilation"] is True
    preservation()
    signal.alarm(0)
    print(json.dumps({"attempt": relative(folder), **result}, ensure_ascii=False), flush=True)
    sys.exit(code)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        if CURRENT_ATTEMPT is not None and not (CURRENT_ATTEMPT / "workflow_failure.json").exists():
            write(CURRENT_ATTEMPT / "workflow_failure.json", {"error": repr(exc), "traceback": traceback.format_exc()})
        raise

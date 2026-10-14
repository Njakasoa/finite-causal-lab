#!/usr/bin/env python3
"""Render the two approved review sources, sequentially, with pinned offline Tectonic.

One run makes at most one process attempt per document. Failed attempts remain
on disk and are never silently retried. This program never installs a PDF.
"""

from __future__ import annotations

import argparse
import fcntl
import json
import os
import platform
import shutil
import signal
import subprocess
import sys
import time
import traceback
from pathlib import Path

from common import (CACHE_ENVIRONMENT, DOCUMENTS, RELEASE, REPO, SESSION, TOOL,
                    TOOL_SHA256, check_release, check_toolchain, relative, sha,
                    write_once)


ACTIVE_PROCESS = None
ATTEMPT = None


def _alarm(_signum, _frame):
    if ACTIVE_PROCESS is not None:
        try:
            os.killpg(ACTIVE_PROCESS.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    raise TimeoutError("590-second global rendering limit")


def _next_attempt() -> Path:
    prior = sorted(SESSION.glob("attempt[0-9][0-9][0-9]"))
    assert all((path / "attempt.json").is_file() or
               (path / "workflow_failure.json").is_file() for path in prior), \
        "Investigate an unfinished attempt before another render"
    number = max((int(path.name[-3:]) for path in prior), default=0) + 1
    folder = SESSION / f"attempt{number:03d}"
    folder.mkdir(exist_ok=False)
    return folder


def _run_document(kind: str, folder: Path, expected_sha: str, release_sha: str,
                  deadline: float) -> dict:
    global ACTIVE_PROCESS
    source = DOCUMENTS[kind]
    target = folder / kind
    snapshot = target / source.name
    assert snapshot.is_file() and sha(snapshot) == expected_sha
    assert sha(source) == expected_sha, (kind, "source changed after approval")
    remaining = deadline - time.monotonic() - 5
    limit = min(540.0, remaining)
    assert limit > 0, "No time remains inside the global deadline"
    command = [str(TOOL), "--untrusted", "--only-cached", "--keep-logs",
               "--outdir", str(target), str(snapshot)]
    command_record = {
        "kind": kind, "command": command, "cwd": str(REPO),
        "timeout_seconds": limit, "maximum_timeout_seconds": 540,
        "global_timeout_seconds": 590, "source_snapshot": relative(snapshot),
        "source_sha256": expected_sha, "root_release_sha256": release_sha,
        "tool_sha256": TOOL_SHA256, "toolchain": "tectonic@0.17.0",
        "cache_environment": CACHE_ENVIRONMENT, "only_cached": True,
        "shell_escape_disabled": True, "external_publication": False,
    }
    write_once(target / "command.json", command_record)
    env = os.environ.copy()
    env.update(CACHE_ENVIRONMENT)
    console = target / "console.log"
    start = time.monotonic()
    code, error = 127, None
    try:
        with console.open("x", encoding="utf-8") as output:
            process = subprocess.Popen(command, cwd=REPO, env=env, stdout=output,
                                       stderr=subprocess.STDOUT, start_new_session=True)
            ACTIVE_PROCESS = process
            try:
                code = process.wait(timeout=limit)
            except (subprocess.TimeoutExpired, TimeoutError) as exc:
                error = repr(exc)
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                process.wait(timeout=2)
                code = 124
            finally:
                ACTIVE_PROCESS = None
    except Exception as exc:
        error = repr(exc)
        (target / "process_error.log").write_text(traceback.format_exc(), encoding="utf-8")
    pdf = target / source.with_suffix(".pdf").name
    tex_log = target / source.with_suffix(".log").name
    ended = time.monotonic()
    result = {
        **command_record, "returncode": code, "error": error,
        "started_monotonic": start, "ended_monotonic": ended,
        "elapsed_seconds": ended - start,
        "source_unchanged_during_compilation": sha(source) == expected_sha,
        "command_record_sha256": sha(target / "command.json"),
        "console_sha256": sha(console), "os_release": platform.release(),
        "document_uploaded": False,
    }
    if pdf.is_file():
        result["pdf_sha256"] = sha(pdf)
        result["pdf_bytes"] = pdf.stat().st_size
    if tex_log.is_file():
        result["tex_log_sha256"] = sha(tex_log)
    write_once(target / "compilation.json", result)
    return result


def latest_attempt(name: str | None = None) -> Path:
    if name:
        assert re_full_attempt(name)
        folder = SESSION / name
    else:
        folders = sorted(SESSION.glob("attempt[0-9][0-9][0-9]"))
        assert folders, "No render attempt"
        folder = folders[-1]
    assert folder.is_dir() and (folder / "attempt.json").is_file()
    return folder


def re_full_attempt(value: str) -> bool:
    return len(value) == 10 and value.startswith("attempt") and value[7:].isdigit()


def main() -> None:
    global ATTEMPT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("validation", choices=("validation_044",))
    parser.parse_args()
    started = time.monotonic()
    deadline = started + 590
    signal.signal(signal.SIGALRM, _alarm)
    signal.alarm(590)
    _, release, checked = check_release("allow_candidate_render")
    check_toolchain()
    assert "WSL2" in platform.release(), "WSL2 Tectonic runtime required"
    assert not (SESSION / "verification.json").exists(), "Installed certificate is immutable"
    with (SESSION / "render.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        folder = _next_attempt()
        ATTEMPT = folder
        shutil.copyfile(RELEASE, folder / "root_release.json")
        release_sha = sha(folder / "root_release.json")
        assert release_sha == sha(RELEASE)
        for kind, source in DOCUMENTS.items():
            target = folder / kind
            target.mkdir()
            shutil.copyfile(source, target / source.name)
            assert sha(target / source.name) == checked[kind]["sha256"]
        completed = {}
        for kind in ("main", "supplement"):
            item = _run_document(kind, folder, checked[kind]["sha256"], release_sha, deadline)
            completed[kind] = {"compilation": relative(folder / kind / "compilation.json"),
                               "compilation_sha256": sha(folder / kind / "compilation.json"),
                               "returncode": item["returncode"]}
            if item["returncode"] != 0 or item["error"] or \
               not item["source_unchanged_during_compilation"]:
                break
        status = "RENDERED_BOTH_CANDIDATES" if len(completed) == 2 and all(
            item["returncode"] == 0 for item in completed.values()) else "RENDER_ATTEMPT_FAILED"
        result = {"status": status, "documents": completed,
                  "root_release_sha256": release_sha,
                  "source_sha256": {kind: checked[kind]["sha256"] for kind in DOCUMENTS},
                  "elapsed_seconds": time.monotonic() - started,
                  "maximum_global_seconds": 590, "attempt": relative(folder),
                  "external_publication": False}
        write_once(folder / "attempt.json", result)
        signal.alarm(0)
        print(json.dumps(result, ensure_ascii=False), flush=True)
        if status != "RENDERED_BOTH_CANDIDATES":
            sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        if ATTEMPT is not None and not (ATTEMPT / "workflow_failure.json").exists():
            write_once(ATTEMPT / "workflow_failure.json",
                       {"error": repr(exc), "traceback": traceback.format_exc()})
        raise

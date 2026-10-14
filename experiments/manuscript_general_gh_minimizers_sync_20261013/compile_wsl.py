#!/usr/bin/env python3
"""Compile only main_v0_7.tex with the pinned, offline WSL Tectonic binary.

Run only after ``prepare.py validation_031``. Every call
keeps a source snapshot, console log and machine-readable compilation record.
"""
from pathlib import Path
import hashlib
import json
import os
import platform
import signal
import subprocess
import sys
import time

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
SOURCE = REPO / 'manuscripts/degree_six/main_v0_7.tex'
TOOL = Path('/tmp/finite-causal-tex-wsl/tectonic')
TOOLCHAIN = REPO / 'experiments/manuscript_pdf_wsl_20261012/toolchain.json'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    assert sys.argv[1:] in ([], ['--only-cached'])
    assert SOURCE.exists()
    from prepare import KEY, OLD, accepted_report, frozen_baseline, render
    baseline = frozen_baseline()
    accepted = accepted_report(KEY, baseline)
    assert SOURCE.read_text() == render(OLD.read_text(), accepted, KEY, baseline)
    old = json.loads(TOOLCHAIN.read_text())
    assert sha(TOOL) == old['executable_sha256']
    assert 'WSL2' in platform.release()
    ids = [int(p.name[7:]) for p in SESSION.glob('attempt[0-9][0-9][0-9]')]
    folder = SESSION / f'attempt{max(ids, default=0) + 1:03d}'
    folder.mkdir()
    snapshot = folder / SOURCE.name
    snapshot.write_bytes(SOURCE.read_bytes())
    env = os.environ.copy()
    env.update(XDG_CACHE_HOME='/tmp/finite-causal-tex-cache',
               XDG_CONFIG_HOME='/tmp/finite-causal-tex-config',
               TECTONIC_CACHE_DIR='/tmp/finite-causal-tex-cache/tectonic')
    command = [str(TOOL), '--untrusted', '--only-cached', '--keep-logs',
               '--outdir', str(folder), str(SOURCE)]
    log = folder / 'console.log'
    start = time.monotonic()
    with log.open('w') as stream:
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
    pdf = folder / 'main_v0_7.pdf'
    report = {
        'command': command, 'cwd': str(REPO), 'returncode': code,
        'elapsed_seconds': time.monotonic() - start, 'timeout_seconds': 540,
        'source_sha256': sha(snapshot),
        'source_snapshot': str(snapshot.relative_to(REPO)),
        'console_sha256': sha(log), 'tool_sha256': sha(TOOL),
        'toolchain': old['release'], 'os_release': platform.release(),
        'only_cached': True, 'shell_escape_disabled': True,
        'document_uploaded': False, 'external_publication': False,
        'cache_environment': old['cache_environment'],
    }
    if pdf.exists():
        report.update(pdf_sha256=sha(pdf), pdf_bytes=pdf.stat().st_size)
    (folder / 'compilation.json').write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    assert sha(SOURCE) == sha(snapshot)
    print(json.dumps({'folder': str(folder.relative_to(REPO)), **report}), flush=True)
    if code:
        print(log.read_text()[-12000:])
    sys.exit(code)


if __name__ == '__main__':
    main()

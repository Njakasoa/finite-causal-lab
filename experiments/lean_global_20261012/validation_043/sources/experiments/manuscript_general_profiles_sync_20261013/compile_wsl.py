#!/usr/bin/env python3
"""Compile only accepted manuscript 0.10 with the pinned offline WSL Tectonic.

Do not run before G034 is accepted and ``prepare.py validation_034`` has
created the final source. Every attempt archives source, console and JSON.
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
SOURCE = REPO / 'manuscripts/degree_six/main_v0_10.tex'
TOOL = Path('/tmp/finite-causal-tex-wsl/tectonic')
TOOLCHAIN = REPO / 'experiments/manuscript_pdf_wsl_20261012/toolchain.json'
sha = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    assert sys.argv[1:] in ([], ['--only-cached'])
    from prepare import OLD, accepted_report, frozen_baseline, render
    g033 = frozen_baseline()
    report = accepted_report(g033)
    assert SOURCE.read_text() == render(OLD.read_text(), report, g033)
    toolchain = json.loads(TOOLCHAIN.read_text())
    assert toolchain['executable_sha256'] == 'a98aa59ad5c1df39a6c9e56cbfc5088f2b11d6c179c0130b97998e4bd46a46da'
    assert sha(TOOL) == toolchain['executable_sha256']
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
    pdf = folder / 'main_v0_10.pdf'
    result = {
        'command': command, 'cwd': str(REPO), 'returncode': code,
        'elapsed_seconds': time.monotonic() - start, 'timeout_seconds': 540,
        'source_sha256': sha(snapshot),
        'source_snapshot': str(snapshot.relative_to(REPO)),
        'console_sha256': sha(log), 'tool_sha256': sha(TOOL),
        'toolchain': toolchain['release'], 'os_release': platform.release(),
        'only_cached': True, 'shell_escape_disabled': True,
        'document_uploaded': False, 'external_publication': False,
        'cache_environment': toolchain['cache_environment'],
    }
    if pdf.exists():
        result.update(pdf_sha256=sha(pdf), pdf_bytes=pdf.stat().st_size)
    tex_log = folder / 'main_v0_10.log'
    if tex_log.exists():
        result['tex_log_sha256'] = sha(tex_log)
    (folder / 'compilation.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    assert sha(SOURCE) == sha(snapshot)
    print(json.dumps({'folder': str(folder.relative_to(REPO)), **result}), flush=True)
    if code:
        print(log.read_text()[-12000:])
    sys.exit(code)


if __name__ == '__main__':
    main()

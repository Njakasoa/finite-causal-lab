#!/usr/bin/env python3
"""Compile only the accepted 0.12 source with pinned offline WSL Tectonic.

Run only after root accepts G036. Every attempt retains source, logs, PDF and
command metadata. No download, installation or external publication occurs.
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

from prepare import (OLD, REPO, SESSION, TARGET, KEY, accepted_report,
                     audit_render, frozen_baseline, render)

TOOL = Path('/tmp/finite-causal-tex-wsl/tectonic')
TOOLCHAIN = REPO / 'experiments/manuscript_pdf_wsl_20261012/toolchain.json'
EXPECTED_TOOL_SHA256 = 'a98aa59ad5c1df39a6c9e56cbfc5088f2b11d6c179c0130b97998e4bd46a46da'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def latest_preparation():
    folders = sorted(SESSION.glob('prepare_attempt[0-9][0-9][0-9]'))
    assert folders, 'Accepted G036 preparation snapshot required'
    folder = folders[-1]
    info = json.loads((folder / 'preparation.json').read_text())
    assert info['status'] == 'CERTIFICATE_SYNCHRONIZED'
    assert info['lean_validation_sha256'] == sha(REPO / info['lean_validation'])
    assert info['source_sha256'] == sha(TARGET) == sha(folder / TARGET.name)
    return folder


def main():
    assert sys.argv[1:] == [KEY], 'Run only after accepted G036 and root signal'
    g035, _, _ = frozen_baseline()
    report = accepted_report(g035)
    source = TARGET.read_text()
    assert source == render(OLD.read_text(), report)
    audit_render(source, OLD.read_text(), report)
    latest_preparation()
    toolchain = json.loads(TOOLCHAIN.read_text())
    assert toolchain['release'] == 'tectonic@0.17.0'
    assert toolchain['executable_sha256'] == EXPECTED_TOOL_SHA256
    assert sha(TOOL) == EXPECTED_TOOL_SHA256
    assert 'WSL2' in platform.release()
    ids = [int(p.name[7:]) for p in SESSION.glob('attempt[0-9][0-9][0-9]')]
    folder = SESSION / f'attempt{max(ids, default=0) + 1:03d}'
    folder.mkdir()
    snapshot = folder / TARGET.name
    snapshot.write_bytes(TARGET.read_bytes())
    env = os.environ.copy()
    env.update(XDG_CACHE_HOME='/tmp/finite-causal-tex-cache',
               XDG_CONFIG_HOME='/tmp/finite-causal-tex-config',
               TECTONIC_CACHE_DIR='/tmp/finite-causal-tex-cache/tectonic')
    command = [str(TOOL), '--untrusted', '--only-cached', '--keep-logs',
               '--outdir', str(folder), str(TARGET)]
    console = folder / 'console.log'
    start = time.monotonic()
    with console.open('w') as stream:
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
    pdf = folder / TARGET.with_suffix('.pdf').name
    tex_log = folder / TARGET.with_suffix('.log').name
    result = {
        'command': command, 'cwd': str(REPO), 'returncode': code,
        'elapsed_seconds': time.monotonic() - start, 'timeout_seconds': 540,
        'source_sha256': sha(snapshot),
        'source_snapshot': str(snapshot.relative_to(REPO)),
        'source_unchanged_during_compilation': sha(TARGET) == sha(snapshot),
        'console_sha256': sha(console), 'tool_sha256': sha(TOOL),
        'toolchain': toolchain['release'], 'os_release': platform.release(),
        'only_cached': True, 'shell_escape_disabled': True,
        'document_uploaded': False, 'external_publication': False,
        'cache_environment': toolchain['cache_environment'],
    }
    if pdf.exists():
        result.update(pdf_sha256=sha(pdf), pdf_bytes=pdf.stat().st_size)
    if tex_log.exists():
        result['tex_log_sha256'] = sha(tex_log)
    (folder / 'compilation.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'folder': str(folder.relative_to(REPO)), **result},
                     ensure_ascii=False), flush=True)
    if code:
        print(console.read_text()[-12000:])
    assert result['source_unchanged_during_compilation']
    sys.exit(code)


if __name__ == '__main__':
    main()

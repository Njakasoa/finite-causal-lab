"""One-hour public mathematical consultations; no repository tools or attachments."""
from hashlib import sha256
from pathlib import Path
import argparse
import json
import os
import signal
import subprocess
import time

ROOT = Path(__file__).resolve().parents[2]


def write(folder, name, document):
    (folder / name).write_text(json.dumps(document, indent=2) + '\n')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--task', choices=('geometry', 'arithmetic'), required=True)
    args = parser.parse_args()
    folder = ROOT / ('experiments/round78_claude_' + args.task)
    assert not (folder / 'run.json').exists(), 'Never relaunch on an observation timeout.'
    prompt = (folder / 'prompt_prepared.md').read_bytes()
    digest = sha256(prompt).hexdigest()
    argv = ['/home/njakasoa/.local/bin/claude', '-p', '--model', 'claude-opus-5-5',
            '--effort', 'high', '--safe-mode', '--tools', '', '--strict-mcp-config',
            '--no-session-persistence', '--permission-mode', 'dontAsk',
            '--output-format', 'json']
    env = dict(os.environ)
    env['CLAUDE_CODE_MAX_OUTPUT_TOKENS'] = '128000'
    write(folder, 'command.json', {
        'argv': argv, 'timeout_seconds': 3600, 'max_output_tokens': 128000,
        'prompt_sha256': digest,
        'transmitted_documents': [str((folder / 'prompt_prepared.md').relative_to(ROOT))],
        'cwd': '/tmp', 'tools_enabled': False,
        'authorization_requirement': 'The user explicitly requested Claude Opus 5.5 High '
        'for deep mathematics, with a one-hour timeout. This sole standalone public '
        'prompt contains only generic classical weighted low-rank approximation or parametric algebraic '
        'certificates, no application-specific lab equations, documents or data. '
        'Repository access and tools are disabled. The blocked private prompt74 '
        'is not read or transmitted.'})
    started = time.monotonic()
    timed_out = False
    with (folder / 'result.json').open('wb') as out, (folder / 'stderr.log').open('wb') as err:
        process = subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=out, stderr=err,
                                   cwd='/tmp', env=env, start_new_session=True)
        write(folder, 'run.json', {'status': 'RUNNING', 'pid': process.pid,
                                  'timeout_seconds': 3600, 'prompt_sha256': digest})
        print(json.dumps({'status': 'RUNNING', 'task': args.task, 'pid': process.pid}), flush=True)
        try:
            process.communicate(input=prompt, timeout=3600)
        except subprocess.TimeoutExpired:
            timed_out = True
            os.killpg(process.pid, signal.SIGTERM)
            try:
                process.communicate(timeout=15)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGKILL)
                process.communicate()
    result = {'status': 'TERMINAL_TIMEOUT' if timed_out else 'TERMINAL',
              'returncode': process.returncode, 'timed_out': timed_out,
              'elapsed_seconds': time.monotonic() - started, 'timeout_seconds': 3600,
              'launched_once': True,
              'result_sha256': sha256((folder / 'result.json').read_bytes()).hexdigest()}
    write(folder, 'run.json', result)
    print(json.dumps(result), flush=True)


if __name__ == '__main__':
    main()

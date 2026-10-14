"""One explicitly requested Opus5.5High WSL consultation, 45-minute bounded, increased token budget, and archived."""
from pathlib import Path
from hashlib import sha256
import json
import os
import signal
import subprocess
import time

HERE = Path(__file__).resolve().parent
write = lambda name, d: (HERE / name).write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
assert not (HERE / 'run.json').exists(), 'Never relaunch an existing consultation.'
prompt = (HERE / 'prompt.txt').read_bytes()
argv = ['/home/njakasoa/.local/bin/claude', '-p', '--model', 'claude-opus-5-5',
        '--effort', 'high', '--safe-mode', '--tools', '', '--strict-mcp-config',
        '--no-session-persistence', '--permission-mode', 'dontAsk', '--output-format', 'json']
timeout = 2700
env = dict(os.environ)
env['CLAUDE_CODE_MAX_OUTPUT_TOKENS'] = '128000'
write('command.json', {'argv': argv, 'timeout_seconds': timeout, 'max_output_tokens': 128000,
    'prompt_sha256': sha256(prompt).hexdigest(), 'transmitted_documents': ['prompt.txt'],
    'tools_enabled': False, 'cwd': '/tmp', 'network_service': 'explicitly requested Claude inference',
    'authorization': 'Human authorizes the active FCL-073 then FCL-075 goal and explicitly requires Claude/Sol/Luna orchestration by complexity; persistent requested Claude limits are 45 minutes and 128000 output tokens.'})
start = time.monotonic()
timed_out = False
with (HERE / 'result.json').open('wb') as out, (HERE / 'stderr.log').open('wb') as err:
    process = subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=out, stderr=err,
                               cwd='/tmp', env=env, start_new_session=True)
    write('run.json', {'status': 'RUNNING', 'pid': process.pid, 'timeout_seconds': timeout,
                       'prompt_sha256': sha256(prompt).hexdigest()})
    print(json.dumps({'status': 'RUNNING', 'pid': process.pid, 'timeout_seconds': timeout}), flush=True)
    try:
        process.communicate(input=prompt, timeout=timeout)
    except subprocess.TimeoutExpired:
        timed_out = True
        os.killpg(process.pid, signal.SIGTERM)
        try:
            process.communicate(timeout=10)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            process.communicate()
write('run.json', {'status': 'TERMINAL_TIMEOUT' if timed_out else 'TERMINAL',
    'returncode': process.returncode, 'timed_out': timed_out,
    'elapsed_seconds': time.monotonic() - start, 'timeout_seconds': timeout,
    'launched_once': True, 'prompt_sha256': sha256(prompt).hexdigest(),
    'result_sha256': sha256((HERE / 'result.json').read_bytes()).hexdigest(),
    'stderr_sha256': sha256((HERE / 'stderr.log').read_bytes()).hexdigest()})
print((HERE / 'run.json').read_text(), flush=True)

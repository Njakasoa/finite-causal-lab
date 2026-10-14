#!/usr/bin/env python3
"""Archive one focused Opus High consultation, one agentic turn, <=45 min."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import signal
import subprocess
import time

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
POLICY = json.loads((HERE / 'policy.json').read_text())
CLEANUP_SECONDS = 2
CLEANUP_RESERVE_SECONDS = 2 * CLEANUP_SECONDS


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write_json(folder, name, data):
    (folder / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def command():
    return ['/usr/bin/env',
        f"CLAUDE_CODE_MAX_OUTPUT_TOKENS={POLICY['max_output_tokens_per_turn']}",
        '/home/njakasoa/.local/bin/claude', '-p', '--model', POLICY['model'],
        '--effort', POLICY['effort'], '--max-turns', str(POLICY['max_agentic_turns']),
        '--safe-mode', '--tools', '', '--strict-mcp-config',
        '--no-session-persistence', '--permission-mode', 'dontAsk', '--output-format', 'json']


def stop_process_group(proc):
    """Kill the isolated CLI group and bound cleanup; never wait indefinitely."""
    try:
        os.killpg(proc.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass  # It exited between the timeout and the kill.
    except OSError:
        try:
            proc.kill()
        except OSError:
            pass
    try:
        proc.communicate(timeout=CLEANUP_SECONDS)
        return False
    except subprocess.TimeoutExpired:
        try:
            proc.kill()
        except OSError:
            pass
        try:
            proc.wait(timeout=CLEANUP_SECONDS)
            return False
        except subprocess.TimeoutExpired:
            return True


def parse_result(folder, report):
    path = folder / 'result.json'
    try:
        raw = path.read_bytes()
        result = json.loads(raw)
    except (OSError, json.JSONDecodeError, UnicodeError):
        report['complete_json_response'] = False
        report['status'] = 'TERMINAL_INVALID_OR_INCOMPLETE_JSON'
        return
    if not isinstance(result, dict):
        report['complete_json_response'] = False
        report['status'] = 'TERMINAL_INVALID_JSON_SHAPE'
        return

    report['complete_json_response'] = True
    report['num_turns'] = result.get('num_turns')
    report['usage'] = result.get('usage')
    report['subtype'] = result.get('subtype')
    report['is_error'] = result.get('is_error')
    response = result.get('result')
    if isinstance(response, str):
        (folder / 'response.md').write_text(response + '\n')
    if result.get('is_error') is True:
        report['status'] = 'TERMINAL_CLI_REPORTED_ERROR'
    elif result.get('is_error') is not False:
        report['status'] = 'TERMINAL_ERROR_FLAG_UNVERIFIED'
    elif not isinstance(result.get('num_turns'), int) or isinstance(result.get('num_turns'), bool):
        report['status'] = 'TERMINAL_TURN_COUNT_UNVERIFIED'
    elif result['num_turns'] > POLICY['max_agentic_turns']:
        report['status'] = 'TERMINAL_TURN_LIMIT_VIOLATION'
    elif result['num_turns'] != 1 or not isinstance(response, str):
        report['status'] = 'TERMINAL_INCOMPLETE_SUCCESS_RECORD'
    else:
        report['status'] = 'TERMINAL_OK'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('directory', type=Path,
        help='New local consultation directory containing prompt.txt')
    parser.add_argument('--execute', action='store_true',
        help='Launch once; without this flag only prepare the command metadata')
    args = parser.parse_args()
    folder = args.directory.resolve()
    assert folder.is_relative_to(REPO), 'Keep consultation artifacts inside this repository.'
    run_path = folder / 'run.json'
    assert not run_path.exists(), 'Never relaunch an existing consultation.'
    assert not any((folder / name).exists() for name in
                   ('result.json', 'stderr.log', 'response.md')), 'Refusing to overwrite prior artifacts.'
    prompt = (folder / 'prompt.txt').read_bytes()
    metadata = {'argv': command(), 'cwd': '/tmp', 'tools_enabled': False,
        'timeout_seconds': POLICY['timeout_seconds'],
        'cleanup_reserve_seconds': CLEANUP_RESERVE_SECONDS,
        'max_output_tokens_per_turn': POLICY['max_output_tokens_per_turn'],
        'max_agentic_turns': POLICY['max_agentic_turns'],
        'policy_sha256': digest((HERE / 'policy.json').read_bytes()),
        'runner_sha256': digest(Path(__file__).read_bytes()),
        'prompt_sha256': digest(prompt),
        'authorization': POLICY['user_choice'], 'automatic_relaunch': False}
    write_json(folder, 'prepared_command.json', metadata)
    if not args.execute:
        print(json.dumps({'status': 'PREPARED_NOT_LAUNCHED',
            'max_output_tokens_per_turn': POLICY['max_output_tokens_per_turn'],
            'max_agentic_turns': POLICY['max_agentic_turns'],
            'timeout_seconds': POLICY['timeout_seconds']}))
        return

    started = time.monotonic()
    timeout = POLICY['timeout_seconds']
    with run_path.open('x') as f:
        json.dump({'status': 'STARTING', **metadata}, f, ensure_ascii=False, indent=2)

    proc = None
    timed_out = False
    interrupted = False
    cleanup_reap_pending = False
    launch_error = None
    runner_error = None
    try:
        with (folder / 'result.json').open('xb') as out, (folder / 'stderr.log').open('xb') as err:
            try:
                proc = subprocess.Popen(command(), stdin=subprocess.PIPE, stdout=out, stderr=err,
                    cwd='/tmp', start_new_session=True)
            except OSError as exc:
                launch_error = type(exc).__name__
            if proc is not None:
                write_json(folder, 'run.json', {'status': 'RUNNING', 'pid': proc.pid, **metadata})
                print(json.dumps({'status': 'RUNNING', 'pid': proc.pid,
                    'max_agentic_turns': POLICY['max_agentic_turns'],
                    'timeout_seconds': timeout}), flush=True)
                remaining = timeout - CLEANUP_RESERVE_SECONDS - (time.monotonic() - started)
                try:
                    if remaining <= 0:
                        timed_out = True
                        cleanup_reap_pending = stop_process_group(proc)
                    else:
                        proc.communicate(input=prompt, timeout=remaining)
                except subprocess.TimeoutExpired:
                    timed_out = True
                    cleanup_reap_pending = stop_process_group(proc)
                except KeyboardInterrupt:
                    interrupted = True
                    cleanup_reap_pending = stop_process_group(proc)
                except Exception as exc:
                    runner_error = type(exc).__name__
                    cleanup_reap_pending = stop_process_group(proc)
    except KeyboardInterrupt:
        interrupted = True
        if proc is not None:
            cleanup_reap_pending = stop_process_group(proc)
    except Exception as exc:
        runner_error = type(exc).__name__
        if proc is not None:
            cleanup_reap_pending = stop_process_group(proc)

    report = {'status': 'TERMINAL', 'returncode': proc.returncode if proc else None,
        'timed_out': timed_out, 'interrupted': interrupted,
        'cleanup_reap_pending': cleanup_reap_pending,
        'elapsed_seconds': time.monotonic() - started, **metadata,
        'result_sha256': digest((folder / 'result.json').read_bytes())
            if (folder / 'result.json').exists() else None,
        'stderr_sha256': digest((folder / 'stderr.log').read_bytes())
            if (folder / 'stderr.log').exists() else None}
    if launch_error:
        report.update(status='TERMINAL_LAUNCH_ERROR', error_type=launch_error)
    elif runner_error:
        report.update(status='TERMINAL_RUNNER_ERROR', error_type=runner_error)
    elif interrupted:
        report['status'] = 'TERMINAL_INTERRUPTED'
    elif timed_out:
        report['status'] = 'TERMINAL_TIMEOUT_REAP_PENDING' if cleanup_reap_pending else 'TERMINAL_TIMEOUT'
    elif proc is None:
        report['status'] = 'TERMINAL_LAUNCH_ERROR'
    elif proc.returncode != 0:
        report['status'] = 'TERMINAL_CLI_ERROR'
    else:
        try:
            parse_result(folder, report)
        except Exception as exc:
            report.update(status='TERMINAL_ARCHIVE_ERROR', error_type=type(exc).__name__)

    write_json(folder, 'run.json', report)
    print(json.dumps({k: report.get(k) for k in
        ['status', 'returncode', 'timed_out', 'interrupted', 'elapsed_seconds', 'num_turns']}), flush=True)


if __name__ == '__main__':
    main()

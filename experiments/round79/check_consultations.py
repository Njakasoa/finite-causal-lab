"""Offline integrity audit; never launch Claude or transmit any content."""
from hashlib import sha256
from pathlib import Path
import argparse
import json
import time

ROOT = Path(__file__).resolve().parents[2]
SPECS = (
    (68, '6b07cd10d892ca2ef4d34b25fdf1ae5396d2e4ab7c3eef726451172d2004b5ed',
     'call_a5da81bd79ab47ccb2b33350bd5ede91'),
    (74, '31b1c1676e33cb13e0f6b5141ab3cf8edcfb45baaf1d6db6cb2bff82d034dbab',
     'call_3a91ee2d68214c10bddfe106bc98baa2'),
)


def check():
    started = time.monotonic()
    records = []
    for number, expected, question in SPECS:
        original = ROOT / f'experiments/round{number}_claude/prompt_prepared.md'
        folder = ROOT / f'experiments/round79_claude_private{number}'
        command = json.loads((folder / 'command.json').read_text())
        run = json.loads((folder / 'run.json').read_text())
        result_path = folder / 'result.json'
        result = json.loads(result_path.read_text())
        assert sha256(original.read_bytes()).hexdigest() == expected
        assert command['prompt_sha256'] == run['prompt_sha256'] == expected
        assert command['transmitted_documents'] == [str(original.relative_to(ROOT))]
        assert command['timeout_seconds'] == run['timeout_seconds'] == 3600
        assert command['max_output_tokens'] == 128000
        assert not command['tools_enabled'] and command['cwd'] == '/tmp'
        assert question in command['authorization'] and 'Oui, autoriser cet envoi' in command['authorization']
        argv = command['argv']
        assert argv[argv.index('--model') + 1] == 'claude-opus-5-5'
        assert argv[argv.index('--effort') + 1] == 'high'
        assert argv[argv.index('--tools') + 1] == ''
        assert '--strict-mcp-config' in argv and '--no-session-persistence' in argv
        assert argv[argv.index('--permission-mode') + 1] == 'dontAsk'
        assert run['status'].startswith('TERMINAL') and run['launched_once']
        assert run['result_sha256'] == sha256(result_path.read_bytes()).hexdigest()
        models = sorted(result.get('modelUsage', {}))
        assert models == ['claude-opus-5-5'], models
        assert result.get('subagent_stats', {}).get('spawned', 0) == 0
        successful = run['returncode'] == 0 and not run['timed_out'] and not result.get('is_error', False)
        if successful:
            assert result['terminal_reason'] == 'completed' and result['stop_reason'] == 'end_turn'
            assert isinstance(result.get('result'), str) and result['result']
        records.append(dict(prompt_number=number, historical_prompt_sha256=expected,
                            result_sha256=run['result_sha256'], model=models[0], effort='high',
                            elapsed_seconds=run['elapsed_seconds'], timeout_seconds=3600,
                            successful_process=successful, run_status=run['status'],
                            sole_original_prompt_transmitted=True, tools_disabled=True))
    return dict(status='PASS_OFFLINE_CONSULTATION_INTEGRITY', consultations=records,
                controls=2, network_calls=False, claude_relaunched=False,
                mathematical_validity_not_inferred=True,
                elapsed_seconds=time.monotonic() - started)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = check()
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()

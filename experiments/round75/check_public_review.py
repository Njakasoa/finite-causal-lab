"""Offline provenance check; never invokes Claude or transmits data."""
from hashlib import sha256
from pathlib import Path
import argparse
import json

ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / 'experiments/round75_claude'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    read = lambda name: json.loads((HERE / name).read_text())
    command, provenance, run, result, assessment = map(
        read, ('command.json', 'provenance.json', 'run.json', 'result.json', 'assessment.json'))
    prompt_hash = sha256((HERE / 'prompt_prepared.md').read_bytes()).hexdigest()
    assert command['prompt_sha256'] == provenance['prompt_sha256'] == prompt_hash
    assert run['result_sha256'] == sha256((HERE / 'result.json').read_bytes()).hexdigest()
    assert command['timeout_seconds'] == provenance['requested_timeout_seconds'] == run['timeout_seconds'] == 3600
    assert command['transmitted_documents'] == ['experiments/round75_claude/prompt_prepared.md']
    assert command['cwd'] == '/tmp' and command['tools_enabled'] is False
    assert provenance['repository_access'] is False and provenance['private_prompt74_included'] is False
    argv = command['argv']
    assert argv[argv.index('--model') + 1] == 'claude-opus-5-5'
    assert argv[argv.index('--effort') + 1] == 'high'
    assert argv[argv.index('--tools') + 1] == ''
    assert run['status'] == 'TERMINAL' and run['returncode'] == 0
    assert run['timed_out'] is False and run['launched_once'] is True
    assert result['subtype'] == 'success' and result['is_error'] is False
    assert result['terminal_reason'] == 'completed' and result['stop_reason'] == 'end_turn'
    assert list(result['modelUsage']) == ['claude-opus-5-5']
    assert result['subagent_stats']['spawned'] == 0
    assert (HERE / 'response.md').read_text().strip() == result['result'].strip()
    assert assessment['status'] == 'SUCCESS_SCOPED_PUBLIC_REVIEW_AUDITED'
    assert assessment['private_content_transmitted'] is False
    assert assessment['new_lab_card_exclusion'] is False and assessment['novelty_established'] is False
    out = {'status': 'PASS_OFFLINE_SCOPED_PUBLIC_CLAUDE_REVIEW',
           'model': 'claude-opus-5-5', 'effort': 'high', 'timeout_seconds': 3600,
           'launches': 1, 'private_content_transmitted': False,
           'new_lab_card_exclusions': [], 'primary_source_read_by_root': True,
           'claude_did_not_read_source': True, 'api_called_by_this_check': False,
           'prompt_sha256': prompt_hash, 'result_sha256': run['result_sha256']}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(out, indent=2, sort_keys=True) + '\n')
    print(json.dumps(out, sort_keys=True))


if __name__ == '__main__':
    main()

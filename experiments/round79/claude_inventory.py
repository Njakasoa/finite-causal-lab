"""Read-only inventory of prepared Claude consultations and recorded outcomes."""
from pathlib import Path
from hashlib import sha256
import argparse
import collections
import json

ROOT = Path(__file__).resolve().parents[2]


def read_json(path):
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text())
    except (ValueError, UnicodeError):
        return None


def inventory():
    records = []
    run_paths = sorted(p for p in (ROOT / 'experiments').rglob('run.*')
                       if p.name in ('run.json', 'run.txt') and 'claude' in str(p.relative_to(ROOT)).lower())
    for path in run_paths:
        folder = path.parent
        run = read_json(path)
        if path.name == 'run.txt':
            raw = dict(line.split('=', 1) for line in path.read_text().splitlines() if '=' in line)
            run = dict(returncode=int(raw['exit_code']), elapsed_seconds=float(raw['elapsed_seconds']), timed_out=False)
        if not isinstance(run, dict):
            continue
        result_path = folder / 'result.json'
        result = read_json(result_path)
        status = run.get('status', 'TERMINAL_RECORDED')
        if run.get('timed_out'):
            status = 'TIMEOUT'
        elif isinstance(result, dict) and (result.get('is_error') or result.get('terminal_reason') == 'api_error'):
            status = 'API_ERROR'
        elif run.get('returncode') not in (None, 0):
            status = 'PROCESS_ERROR'
        relative = str(folder.relative_to(ROOT))
        if relative == 'experiments/round67_claude':
            status = 'TERMINAL_SCIENTIFICALLY_UNUSABLE_SIMULATED_TOOLS'
        record = dict(directory=relative, status=status,
                      returncode=run.get('returncode'), timed_out=run.get('timed_out'),
                      elapsed_seconds=run.get('elapsed_seconds'),
                      timeout_seconds=run.get('timeout_seconds'),
                      result_is_error=result.get('is_error') if isinstance(result, dict) else None,
                      terminal_reason=result.get('terminal_reason') if isinstance(result, dict) else None,
                      served_models=sorted(result.get('modelUsage', {})) if isinstance(result, dict) else [],
                      hashes={})
        if isinstance(result, dict):
            record['stop_reason'] = result.get('stop_reason')
            record['api_error'] = result.get('api_error')
        for name in ('run.json', 'run.txt', 'command.txt', 'command.json', 'provenance.json', 'metadata.json', 'prompt.txt',
                     'prompt_prepared.md', 'result.json', 'stderr.log'):
            item = folder / name
            if item.exists():
                record['hashes'][str(item.relative_to(ROOT))] = sha256(item.read_bytes()).hexdigest()
        records.append(record)
    prompts = []
    for path in sorted((ROOT / 'experiments').rglob('*prepared.md')):
        if 'claude' not in str(path.relative_to(ROOT)).lower():
            continue
        rel = str(path.relative_to(ROOT))
        entry = dict(path=rel, sha256=sha256(path.read_bytes()).hexdigest(), bytes=path.stat().st_size)
        if rel == 'experiments/round68_claude/prompt_prepared.md':
            entry['followup_directory'] = 'experiments/round79_claude_private68'
        elif rel == 'experiments/round74_claude/prompt_prepared.md':
            entry['followup_directory'] = 'experiments/round79_claude_private74'
        elif rel == 'experiments/round56/claude_prompt_prepared.md':
            entry['original_directory'] = 'experiments/round56_claude'
        prompts.append(entry)
    known = {r['directory']: r for r in records}
    assert known['experiments/round79_claude_private74']['status'] == 'TERMINAL'
    assert known['experiments/round79_claude_private74']['terminal_reason'] == 'completed'
    assert known['experiments/round56_claude']['api_error'] == 'max_output_tokens'
    assert known['experiments/round73_claude/retry_128k']['terminal_reason'] == 'completed'
    assert all(known[d]['terminal_reason'] == 'completed' for d in (
        'experiments/round75_claude', 'experiments/round76_claude',
        'experiments/round77_claude_pencil', 'experiments/round77_claude_quadric',
        'experiments/round78_claude_geometry', 'experiments/round78_claude_arithmetic'))
    return dict(status='PASS_RECORDED_CONSULTATION_INVENTORY', records=records,
                record_count=len(records), status_counts=dict(collections.Counter(r['status'] for r in records)),
                prepared_prompts=prompts,
                missed_authorizations_identified=[68, 74],
                historical_pending_markers_are_immutable_snapshots=True,
                explicit_answer74='call_3a91ee2d68214c10bddfe106bc98baa2: Oui, autoriser cet envoi',
                explicit_answer68='call_a5da81bd79ab47ccb2b33350bd5ede91: Oui, autoriser cet envoi',
                additional_unanswered_specific_authorizations_identified=[],
                old_technical_failures_separate_from_missed_authorizations=[21, 23, 56, 67, 73],
                superseding_consultations={'21': 22, '23': '23_extended', '67': 'prepared68', '73': '73/retry_128k'},
                old56_not_relaunched_by_this_inventory=True, network_calls_by_this_script=False,
                scientific_validity_not_implied_by_process_success=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = inventory()
    rendered = json.dumps(result, indent=2, ensure_ascii=False) + '\n'
    if args.output:
        args.output.write_text(rendered)
    print(json.dumps({k:v for k,v in result.items() if k not in ('records', 'prepared_prompts')}, ensure_ascii=False))


if __name__ == '__main__':
    main()

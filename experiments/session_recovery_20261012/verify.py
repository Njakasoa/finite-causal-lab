"""Recover round79 by replaying its real launcher assignment offline.

Preserves all preexisting files, including reports of the interrupted session.
Standard library only; at most three Python processes, 540-second total limit.
"""
from pathlib import Path
from hashlib import sha256
import ast
import contextlib
import io
import json
import signal
import subprocess
import time
import reproduce as global_launcher

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
ALLOWED = {'README.md', 'STATE.md', 'RESEARCH_QUESTION.md', 'reports/claims.json',
           'reproduce.py', 'experiments/round4/entropy_provenance.json'}


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def main():
    signal.alarm(540)
    started = time.monotonic()
    baseline = json.loads((ROOT / 'experiments/round79/baseline.json').read_text())
    manifest_path = ROOT / 'experiments/round79/manifest.json'
    manifest = json.loads(manifest_path.read_text())
    old_report = ROOT / 'reports/round79_validation.json'
    assert json.loads(old_report.read_text())['status'] == 'PASS'
    old_claim_text = subprocess.check_output(
        ['git', 'show', baseline['base_commit'] + ':reports/claims.json'], cwd=ROOT, text=True)
    current_claim_text = (ROOT / 'reports/claims.json').read_text()
    old_claims, current_claims = json.loads(old_claim_text), json.loads(current_claim_text)
    marker = '\n  ],\n  "external_source_audits"'
    assert current_claim_text.startswith(old_claim_text[:old_claim_text.index(marker)] + ',')
    assert current_claims['claims'][:261] == old_claims['claims']
    assert len(current_claims['claims']) == 262
    assert current_claims['external_source_audits'] == old_claims['external_source_audits']
    assert len(current_claims['external_source_audits']) == 8
    for name, expected in baseline['historical_sha256'].items():
        if name not in ALLOWED:
            assert digest(ROOT / name) == expected, name
    names = subprocess.check_output(
        ['git', 'ls-files', '--cached', '--others', '--exclude-standard', '-z'], cwd=ROOT).decode().split('\0')
    before = {name: digest(ROOT / name) for name in names if name and not name.startswith(
        'experiments/session_recovery_20261012/') and (ROOT / name).is_file()}
    tree = ast.parse((ROOT / 'reproduce.py').read_text())
    assignments = [node for node in ast.walk(tree) if isinstance(node, ast.Assign)
                   and any(isinstance(t, ast.Name) and t.id == 'round_seventy_nine' for t in node.targets)]
    assert len(assignments) == 1
    namespace = dict(json=json, command=global_launcher.command)
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        exec(compile(ast.Module(body=assignments, type_ignores=[]), str(ROOT / 'reproduce.py'), 'exec'), namespace)
    result = namespace['round_seventy_nine']
    assert result['status'] == 'PASS' and result['actual_checks_replayed'] == 3
    assert result['sha256'] == manifest['sha256']
    assert result['scientific_summary'] == json.loads(old_report.read_text())['scientific_summary']
    for name, expected in before.items():
        assert digest(ROOT / name) == expected, ('replay mutation', name)
    (HERE / 'replay.log').write_text(output.getvalue())
    (HERE / 'input_sha256.json').write_text(json.dumps(before, indent=2, sort_keys=True) + '\n')
    summary = dict(status='PASS_RECOVERED_ROUND79', date='2026-10-12',
        prior_chat='01a1250a-0503-7780-b30a-a3483c6d7dae',
        base_commit=baseline['base_commit'], actual_global_launcher_assignment='round_seventy_nine',
        checks=result['checks'], actual_checks_replayed=3,
        frozen_inventory_entries=len(result['sha256']),
        all_preexisting_files_preserved_during_replay=len(before),
        historical_files_preserved_outside_six=len(baseline['historical_sha256']) - len(ALLOWED),
        historical_claims_preserved=261, claims=262, external_source_audits_preserved=8,
        original_validation_sha256=digest(old_report), root_manifest_sha256=digest(manifest_path),
        draft80_sha256=digest(ROOT / 'experiments/round80_independent_degree/draft_corollary.md'),
        scientific_summary=result['scientific_summary'],
        new_scientific_claim=False, claude_relaunched=False, historical_tests_relaunched=False,
        global_replay_seconds=result['elapsed_seconds'], elapsed_seconds=time.monotonic()-started,
        command='python3 -B -m experiments.session_recovery_20261012.verify')
    (HERE / 'verification.json').write_text(json.dumps(summary, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()

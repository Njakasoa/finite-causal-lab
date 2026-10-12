"""Validate the actual global round79 assignment and frozen historical bytes."""
from pathlib import Path
from hashlib import sha256
import ast
import json
import subprocess
import time
import reproduce as global_launcher

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
ALLOWED = {'README.md', 'STATE.md', 'RESEARCH_QUESTION.md', 'reports/claims.json',
           'reproduce.py', 'experiments/round4/entropy_provenance.json'}


def git(*arguments):
    return subprocess.check_output(['git', *arguments], cwd=ROOT, text=True)


def main():
    started = time.monotonic()
    baseline = json.loads((HERE / 'baseline.json').read_text())
    base = baseline['base_commit']
    historical = set(git('ls-tree', '-r', '--name-only', base).splitlines())
    assert historical == set(baseline['historical_sha256']) and len(historical) == 4337
    changed = set(git('diff', '--name-only', base).splitlines())
    assert changed & historical <= ALLOWED
    for path in historical - ALLOWED:
        assert sha256((ROOT / path).read_bytes()).hexdigest() == baseline['historical_sha256'][path], path
    previous_text = git('show', base + ':reports/claims.json')
    current_text = (ROOT / 'reports/claims.json').read_text()
    previous, current = json.loads(previous_text), json.loads(current_text)
    assert baseline['historical_claims'] == 261 and len(current['claims']) == 262
    assert current['claims'][:261] == previous['claims']
    marker = '\n  ],\n  "external_source_audits"'
    assert current_text.startswith(previous_text[:previous_text.index(marker)] + ',')
    assert current['external_source_audits'] == previous['external_source_audits']
    assert len(current['external_source_audits']) == baseline['prior_external_source_audits'] == 8
    old_provenance = json.loads(git('show', base + ':experiments/round4/entropy_provenance.json'))
    new_provenance = json.loads((ROOT / 'experiments/round4/entropy_provenance.json').read_text())
    old_provenance['sha256']['reproduce.py'] = sha256((ROOT / 'reproduce.py').read_bytes()).hexdigest()
    assert old_provenance == new_provenance
    before = {p: sha256((ROOT / p).read_bytes()).hexdigest() for p in historical}
    tree = ast.parse((ROOT / 'reproduce.py').read_text())
    assignments = [node for node in ast.walk(tree) if isinstance(node, ast.Assign)
                   and any(isinstance(target, ast.Name) and target.id == 'round_seventy_nine' for target in node.targets)]
    assert len(assignments) == 1
    namespace = dict(json=json, command=global_launcher.command)
    exec(compile(ast.Module(body=assignments, type_ignores=[]), str(ROOT / 'reproduce.py'), 'exec'), namespace)
    result = namespace['round_seventy_nine']
    assert result['status'] == 'PASS' and result['actual_checks_replayed'] == 3
    for path, digest in before.items():
        assert sha256((ROOT / path).read_bytes()).hexdigest() == digest, ('historical replay mutation', path)
    (HERE / 'reproduction_global.json').write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    output = dict(status='PASS', base_commit=base, historical_files=4337,
                  historical_files_preserved_outside_six=len(historical - ALLOWED),
                  historical_claims_preserved=261, historical_claim_bytes_preserved=True, claims=262,
                  previous_external_audits_preserved=8, external_source_audits=8,
                  frozen_files_checked_before_and_after_replay=True,
                  all_historical_files_checked_after_replay=True,
                  changed_historical_files=sorted(changed & historical),
                  actual_global_launcher_assignments=['round_seventy_nine'],
                  actual_new_checks_replayed=3, checks=result['checks'],
                  scientific_summary=result['scientific_summary'],
                  inventory_entries=len(result['sha256']), global_replay_seconds=result['elapsed_seconds'],
                  claude_relaunched=False, historical_tests_relaunched=False,
                  major_breakthrough_established=False, elapsed_seconds=time.monotonic() - started)
    (ROOT / 'reports/round79_validation.json').write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps(output, indent=2), flush=True)


if __name__ == '__main__':
    main()

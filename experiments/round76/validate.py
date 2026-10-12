"""Replay actual new global assignments and preserve the entire historical base.

This supervises four separately bounded experiments, sequentially. It does
not relaunch any historical test suite or external Claude consultation.
"""
from hashlib import sha256
from pathlib import Path
import ast
import json
import subprocess
import time
import reproduce as global_launcher

ROOT = Path(__file__).resolve().parents[2]
BASE = '72bed7d5beaabcfae5b375fb989515d2f3c3d9b6'
ALLOWED = {'README.md', 'STATE.md', 'RESEARCH_QUESTION.md', 'reports/claims.json',
           'reproduce.py', 'experiments/round4/entropy_provenance.json'}
NAMES = tuple('round_seventy_six_' + part for part in ('g188', 'g190', 'g206', 'auxiliary'))


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True)


def main():
    started = time.monotonic()
    baseline = json.loads((ROOT / 'experiments/round76/baseline.json').read_text())
    assert baseline['base_commit'] == BASE
    historical = set(git('ls-tree', '-r', '--name-only', BASE).splitlines())
    assert historical == set(baseline['historical_sha256'])
    changed = set(git('diff', '--name-only', BASE).splitlines())
    assert changed & historical <= ALLOWED
    for name in historical - ALLOWED:
        assert sha256((ROOT / name).read_bytes()).hexdigest() == baseline['historical_sha256'][name], name
    old_text = git('show', BASE + ':reports/claims.json')
    new_text = (ROOT / 'reports/claims.json').read_text()
    old, new = json.loads(old_text), json.loads(new_text)
    assert len(old['claims']) == 252 and len(new['claims']) == 255
    assert new['claims'][:252] == old['claims']
    marker = '\n  ],\n  "external_source_audits"'
    assert new_text.startswith(old_text[:old_text.index(marker)] + ',')
    assert new['external_source_audits'][:3] == old['external_source_audits']
    assert len(new['external_source_audits']) == 4
    prior = json.loads(git('show', BASE + ':experiments/round4/entropy_provenance.json'))
    current = json.loads((ROOT / 'experiments/round4/entropy_provenance.json').read_text())
    prior['sha256']['reproduce.py'] = sha256((ROOT / 'reproduce.py').read_bytes()).hexdigest()
    assert current == prior
    tree = ast.parse((ROOT / 'reproduce.py').read_text())
    namespace = {'json': json, 'command': global_launcher.command}
    results = []
    for name in NAMES:
        nodes = [node for node in ast.walk(tree) if isinstance(node, ast.Assign)
                 and any(isinstance(t, ast.Name) and t.id == name for t in node.targets)]
        assert len(nodes) == 1, name
        exec(compile(ast.Module(body=nodes, type_ignores=[]), str(ROOT / 'reproduce.py'), 'exec'), namespace)
        result = namespace[name]
        assert result['status'] == 'PASS'
        results.append(result)
        (ROOT / f'experiments/round76/reproduction_{result["part"]}.json').write_text(
            json.dumps(result, indent=2, sort_keys=True) + '\n')
        print(json.dumps({'assignment': name, 'status': 'PASS',
                          'elapsed_seconds': result['elapsed_seconds']}), flush=True)
    groups, auxiliary = results[:3], results[3]
    assert all(r['sha256'] == results[0]['sha256'] for r in results)
    obligations = [tuple(pair) for r in groups for pair in r['new_signed_obligations']]
    remaining = json.loads((ROOT / 'experiments/round76/remaining_after.json').read_text())
    assert len(obligations) == len(set(obligations)) == 15
    assert sorted(obligations) == sorted(map(tuple, remaining['newly_excluded_signed_obligations']))
    assert sum(r['actual_checks_replayed'] for r in results) == 15
    out = {'status': 'PASS', 'base_commit': BASE,
           'historical_files_preserved_outside_six': len(historical - ALLOWED),
           'historical_claims_preserved': 252, 'historical_claim_bytes_preserved': True,
           'claims': 255, 'previous_external_audits_preserved': 3,
           'changed_historical_files': sorted(changed & historical),
           'actual_global_launcher_assignments': list(NAMES),
           'actual_new_checks_replayed': sum(r['actual_checks_replayed'] for r in results),
           'fully_excluded_labels': remaining['newly_excluded_labels'],
           'newly_excluded_signed_obligations': len(obligations),
           **{key: sum(r[key] for r in groups) for key in
              ('cells', 'coefficient_slots', 'positive_coefficients', 'excluded_zero_faces')},
           'target_dual_domains': auxiliary['target_dual_domains'],
           'target_missing_columns': auxiliary['target_missing_columns'],
           'target_diagonal_columns': auxiliary['target_diagonal_columns'],
           'rejected_certificate_mutations': auxiliary['rejected_certificate_mutations'],
           'independent_support_inventory': auxiliary['independent_support_inventory'],
           'threshold_equivalence_diagnostics': auxiliary['threshold_equivalence_diagnostics'],
           'primary_projection_checks': auxiliary['primary_projection_checks'],
           'local_obstruction_status': auxiliary['local_obstruction_status'],
           **{key: remaining[key] for key in
              ('remaining_mixed_labels', 'remaining_outside_alignment_labels',
               'remaining_signed_obligations', 'remaining_outside_alignment_signed_obligations')},
           'claude76_status': auxiliary['claude76_status'],
           'claude76_timeout_seconds': 3600, 'private_claude74_transmitted': False,
           'inventory_entries': len(results[0]['sha256']),
           'per_part_global_replay_seconds': [r['elapsed_seconds'] for r in results],
           'global_replay_seconds': sum(r['elapsed_seconds'] for r in results),
           'major_breakthrough_established': False, 'elapsed_seconds': time.monotonic() - started}
    (ROOT / 'reports/round76_validation.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2), flush=True)


if __name__ == '__main__':
    main()

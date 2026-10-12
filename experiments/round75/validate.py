"""Run the three actual new global assignments and check preservation.

This is sequential supervision, not a single numerical experiment. Each
assignment and every computing child is separately bounded below 600s.
"""
from hashlib import sha256
from pathlib import Path
import ast
import json
import subprocess
import time
import reproduce as global_launcher

ROOT = Path(__file__).resolve().parents[2]
BASE = '64ac3fb61677f8ecc870c81c497df5d0e4be48e1'
ALLOWED = {'README.md', 'STATE.md', 'RESEARCH_QUESTION.md', 'reports/claims.json',
           'reproduce.py', 'experiments/round4/entropy_provenance.json'}
NAMES = ('round_seventy_five_mass', 'round_seventy_five_pb_first', 'round_seventy_five_pb_second')


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True)


def main():
    started = time.monotonic()
    baseline = json.loads((ROOT / 'experiments/round75/baseline.json').read_text())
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
    assert len(old['claims']) == 249 and len(new['claims']) == 252
    assert new['claims'][:249] == old['claims']
    marker = '\n  ],\n  "external_source_audits"'
    assert new_text.startswith(old_text[:old_text.index(marker)] + ',')
    assert new['external_source_audits'][:2] == old['external_source_audits']
    assert len(new['external_source_audits']) == 3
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
        (ROOT / f'experiments/round75/reproduction_{result["part"]}.json').write_text(
            json.dumps(result, indent=2, sort_keys=True) + '\n')
        print(json.dumps({'assignment': name, 'status': 'PASS',
                          'elapsed_seconds': result['elapsed_seconds']}), flush=True)
    mass, first, second = results
    canonical = json.loads((ROOT / 'experiments/round75_pb/pb_swap_verification.json').read_text())
    keys = first['selected_context_keys'] + second['selected_context_keys']
    records = first['records'] + second['records']
    assert first['signed_contexts'] == 24 and second['signed_contexts'] == 23
    assert keys == first['full_catalogue_context_keys'] == second['full_catalogue_context_keys']
    assert len(keys) == len({tuple(k) for k in keys}) == 47
    assert records == canonical['records']
    assert all(r['sha256'] == mass['sha256'] for r in results)
    remaining = json.loads((ROOT / 'experiments/round75/remaining_after.json').read_text())
    out = {'status': 'PASS', 'base_commit': BASE,
           'historical_files_preserved_outside_six': len(historical-ALLOWED),
           'historical_claims_preserved': 249, 'historical_claim_bytes_preserved': True,
           'claims': 252, 'previous_external_audits_preserved': 2,
           'changed_historical_files': sorted(changed & historical),
           'actual_global_launcher_assignments': list(NAMES),
           'actual_new_checks_replayed': sum(r['actual_checks_replayed'] for r in results),
           'fully_excluded_labels': mass['fully_excluded_labels'],
           'profile_simplices': mass['cells'], 'bernstein_coefficient_slots': mass['coefficient_slots'],
           'positive_coefficients': mass['positive_coefficients'],
           'excluded_nonphysical_zero_faces': mass['excluded_zero_faces'],
           'rejected_certificate_mutations': mass['rejected_certificate_mutations'],
           'remaining_mixed_labels': remaining['remaining_mixed_labels'],
           'remaining_outside_alignment_labels': remaining['remaining_outside_alignment_labels'],
           'remaining_signed_obligations': remaining['remaining_signed_obligations'],
           'remaining_outside_alignment_signed_obligations': remaining['remaining_outside_alignment_signed_obligations'],
           'pb_contexts_exactly_replayed': 47, 'pb_partition_sizes': [24, 23],
           'pb_partition_disjoint_and_equal_to_full_check': True, 'pb_supplies_new_exclusion': False,
           'claude75_status': second['claude75_status'], 'claude75_timeout_seconds': 3600,
           'private_claude74_transmitted': False, 'inventory_entries': len(mass['sha256']),
           'per_part_global_replay_seconds': [r['elapsed_seconds'] for r in results],
           'global_replay_seconds': sum(r['elapsed_seconds'] for r in results),
           'major_breakthrough_established': False, 'elapsed_seconds': time.monotonic()-started}
    (ROOT / 'reports/round75_validation.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2), flush=True)


if __name__ == '__main__':
    main()

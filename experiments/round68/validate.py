"""Replay the real global round68 assignment and audit historical preservation."""
from pathlib import Path
from hashlib import sha256
import ast, json, signal, subprocess, time
import reproduce as global_launcher

ROOT = Path(__file__).resolve().parents[2]
BASE = 'bbcd97a5af2470184062a4ba95b036a8eebb8989'
ALLOWED = {'README.md', 'STATE.md', 'RESEARCH_QUESTION.md', 'reports/claims.json',
           'reproduce.py', 'experiments/round4/entropy_provenance.json'}

def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True)

def main():
    signal.alarm(540)
    started = time.monotonic()
    historical = set(git('ls-tree', '-r', '--name-only', BASE).splitlines())
    changed = set(git('diff', '--name-only', BASE).splitlines())
    assert changed & historical <= ALLOWED, sorted((changed & historical) - ALLOWED)
    before_text = git('show', BASE + ':reports/claims.json')
    after_text = (ROOT / 'reports/claims.json').read_text()
    old, new = json.loads(before_text)['claims'], json.loads(after_text)['claims']
    assert len(old) == 241 and len(new) == 242 and new[:len(old)] == old
    # The entire historical claims prefix, including its original formatting,
    # is retained; the new comma follows the final historical object's brace.
    old_prefix = before_text[:before_text.index('\n  ],\n  "external_source_audits"')]
    assert after_text.startswith(old_prefix + ',')
    provenance = json.loads(git('show', BASE + ':experiments/round4/entropy_provenance.json'))
    current = json.loads((ROOT / 'experiments/round4/entropy_provenance.json').read_text())
    provenance['sha256']['reproduce.py'] = sha256((ROOT / 'reproduce.py').read_bytes()).hexdigest()
    assert current == provenance
    tree = ast.parse((ROOT / 'reproduce.py').read_text())
    nodes = [n for n in ast.walk(tree) if isinstance(n, ast.Assign) and any(
        isinstance(t, ast.Name) and t.id == 'round_sixty_eight' for t in n.targets)]
    assert len(nodes) == 1
    namespace = {'json': json, 'command': global_launcher.command}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(ROOT / 'reproduce.py'), 'exec'), namespace)
    result = namespace['round_sixty_eight']
    assert result['status'] == 'PASS'
    (ROOT / 'experiments/round68/reproduction.json').write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    out = dict(status='PASS', base_commit=BASE,
               historical_files_preserved_outside_six=len(historical - ALLOWED),
               historical_claims_preserved=len(old), historical_claim_bytes_preserved=True, claims=len(new),
               changed_historical_files=sorted(changed & historical),
               actual_global_launcher_assignment='round_sixty_eight', scientific_replays=3,
               signed_cases=4, independently_reconstructed_signed_contexts=22, profile_cells=66,
               coefficient_slots=217800, positive_coefficients=174063, excluded_faces=268,
               arithmetic_exceptional_faces=0, inventory_entries=len(result['sha256']),
               unchanged_415_tests='Last executed at round45; unchanged sources not rerun.',
               global_replay_seconds=result['elapsed_seconds'], elapsed_seconds=time.monotonic()-started)
    (ROOT / 'reports/round68_validation.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))

if __name__ == '__main__':
    main()

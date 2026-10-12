"""Freeze reviewed round79 inputs only after both Claude calls are terminal."""
from pathlib import Path
from hashlib import sha256
import json
from .validate import ALLOWED, ROOT, HERE


def main():
    target = HERE / 'manifest.json'
    assert not target.exists(), 'Preserve any prior freeze instead of overwriting it'
    leaves = [ROOT / 'experiments/round79_reduction/manifest.json',
              ROOT / 'experiments/round79_degree_review/manifest.json',
              ROOT / 'experiments/round79_review/manifest.json']
    leaf_hashes = {}
    for path in leaves:
        data = json.loads(path.read_text())
        assert data['status'].startswith('FROZEN'), (str(path), data['status'])
        leaf_hashes[str(path.relative_to(ROOT))] = sha256(path.read_bytes()).hexdigest()
    for number in (68, 74):
        run = json.loads((ROOT / f'experiments/round79_claude_private{number}/run.json').read_text())
        assert run['status'].startswith('TERMINAL')
    assert (ROOT / 'proofs/four_soft_circuit_degree_bound.md').read_bytes() == (ROOT / 'experiments/round79_reduction/proof.md').read_bytes()
    baseline = json.loads((HERE / 'baseline.json').read_text())
    paths = {ROOT / p for p in baseline['historical_sha256'] if p not in ALLOWED}
    excluded = {'manifest.json', 'reproduction_global.json', 'session_terminal.md', 'goal_turn.json'}
    for folder in ROOT.joinpath('experiments').glob('round79*'):
        if folder.is_dir():
            for path in folder.rglob('*'):
                if path.is_file() and '__pycache__' not in path.parts:
                    if path.parent == HERE and path.name in excluded:
                        continue
                    paths.add(path)
    paths.update(ROOT / p for p in ('proofs/four_soft_circuit_degree_bound.md',
                                   'reports/round79_review.md', 'reports/round79_claude_recovery.md'))
    hashes = {str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest() for path in sorted(paths)}
    summary = json.loads((ROOT / 'experiments/round79_reduction/verification.json').read_text())['summary']
    result = dict(status='FROZEN_REVIEWED_ROUND79', sha256=hashes,
                  leaf_manifest_sha256=leaf_hashes, scientific_summary=summary,
                  historical_baseline_files=4337, scientific_claim='FCL-262',
                  major_breakthrough_established=False,
                  checks=[dict(module='experiments.round79_reduction.verify', expected='experiments/round79_reduction/verification.json'),
                          dict(module='experiments.round79.check_consultations', expected='experiments/round79/consultations_verification.json'),
                          dict(module='experiments.round79.claude_inventory', expected='experiments/round79/claude_inventory_final.json')])
    target.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps(dict(status=result['status'], entries=len(hashes), leaf_manifest_sha256=leaf_hashes)))


if __name__ == '__main__':
    main()

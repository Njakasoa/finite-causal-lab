"""Freeze reviewed round76 artifacts after all leaf work is terminal."""
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
ALLOWED = {'README.md', 'STATE.md', 'RESEARCH_QUESTION.md', 'reports/claims.json',
           'reproduce.py', 'experiments/round4/entropy_provenance.json'}


def main():
    baseline = json.loads((HERE / 'baseline.json').read_text())
    config = json.loads((HERE / 'freeze_config.json').read_text())
    hashes = {name: digest for name, digest in baseline['historical_sha256'].items()
              if name not in ALLOWED}
    for name, digest in hashes.items():
        assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    for name, digest in config['leaf_manifest_sha256'].items():
        assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    run = json.loads((ROOT / 'experiments/round76_claude/run.json').read_text())
    assert run['status'] == 'TERMINAL' and not run['timed_out']
    files = set()
    for directory in ('round76', 'round76_construct', 'round76_review',
                      'round76_independent', 'round76_classical', 'round76_claude'):
        for path in (ROOT / 'experiments' / directory).rglob('*'):
            if not path.is_file() or '__pycache__' in path.parts:
                continue
            if path.parent == HERE and (path.name in ('manifest.json', 'session_terminal.md')
                                        or path.name.startswith('reproduction_')):
                continue
            files.add(path)
    files.update(ROOT / name for name in ('proofs/mixed_mass_obstructions_76.md',
                                          'proofs/sdp_genericity_guards.md',
                                          'reports/round76_review.md'))
    hashes.update({str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest() for path in files})
    result = {'status': 'FROZEN_REVIEWED_ROUND76',
              'base_commit': baseline['base_commit'], **config,
              'sha256': dict(sorted(hashes.items())),
              'major_breakthrough_established': False,
              'private_claude74_transmitted': False}
    (HERE / 'manifest.json').write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps({'status': result['status'], 'inventory_entries': len(hashes),
                      'new_files': len(files)}))


if __name__ == '__main__':
    main()

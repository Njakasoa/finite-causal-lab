"""Freeze reviewed local75 artifacts and all unchanged historical dependencies."""
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
ALLOWED = {'README.md', 'STATE.md', 'RESEARCH_QUESTION.md', 'reports/claims.json',
           'reproduce.py', 'experiments/round4/entropy_provenance.json'}


def main():
    baseline = json.loads((HERE / 'baseline.json').read_text())
    hashes = {n: h for n, h in baseline['historical_sha256'].items() if n not in ALLOWED}
    for name, digest in hashes.items():
        assert sha256((ROOT/name).read_bytes()).hexdigest() == digest, name
    expected = {
        'experiments/round75_construct/provenance.json':'04c20f407568cfb20239b5b2c18306b6defd67295bfeaa0b08199cc016f1392d',
        'experiments/round75_pb/manifest.json':'66124f9edf9274e283024a4e57ce1b35d1c5252697a4a710cd167cc7008401c0',
        'experiments/round75_review/manifest.json':'0c182d19f8a0d5cdf796adca2d810884179fe3b56cc0442495a0d04b28e561ef'}
    for name, digest in expected.items():
        assert sha256((ROOT/name).read_bytes()).hexdigest() == digest, name
    files = set()
    for directory in ('round75', 'round75_construct', 'round75_review', 'round75_pb', 'round75_claude'):
        for path in (ROOT/'experiments'/directory).rglob('*'):
            if not path.is_file() or '__pycache__' in path.parts:
                continue
            if path.parent == HERE and (path.name == 'manifest.json' or
                path.name == 'session_terminal.md' or path.name.startswith('reproduction_')):
                continue
            files.add(path)
    files.update(ROOT/name for name in ('proofs/mixed_mass_obstructions_75.md',
        'proofs/bernstein_boundary_limits.md', 'reports/round75_review.md'))
    hashes.update({str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest() for path in files})
    result = {'status':'FROZEN_REVIEWED_MM75_PB_AND_PUBLIC_METHOD_AUDIT',
              'base_commit':baseline['base_commit'], 'fully_excluded_labels':[126,127,128,129,216,217],
              'profile_simplices':228, 'bernstein_coefficient_slots':1059960,
              'leaf_manifest_sha256':expected, 'sha256':dict(sorted(hashes.items())),
              'major_breakthrough_established':False, 'private_claude74_transmitted':False}
    (HERE/'manifest.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':result['status'], 'inventory_entries':len(hashes), 'new_files':len(files)}))


if __name__ == '__main__':
    main()

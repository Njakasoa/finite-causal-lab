"""Hash owned artifacts and the fixed mathematical dependencies of ML47."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
DEPENDENCIES = [
    'experiments/round39/line_domains.json',
    'experiments/round39_central/polynomial_exact.py',
    'experiments/round39_central/phase_tables.py',
    'experiments/round39_central/bernstein_exact.py',
    'experiments/round40_central/line_symbolic.py',
    'experiments/round40_central/certificate_tools.py',
    'experiments/round44/check_domains.py',
    'experiments/round44/domain_verification.json',
    'experiments/round45_planar/planar_model.py',
    'experiments/round46/reverse_projection.py',
    'experiments/round46/reverse_low_plus.py',
    'experiments/round46/reverse_certificate.json',
    'experiments/round46/reverse_verification.json',
    'proofs/central_two_pair_general.md',
    'proofs/singleton_stationarity_bounds.md',
    'proofs/middle_stationarity_region.md',
    'proofs/middle_reverse_region.md',
    'experiments/round47/audit_critical_identity.py',
    'experiments/round47/critical_identity_verification.json',
    'experiments/round47/check_contract.py',
    'experiments/round47/contract_verification.json',
    'experiments/round47/coverage_after.json',
]


def main():
    owned = sorted(path.relative_to(ROOT).as_posix() for path in HERE.rglob('*')
                   if path.is_file() and '__pycache__' not in path.parts and path.name != 'manifest.json')
    owned.append('proofs/middle_low_plus_obstruction.md')
    files = []
    for role, paths in [('owned', sorted(owned)), ('dependency', sorted(DEPENDENCIES))]:
        for relative in paths:
            files.append({'path': relative, 'role': role,
                          'sha256': hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()})
    result = {'version': 1, 'theorem': 'ML47', 'base': '1b70e67', 'files': files,
              'scope': 'Owned scientific artifacts, preserved failures, proof and fixed mathematical dependencies. Runtime reproductions write outside this inventory.'}
    target = HERE / 'manifest.json'
    target.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps({'status': 'FROZEN', 'owned_files': len(owned), 'dependencies': len(DEPENDENCIES),
                      'files': len(files), 'manifest_sha256': hashlib.sha256(target.read_bytes()).hexdigest()}, sort_keys=True))


if __name__ == '__main__':
    main()

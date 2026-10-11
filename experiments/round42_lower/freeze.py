"""Owned inventory and exact mathematical dependencies of LP42."""
from pathlib import Path
import hashlib, json

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
DEPENDENCIES = [
    'experiments/round41/lower_domains.json',
    'experiments/round39_central/phase_tables.py',
    'experiments/round39_central/stationarity.py',
    'experiments/round39_central/polynomial_roots.py',
    'experiments/round39_central/polynomial_exact.py',
    'experiments/round39_central/bernstein_exact.py',
    'experiments/round39_central/symbolic_reduction.py',
    'experiments/round40_central/line_symbolic.py',
    'experiments/round40_central/certificate_tools.py',
    'experiments/round42/check_contract.py',
    'experiments/round42/contract_verification.json',
    'experiments/round42/domain_verification.json',
    'experiments/round42/determinant_verification.json',
    'experiments/round42/sign_counterexample_verification.json',
    'proofs/lower_support_determinant.md',
    'proofs/central_two_pair_general.md',
    'proofs/singleton_stationarity_bounds.md',
    'proofs/global_contrast_order.md',
]


def owned():
    paths = [p for p in HERE.rglob('*') if p.is_file() and '__pycache__' not in p.parts
             and p.name != 'manifest.json']
    paths.append(ROOT/'proofs/lower_support_obstruction.md')
    return sorted(str(p.relative_to(ROOT)) for p in paths)


def sha(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()


def verify(doc):
    if doc.get('version') != 1:
        raise ValueError('manifest version')
    if doc.get('owned_files') != owned():
        raise ValueError('complete owned inventory')
    if doc.get('frozen_dependencies') != DEPENDENCIES:
        raise ValueError('complete dependency inventory')
    if set(doc.get('sha256',{})) != set(doc['owned_files']) | set(DEPENDENCIES):
        raise ValueError('complete hash inventory')
    for path,value in doc['sha256'].items():
        if sha(path) != value:
            raise ValueError('file fingerprint: '+path)


def main():
    files = owned()
    doc = {'version':1,'scope':'LP42 exact prefix, unique possible critical root and strict lower-half bound; no support exclusion',
           'owned_files':files,'frozen_dependencies':DEPENDENCIES,
           'sha256':{p:sha(p) for p in sorted(set(files)|set(DEPENDENCIES))}}
    verify(doc)
    (HERE/'manifest.json').write_text(json.dumps(doc,sort_keys=True,indent=2)+'\n')
    print(json.dumps({'status':'FROZEN','owned_files':len(files),'frozen_dependencies':len(DEPENDENCIES),
                      'manifest_sha256':hashlib.sha256((HERE/'manifest.json').read_bytes()).hexdigest()},sort_keys=True))


if __name__ == '__main__':
    main()

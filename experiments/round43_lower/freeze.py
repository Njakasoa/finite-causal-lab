"""TG43 owned inventory and fixed mathematical dependencies for LB43."""
from pathlib import Path
import hashlib, importlib.util, json

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
DEPENDENCIES = [
    'experiments/round41/lower_domains.json',
    'experiments/round39_central/phase_tables.py',
    'experiments/round39_central/stationarity.py',
    'experiments/round39_central/polynomial_exact.py',
    'experiments/round39_central/bernstein_exact.py',
    'experiments/round39_central/symbolic_reduction.py',
    'experiments/round40_central/line_symbolic.py',
    'experiments/round40_central/certificate_tools.py',
    'experiments/round42_lower/endpoint_inspect.py',
    'experiments/round42_lower/manifest.json',
    'experiments/round42_lower/freeze.py',
    'experiments/round42_lower/verification_all.json',
    'experiments/round42/contract_verification.json',
    'experiments/round42/domain_verification.json',
    'experiments/round42/determinant_verification.json',
    'experiments/round43/build_gap_zero.py',
    'experiments/round43/check_gap_zero.py',
    'experiments/round43/gap_zero_certificate.json',
    'experiments/round43/gap_zero_verification.json',
    'proofs/lower_support_obstruction.md',
    'proofs/lower_support_determinant.md',
    'proofs/central_two_pair_general.md',
]


def owned():
    paths = [p for p in HERE.rglob('*') if p.is_file() and '__pycache__' not in p.parts
             and p.name!='manifest.json']
    paths.append(ROOT/'proofs/lower_physical_obstruction.md')
    return sorted(str(p.relative_to(ROOT)) for p in paths)


def sha(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()


def verify(document):
    if document.get('version')!=1:
        raise ValueError('manifest version')
    if document.get('owned_files')!=owned():
        raise ValueError('complete owned inventory')
    if document.get('frozen_dependencies')!=DEPENDENCIES:
        raise ValueError('complete dependency inventory')
    expected = set(document['owned_files']) | set(DEPENDENCIES)
    if set(document.get('sha256',{}))!=expected:
        raise ValueError('complete hash inventory')
    for path,value in document['sha256'].items():
        if sha(path)!=value:
            raise ValueError('file fingerprint: '+path)
    # Check the complete LP42 inventory transitively, without redoing its
    # mathematical conversions. The manifest and its verifier are pinned.
    previous = ROOT/'experiments/round42_lower'
    specification = importlib.util.spec_from_file_location('fcl43_frozen42',previous/'freeze.py')
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    module.verify(json.loads((previous/'manifest.json').read_text()))


def main():
    files = owned()
    document = {'version':1,'scope':'TG43 terminal conditional gap and LB43 lower support obstruction; root H certificate frozen separately',
                'owned_files':files,'frozen_dependencies':DEPENDENCIES,
                'sha256':{p:sha(p) for p in sorted(set(files)|set(DEPENDENCIES))}}
    verify(document)
    (HERE/'manifest.json').write_text(json.dumps(document,sort_keys=True,indent=2)+'\n')
    print(json.dumps({'status':'FROZEN','owned_files':len(files),
                      'frozen_dependencies':len(DEPENDENCIES),
                      'manifest_sha256':hashlib.sha256((HERE/'manifest.json').read_bytes()).hexdigest()},sort_keys=True))


if __name__=='__main__':
    main()

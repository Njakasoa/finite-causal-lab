"""Freeze LC50 owned files and every executed mathematical dependency."""
from pathlib import Path
import argparse
import hashlib
import json

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
DEPENDENCIES=[
    'experiments/round39_central/polynomial_exact.py',
    'experiments/round39_central/bernstein_exact.py',
    'experiments/round39_central/piA_polytope.py',
    'experiments/round39_central/phase_tables.py',
    'experiments/round39/check_polytope_cover.py',
    'experiments/round39/check_phase_tables.py',
    'experiments/round40_central/certificate_tools.py',
    'experiments/round49_p01_certificate/pascal_coefficients.py',
    'experiments/round50_scalar/count_model.py',
    'experiments/round50_scalar/scalar_model.py',
    'experiments/round50_scalar/check_J_charts.py',
    'experiments/round50_scalar/check_J_charts.json',
    'proofs/integer_gap_limit.md',
    'proofs/central_hard_stationarity.md',
    'proofs/central_branch_universal.md',
    'proofs/central_two_pair_general.md',
    'proofs/global_contrast_order.md',
    'proofs/singleton_stationarity_bounds.md',
]


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=HERE/'manifest.json')
    args=parser.parse_args()
    owned=sorted(path.relative_to(ROOT).as_posix() for path in HERE.rglob('*')
                 if path.is_file() and '__pycache__' not in path.parts and path.name!='manifest.json')
    owned.append('proofs/low_collision_obstruction.md')
    files=[dict(path=path,role=role,sha256=hashlib.sha256((ROOT/path).read_bytes()).hexdigest())
           for role,paths in [('owned',owned),('dependency',DEPENDENCIES)] for path in paths]
    report=dict(version=1,theorem='LC50',base='fbb9428',files=files,
                scope='Owned exact projection,independent model,certificate,proof,audits,diagnostic and all mathematical dependencies. Runtime replay outputs belong outside this frozen inventory.')
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status='FROZEN',owned=len(owned),dependencies=len(DEPENDENCIES),files=len(files)),sort_keys=True))


if __name__=='__main__':main()

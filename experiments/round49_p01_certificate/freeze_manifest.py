"""Freeze owned p01 low certificate artifacts and all mathematical dependencies."""
from pathlib import Path
import argparse,hashlib,json
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
DEPENDENCIES=[
 'experiments/round39/line_domains.json',
 'experiments/round39/check_affine_feasibility.py',
 'experiments/round39/check_polytope_cover.py',
 'experiments/round39/check_phase_tables.py',
 'experiments/round39_central/phase_tables.py',
 'experiments/round39_central/phase_tables.json',
 'experiments/round39_central/polynomial_exact.py',
 'experiments/round39_central/bernstein_exact.py',
 'experiments/round40/check_domains.py',
 'experiments/round40_central/line_symbolic.py',
 'experiments/round40_central/certificate_tools.py',
 'experiments/round45_planar/planar_model.py',
 'experiments/round46/reverse_projection.py',
 'experiments/round49_p01/corrected_full.py',
 'experiments/round49_p01/corrected_full.json',
 'experiments/round49_p01/mass_model.py',
 'proofs/central_two_pair_general.md',
 'proofs/singleton_stationarity_bounds.md',
]


def main():
 parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'manifest.json');args=parser.parse_args()
 owned=sorted(path.relative_to(ROOT).as_posix() for path in HERE.rglob('*') if path.is_file() and '__pycache__' not in path.parts and path.name!='manifest.json')
 owned.append('proofs/p01_low_minus_obstruction.md')
 rows=[dict(path=path,role=role,sha256=hashlib.sha256((ROOT/path).read_bytes()).hexdigest()) for role,paths in [('owned',owned),('dependency',DEPENDENCIES)] for path in paths]
 report=dict(version=1,theorem='P01L49',base='ebd85d694392fc50bc77bbbf3f95617ffe5516bc',files=rows,scope='Owned sources,certificate,proof,geometry,verification andpreserved failure;all mathematical androot constructor dependencies. Runtime reports must be written outside this inventory.')
 args.output.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status='FROZEN',files=len(rows),owned=len(owned),dependencies=len(DEPENDENCIES)),sort_keys=True))
if __name__=='__main__':main()

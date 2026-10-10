"""Freeze only this owned lot, its proof and explicit read-only dependencies."""
from hashlib import sha256
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
excluded = {'manifest.json', 'reproduce.log', 'reproduce.stderr'}
dependencies = [
    'proofs/integer_gap_limit.md',
    'proofs/variance_escape.md',
    'proofs/population_balancing_global.md',
    'proofs/full_three_round_degree.md',
    'proofs/central_marking_rationality.md',
    'proofs/interior_corner_dilation.md',
    'proofs/singleton_stationarity_bounds.md',
]
files = [path for path in HERE.iterdir() if path.is_file() and path.name not in excluded]
files += [ROOT/'proofs/central_hard_stationarity.md']+[ROOT/name for name in dependencies]
result = dict(schema='finite-causal-lab/central-hard-manifest/v1', base_commit='1097859',
              manifest_self_excluded=True, replay_logs_excluded=['reproduce.log', 'reproduce.stderr'],
              frozen_dependencies=dependencies,
              files={str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest()
                     for path in sorted(files)})
(HERE/'manifest.json').write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
print(json.dumps(dict(status='frozen', files=len(result['files']),
                     manifest_sha256=sha256((HERE/'manifest.json').read_bytes()).hexdigest())))

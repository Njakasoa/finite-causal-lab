"""Create this lot's manifest; not part of mathematical verification."""
from hashlib import sha256
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DEPENDENCIES = [
    'proofs/integer_gap_limit.md', 'proofs/variance_escape.md',
    'proofs/population_balancing_global.md', 'proofs/full_three_round_degree.md',
    'proofs/repeated_three_category_rationality.md']
excluded = {'manifest.json', 'reproduce.log', 'reproduce.stderr'}
paths = sorted(p for p in HERE.iterdir() if p.is_file() and p.name not in excluded)
paths += [ROOT/'proofs/hard_face_margin_constraints.md']
paths += [ROOT/name for name in DEPENDENCIES]
manifest = dict(schema='finite-causal-lab/hard-face-manifest/v1', base_commit='45cce7c',
                files={str(p.relative_to(ROOT)): sha256(p.read_bytes()).hexdigest() for p in sorted(paths)},
                frozen_dependencies=DEPENDENCIES, manifest_self_excluded=True,
                replay_logs_excluded=['reproduce.log', 'reproduce.stderr'])
(HERE/'manifest.json').write_text(json.dumps(manifest, indent=2, sort_keys=True)+'\n')
print(json.dumps(dict(status='frozen', files=len(manifest['files']),
                     manifest_sha256=sha256((HERE/'manifest.json').read_bytes()).hexdigest())))

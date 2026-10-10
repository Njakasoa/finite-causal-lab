"""Manifest confined to followup files and read-only dependencies."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
EXCLUDED={'manifest.json','reproduced.json','reproduction.stderr.log'}
DEPENDENCIES=['experiments/round23_algebraic/archive_io.py','experiments/round23_algebraic/verify_closures.py','experiments/round23_algebraic/support_obstructions.json','experiments/round23_algebraic/support_closures.json.gz','experiments/round22_minimal/factor_circuits.py','experiments/round21_escape/search.py','experiments/round19/analyze_obstruction.py','experiments/round19/explore_attainment.py']
paths=[p for p in HERE.iterdir()if p.is_file()and p.name not in EXCLUDED]+[ROOT/p for p in DEPENDENCIES];files=[]
for p in sorted(paths):
 raw=p.read_bytes();files.append(dict(path=str(p.relative_to(ROOT)),sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw)))
frozen=ROOT/'experiments/round23_algebraic/manifest.json';(HERE/'manifest.json').write_text(json.dumps(dict(schema='finite-causal-lab/round23-followup-manifest/v1',files=files,frozen_manifest_sha256=hashlib.sha256(frozen.read_bytes()).hexdigest()),sort_keys=True,indent=2)+'\n');print(json.dumps(dict(files=len(files),bytes=sum(f['bytes']for f in files))))

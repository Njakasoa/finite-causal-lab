"""Freeze only this lot and its read-only computational dependencies."""
from pathlib import Path
import hashlib,json,gzip
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
DEPENDENCIES=['experiments/round19/analyze_obstruction.py','experiments/round19/explore_attainment.py','experiments/round21_escape/search.py','experiments/round22_minimal/close_circuits.py','experiments/round22_minimal/factor_circuits.py','experiments/round22_minimal/proper_extended.jsonl']+['experiments/round21_escape/'+name+'.jsonl'for name in ['actual_faces','higher_new','ternary_new','higher_scan','commensurate_scan']]
EXCLUDED={'manifest.json','reproduced.json','reproduction.stderr.log'}
paths=[p for p in HERE.iterdir()if p.is_file()and p.name not in EXCLUDED]+[ROOT/p for p in DEPENDENCIES]+[ROOT/'proofs/algebraic_profile_obstruction.md'];files=[]
for p in sorted(paths):
 raw=p.read_bytes();record=dict(path=str(p.relative_to(ROOT)),sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw))
 if p.suffix=='.gz':record.update(json_sha256=hashlib.sha256(gzip.decompress(raw)).hexdigest(),json_bytes=len(gzip.decompress(raw)))
 files.append(record)
(HERE/'manifest.json').write_text(json.dumps(dict(schema='finite-causal-lab/round23-algebraic-manifest/v1',starting_head='14e0371',files=files),sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(files=len(files),bytes=sum(r['bytes']for r in files))))

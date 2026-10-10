"""Freeze the independent review and the exact archive it checks."""
from pathlib import Path
import hashlib
import json

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent

if __name__=='__main__':
    paths={p for p in HERE.rglob('*') if p.is_file() and p.name!='manifest.json'
           and '__pycache__' not in p.parts}
    paths.add(ROOT/'experiments/round33/full_circuits.json')
    records=[]
    for path in sorted(paths):
        data=path.read_bytes()
        records.append(dict(path=str(path.relative_to(ROOT)),bytes=len(data),
                            sha256=hashlib.sha256(data).hexdigest()))
    target=HERE/'manifest.json'
    target.write_text(json.dumps(dict(schema='finite-causal-lab/round33-full-review/v1',
        base='e50e42e',files=records),indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(files=len(records),sha256=hashlib.sha256(target.read_bytes()).hexdigest())))

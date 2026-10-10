"""Hash this reserved lot and its frozen mathematical/code dependencies."""
from pathlib import Path
import ast
import hashlib
import json

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent


def inputs():
    paths={p for p in HERE.rglob('*') if p.is_file()
           and p.name!='manifest.json' and '__pycache__' not in p.parts}
    for name in ('interior_corner_dilation','integer_gap_limit','variance_escape',
                 'population_balancing_global','single_active_mode_rationality',
                 'replication_global_rationality','canonical_variance_face',
                 'central_marking_rationality'):
        paths.add(ROOT/'proofs'/f'{name}.md')
    queue=[p for p in paths if p.suffix=='.py']; seen=set()
    while queue:
        path=queue.pop()
        if path in seen: continue
        seen.add(path)
        for node in ast.walk(ast.parse(path.read_text())):
            modules=[]
            if isinstance(node,ast.ImportFrom) and node.module:
                modules=[node.module]
            elif isinstance(node,ast.Import):
                modules=[entry.name for entry in node.names]
            for module in modules:
                if not module.startswith('experiments.'): continue
                target=ROOT.joinpath(*module.split('.')).with_suffix('.py')
                if target.is_file(): paths.add(target); queue.append(target)
    return paths


if __name__=='__main__':
    records=[]
    for path in sorted(inputs()):
        data=path.read_bytes()
        records.append(dict(path=str(path.relative_to(ROOT)),bytes=len(data),
                            sha256=hashlib.sha256(data).hexdigest()))
    result=dict(schema='finite-causal-lab/round32-interior-manifest/v1',
                base='e7e0e24',files=records)
    target=HERE/'manifest.json'
    target.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(files=len(records),sha256=hashlib.sha256(target.read_bytes()).hexdigest())))

"""Freeze owned files and transitive local Python dependencies; no other edits."""
from pathlib import Path
import ast,hashlib,json
ROOT=Path(__file__).resolve().parents[2]
LOT=Path(__file__).resolve().parent
PROOF=ROOT/'proofs/central_marking_rationality.md'


def dependencies(paths):
    done=set();pending=list(paths)
    while pending:
        path=pending.pop()
        if path in done:continue
        done.add(path)
        if path.suffix!='.py':continue
        for node in ast.walk(ast.parse(path.read_text())):
            names=[]
            if isinstance(node,ast.ImportFrom)and node.module:names=[node.module]
            elif isinstance(node,ast.Import):names=[v.name for v in node.names]
            for name in names:
                local=ROOT.joinpath(*name.split('.')).with_suffix('.py')
                if local.is_file()and local not in done:pending.append(local)
    return done


def build():
    owned={p for p in LOT.iterdir()if p.is_file()and p.name!='manifest.json'}|{PROOF}
    files=dependencies(owned)
    # Mathematical dependencies used in the proof, not mutable root loop30 files.
    files |= {ROOT/'proofs'/name for name in (
        'canonical_two_group_rationality.md','population_balancing_global.md',
        'invariant_profile_rationality.md','integer_gap_limit.md','variance_escape.md',
        'constant_support_global_optimizer.md','uniform_dimension_global_algorithm.md')}
    return dict(schema='finite-causal/central-manifest-v1',base='4b17cc4',
        files={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()for p in sorted(files)})


if __name__=='__main__':
    path=LOT/'manifest.json';path.write_text(json.dumps(build(),sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(files=len(build()['files']),manifest_sha256=hashlib.sha256(path.read_bytes()).hexdigest()),sort_keys=True))

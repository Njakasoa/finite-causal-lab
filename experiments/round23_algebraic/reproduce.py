"""Sequential byte-exact reconstruction and independent checking, <=590 s.
Run from the repository root. Does not run Frank-Wolfe or modify archived files.
"""
from pathlib import Path
from types import SimpleNamespace
from contextlib import redirect_stdout
import hashlib,io,json,signal,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round23_algebraic.archive_io import archive_bytes

def main():
    start=time.monotonic();manifest=json.loads((ROOT/'experiments/round23_algebraic/manifest.json').read_text())
    for record in manifest['files']:
        p=ROOT/record['path'];assert hashlib.sha256(p.read_bytes()).hexdigest()==record['sha256'],str(p)
        if 'json_sha256'in record:assert hashlib.sha256(archive_bytes(p)).hexdigest()==record['json_sha256'],str(p)
    from experiments.round22_minimal import close_circuits
    from experiments.round23_algebraic import inspect_archives,close_supports,analyze_boundary_case,recursive_factor_tree,verify_all,verify_structure
    regenerated=[]
    with tempfile.TemporaryDirectory(prefix='fcl-round23-algebraic-')as folder:
        work=Path(folder)
        jobs=[('closures30.json',lambda out:close_circuits.main(SimpleNamespace(input=ROOT/'experiments/round22_minimal/proper_extended.jsonl',output=out,limit=30))),('all_old_faces.json',lambda out:inspect_archives.main(SimpleNamespace(output=out,max_dimension=40,limit=1000))),('support_closures.json',lambda out:close_supports.main(SimpleNamespace(input=ROOT/'experiments/round23_algebraic/all_old_faces.json',output=out))),('boundary_case.json',lambda out:analyze_boundary_case.main(out)),('recursive_factor_tree.json',lambda out:recursive_factor_tree.main(out))]
        for name,job in jobs:
            output=work/name;capture=io.StringIO()
            with redirect_stdout(capture):job(output)
            generated=output.read_bytes();expected=archive_bytes(ROOT/'experiments/round23_algebraic'/name)
            assert generated==expected,'byte mismatch '+name
            regenerated.append(dict(path=name,json_sha256=hashlib.sha256(generated).hexdigest(),bytes=len(generated)))
    capture=io.StringIO()
    with redirect_stdout(capture):verify_all.main()
    certificates=json.loads(capture.getvalue());assert certificates['verified']==263 and len(certificates['corruptions'])==8
    capture=io.StringIO()
    with redirect_stdout(capture):verify_structure.main()
    structure=json.loads(capture.getvalue());assert structure['tree']['leaves']==4 and structure['parallelogram_faces_verified']==100
    print(json.dumps(dict(schema='finite-causal-lab/round23-algebraic-reproduction/v1',manifest_files=len(manifest['files']),regenerated=regenerated,certificates_verified=certificates['verified'],certificate_corruptions_rejected=len(certificates['corruptions']),structure=structure,seconds=time.monotonic()-start),sort_keys=True,indent=2))
if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590 seconds')));signal.alarm(590);main()

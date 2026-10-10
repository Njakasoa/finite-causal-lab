"""Rebuild only the followup certificate; verify the frozen lot stays unchanged."""
from pathlib import Path
from contextlib import redirect_stdout
import sys,json,hashlib,io,signal,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))

def main():
    start=time.monotonic();here=ROOT/'experiments/round23_followup';manifest=json.loads((here/'manifest.json').read_text())
    for record in manifest['files']:
        p=ROOT/record['path'];assert hashlib.sha256(p.read_bytes()).hexdigest()==record['sha256'],str(p)
    frozen=ROOT/'experiments/round23_algebraic/manifest.json';assert hashlib.sha256(frozen.read_bytes()).hexdigest()==manifest['frozen_manifest_sha256']
    frozen_doc=json.loads(frozen.read_text())
    for record in frozen_doc['files']:
        p=ROOT/record['path'];assert hashlib.sha256(p.read_bytes()).hexdigest()==record['sha256'],'frozen file changed '+str(p)
    from experiments.round23_followup.factor_trees import generate
    from experiments.round23_followup.verify import main as verify
    doc=generate();raw=(json.dumps(doc,default=str,sort_keys=True,indent=2)+'\n').encode();assert raw==(here/'factor_trees.json').read_bytes()
    capture=io.StringIO()
    with redirect_stdout(capture):verify(here/'factor_trees.json')
    result=json.loads(capture.getvalue());assert len(result['corruptions_rejected'])==3 and all(c['complete_rational_tree']for c in result['verified'])
    print(json.dumps(dict(schema='finite-causal-lab/round23-followup-reproduction/v1',certificate_sha256=hashlib.sha256(raw).hexdigest(),byte_identical=True,frozen_manifest_files_unchanged=len(frozen_doc['files']),verified=result,seconds=time.monotonic()-start),sort_keys=True,indent=2))
if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('480 seconds')));signal.alarm(480);main()

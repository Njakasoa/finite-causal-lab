"""Replay universal rare-regime certificates without a service or grid search."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2]
FOLDERS=('round37','round37_feasibility','round37_boundary','round37_boundary_review','round37_claude')
def read(name):return json.loads((ROOT/name).read_text())
def inventory():
    paths=[]
    for name in FOLDERS:
        paths.extend(p for p in (ROOT/'experiments'/name).rglob('*') if p.is_file() and '__pycache__' not in p.parts and not(name=='round37' and p.name=='reproduction.json'))
    paths.extend(ROOT/p for p in ('proofs/rare_feasibility.md','proofs/rare_optimal_construction.md','proofs/rare_boundary_feasibility.md','reports/round37_review.md','literature/round37.md'))
    return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(set(paths))}
def command(argv):
    return subprocess.run([sys.executable,'-B',*argv],cwd=ROOT,text=True,capture_output=True,check=True,timeout=550).stdout

def run(report=None):
    start=time.monotonic();before=inventory()
    if report is None:assert before==read('experiments/round37/reproduction.json')['sha256'],'provenance changed'
    witnesses=[]
    with tempfile.TemporaryDirectory(prefix='finite-causal-round37-') as folder:
        dest=Path(folder)
        for part,script,builder,checker in (
            ('round37','residual_polynomials.py','build_optimal_witness.py','check_optimal_witness.py'),
            ('round37_boundary','boundary_polynomials.py','build_witness.py','check_witness.py')):
            out=dest/part;out.mkdir()
            command([f'experiments/{part}/{script}',str(out)])
            for name in ('corner_polynomials.json','corner_attempt.json'):
                assert (out/name).read_bytes()==(ROOT/'experiments'/part/name).read_bytes(),name
            command([f'experiments/{part}/{builder}',str(out/'optimal_witness.json')])
            assert (out/'optimal_witness.json').read_bytes()==(ROOT/'experiments'/part/'optimal_witness.json').read_bytes()
            verification=command([f'experiments/{part}/{checker}',str(out/'optimal_witness.json')])
            assert verification==(ROOT/'experiments'/part/'optimal_verification.json').read_text()
            witnesses.append(json.loads(verification))
        for script,name in (('residual_identity.py','residual_identity.json'),('check_corner_samples.py','corner_sample_verification.json')):
            command([f'experiments/round37/{script}',str(dest/name)])
            assert (dest/name).read_bytes()==(ROOT/'experiments/round37'/name).read_bytes()
    principal=json.loads(command(['experiments/round37_feasibility/reproduce.py']))
    boundary=json.loads(command(['experiments/round37_boundary_review/reproduce.py']))
    assert principal['status']==boundary['status']=='PASS'
    assert command(['experiments/round37_claude/check_identities.py'])==(ROOT/'experiments/round37_claude/identity_verification.json').read_text()
    meta=read('experiments/round37_claude/metadata.json')
    for name,digest in meta['sha256'].items():
        assert sha256((ROOT/'experiments/round37_claude'/name).read_bytes()).hexdigest()==digest,name
    assert meta['requested_model']=='claude-opus-5-5' and meta['requested_effort']=='high'
    assert meta['timeout_seconds']==1800
    assert meta['status'] in ('success','timeout','error')
    snapshot=read('experiments/round37_claude/input_snapshot.json')
    invocation=read('experiments/round37_claude/command.json')
    assert sorted(snapshot)==['RESEARCH_QUESTION.md','proofs/integer_gap_limit.md']
    for doc in invocation['authorized_documents']:
        assert sha256(snapshot[doc['path']].encode()).hexdigest()==doc['sha256']
    assert inventory()==before,'sources changed during verification'
    result=dict(status='PASS',principal=principal,boundary=boundary,witnesses=witnesses,claude_status=meta['status'],certificate_bytes_identical=True,sha256=before,mutations_rejected=sum(len(w['mutations_rejected']) for w in witnesses)+principal['mutations_rejected']+boundary['mutations_rejected'],max_simultaneous_local_computations=1,local_process_limit_seconds=590,elapsed_seconds=time.monotonic()-start)
    if report:report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    return result
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path)
    args=parser.parse_args();signal.alarm(590)
    print(json.dumps(run(args.report),indent=2,sort_keys=True))

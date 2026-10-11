"""Replay exact central certificates; never rerun discovery or contact a service."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2]
FOLDERS=('round38','round38_central','round38_claude')
def read(name):return json.loads((ROOT/name).read_text())
def inventory():
    paths=[]
    for name in FOLDERS:
        paths.extend(p for p in (ROOT/'experiments'/name).rglob('*') if p.is_file() and '__pycache__' not in p.parts and not(name in ('round38','round38_central') and p.name=='reproduction.json'))
    paths.extend(ROOT/p for p in ('proofs/strict_central_order_counterexample.md','proofs/central_branch_universal.md','reports/round38_review.md'))
    return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(set(paths))}
def command(argv):
    return subprocess.run([sys.executable,'-B',*argv],cwd=ROOT,text=True,capture_output=True,check=True,timeout=550).stdout

def run(report=None):
    start=time.monotonic();before=inventory()
    if report is None:assert before==read('experiments/round38/reproduction.json')['sha256'],'provenance changed'
    witnesses=[]
    with tempfile.TemporaryDirectory(prefix='finite-causal-round38-') as folder:
        dest=Path(folder)
        for prefix,parameters in (('central',(15,3,7,21)),('strict_central',(19,3,9,91))):
            name=prefix+'_counterexample.json';output=dest/name
            command(['experiments/round38/build_central_counterexample.py',str(output),*map(str,parameters)])
            assert output.read_bytes()==(ROOT/'experiments/round38'/name).read_bytes(),name
            verification=command(['experiments/round38/check_central_counterexample.py',str(output)])
            assert verification==(ROOT/'experiments/round38'/(prefix+'_verification.json')).read_text()
            witnesses.append(json.loads(verification))
    # The central branch is replayed independently, including the finite complement.
    branch_script=ROOT/'experiments/round38_central/reproduce.py'
    assert branch_script.exists(), 'missing central branch replay'
    with tempfile.TemporaryDirectory(prefix='finite-causal-cu38-report-') as folder:
        branch=json.loads(command([str(branch_script),'--report',str(Path(folder)/'reproduction.json')]))
    assert branch['status']=='PASS'
    meta=read('experiments/round38_claude/metadata.json')
    for name,digest in meta['sha256'].items():
        assert sha256((ROOT/'experiments/round38_claude'/name).read_bytes()).hexdigest()==digest,name
    assert meta['requested_model']=='claude-opus-5-5' and meta['requested_effort']=='high'
    assert meta['served_models']==['claude-opus-5-5'] and meta['timeout_seconds']==1800
    assert meta['status']=='success' and not meta['timed_out']
    snapshot=read('experiments/round38_claude/input_snapshot.json')
    invocation=read('experiments/round38_claude/command.json')
    assert sorted(snapshot)==['RESEARCH_QUESTION.md','proofs/integer_gap_limit.md']
    for doc in invocation['authorized_documents']:
        assert sha256(snapshot[doc['path']].encode()).hexdigest()==doc['sha256']
    assert inventory()==before,'sources changed during verification'
    result=dict(status='PASS',branch=branch,witnesses=witnesses,claude_status=meta['status'],certificate_bytes_identical=True,sha256=before,mutations_rejected=sum(w['rejected_mutations'] for w in witnesses)+branch['mutations_rejected'],max_simultaneous_local_computations=1,local_process_limit_seconds=590,elapsed_seconds=time.monotonic()-start)
    if report:report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    return result
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path)
    args=parser.parse_args();signal.alarm(590)
    print(json.dumps(run(args.report),indent=2,sort_keys=True))

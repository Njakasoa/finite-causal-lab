"""Replay round36 certificates without external services or exploratory scans."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2]
def read(name):return json.loads((ROOT/name).read_text())
def inventory():
    paths=[]
    for name in ('round36','round36_outer','round36_gap_review','round36_claude'):
        paths.extend(p for p in (ROOT/'experiments'/name).rglob('*')if p.is_file()and '__pycache__'not in p.parts and not(name=='round36'and p.name=='reproduction.json'))
    paths.extend(ROOT/p for p in ('proofs/outer_hard_stationarity.md','proofs/rare_projection_bounds.md','proofs/outer_target_exclusion.md','reports/round36_review.md'))
    return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest()for p in sorted(set(paths))}
def command(argv):
    return subprocess.run([sys.executable,'-B',*argv],cwd=ROOT,text=True,capture_output=True,check=True,timeout=580).stdout

def run(report=None):
    start=time.monotonic();before=inventory()
    if report is None:assert before==read('experiments/round36/reproduction.json')['sha256'],'provenance changed'
    with tempfile.TemporaryDirectory(prefix='finite-causal-round36-')as folder:
        dest=Path(folder)/'endpoint.json'
        command(['experiments/round36/build_endpoint_certificate.py',str(dest)])
        assert dest.read_bytes()==(ROOT/'experiments/round36/endpoint_certificate.json').read_bytes()
        output=command(['experiments/round36/check_endpoint_certificate.py',str(dest)])
        assert output==(ROOT/'experiments/round36/endpoint_verification.json').read_text()
        endpoint=json.loads(output)
        dest=Path(folder)/'gap.json'
        command(['experiments/round36/build_gap_certificate.py',str(dest)])
        assert dest.read_bytes()==(ROOT/'experiments/round36/gap_certificate.json').read_bytes()
    outer=json.loads(command(['experiments/round36_outer/reproduce.py']))
    gap=json.loads(command(['experiments/round36_gap_review/reproduce.py']))
    meta=read('experiments/round36_claude/metadata.json')
    for name,digest in meta['sha256'].items():
        assert sha256((ROOT/'experiments/round36_claude'/name).read_bytes()).hexdigest()==digest,name
    assert meta['requested_model']=='claude-opus-5-5'and meta['requested_effort']=='high'
    assert meta['timeout_seconds']==1800 and meta['status']=='success'
    assert meta['served_models']==['claude-opus-5-5']and not meta['timed_out']
    snapshot=read('experiments/round36_claude/input_snapshot.json')
    invocation=read('experiments/round36_claude/command.json')
    assert sorted(snapshot)==['RESEARCH_QUESTION.md','proofs/integer_gap_limit.md']
    for doc in invocation['authorized_documents']:
        assert sha256(snapshot[doc['path']].encode()).hexdigest()==doc['sha256']
    assert inventory()==before,'sources changed during verification'
    result=dict(status='PASS',endpoint=endpoint,outer=outer,gap=gap,claude_status=meta['status'],certificate_bytes_identical=True,sha256=before,mutations_rejected=len(endpoint['mutations_rejected'])+outer['mutations']+gap['mutations_rejected'],max_simultaneous_local_computations=1,local_process_limit_seconds=590,elapsed_seconds=time.monotonic()-start)
    if report:report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    return result
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path)
    args=parser.parse_args();signal.alarm(590)
    print(json.dumps(run(args.report),indent=2,sort_keys=True))

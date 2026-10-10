"""Replay round35 exact certificates, without any external service call."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2]

def read(name):return json.loads((ROOT/name).read_text())
def inventory():
    paths=[]
    for name in ('round35','round35_central','round35_claude'):
        paths.extend(p for p in (ROOT/'experiments'/name).rglob('*')
                     if p.is_file() and '__pycache__' not in p.parts
                     and not(name=='round35' and p.name=='reproduction.json'))
    paths.extend(ROOT/p for p in ('proofs/singleton_stationarity_bounds.md',
        'proofs/central_hard_stationarity.md',
        'literature/round35.md','reports/round35_review.md'))
    return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest()for p in sorted(set(paths))}
def command(argv):
    return subprocess.run([sys.executable,'-B',*argv],cwd=ROOT,text=True,
                          capture_output=True,check=True,timeout=580).stdout

def run(report=None):
    start=time.monotonic();before=inventory()
    if report is None:assert before==read('experiments/round35/reproduction.json')['sha256'],'provenance changed'
    results={}
    with tempfile.TemporaryDirectory(prefix='finite-causal-round35-')as folder:
        for builder,checker,certificate,verification in [
            ('build_stationarity.py','check_stationarity.py','stationarity_certificate.json','stationarity_verification.json')]:
            dest=Path(folder)/certificate
            command(['experiments/round35/'+builder,str(dest)])
            assert dest.read_bytes()==(ROOT/'experiments/round35'/certificate).read_bytes()
            output=command(['experiments/round35/'+checker,str(dest)])
            assert output==(ROOT/'experiments/round35'/verification).read_text()
            results[certificate]=json.loads(output)
    output=command(['experiments/round35/check_type_identities.py'])
    assert output==(ROOT/'experiments/round35/type_verification.json').read_text()
    results['type_identities']=json.loads(output)
    hard=json.loads(command(['experiments/round35_central/reproduce.py']))
    meta=read('experiments/round35_claude/metadata.json')
    for name,digest in meta['sha256'].items():
        assert sha256((ROOT/'experiments/round35_claude'/name).read_bytes()).hexdigest()==digest,name
    assert meta['requested_model']=='claude-opus-5-5' and meta['requested_effort']=='high'
    assert meta['timeout_seconds']==1800 and meta['status']=='success'
    assert meta['served_models']==['claude-opus-5-5'] and not meta['timed_out']
    snapshot=read('experiments/round35_claude/input_snapshot.json')
    invocation=read('experiments/round35_claude/command.json')
    assert sorted(snapshot)==['RESEARCH_QUESTION.md','proofs/integer_gap_limit.md']
    for doc in invocation['authorized_documents']:
        assert sha256(snapshot[doc['path']].encode()).hexdigest()==doc['sha256']
    assert inventory()==before,'sources changed during verification'
    result=dict(status='PASS',root=results,hard=hard,claude_status=meta['status'],
                certificate_bytes_identical=True,sha256=before,mutations_rejected=16+hard['statistics']['mutations_rejected'],
                max_simultaneous_local_computations=1,local_process_limit_seconds=590,
                elapsed_seconds=time.monotonic()-start)
    if report:report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    return result
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path)
    args=parser.parse_args();signal.alarm(590)
    print(json.dumps(run(args.report),indent=2,sort_keys=True))

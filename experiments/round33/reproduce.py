"""Reproduce round33 exact controls; never invoke an external reviewer."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2]


def read(name):return json.loads((ROOT/name).read_text())


def inventory():
    paths=[]
    for name in ('round33','round33_order','round33_full_review','round33_claude'):
        paths.extend(p for p in (ROOT/'experiments'/name).rglob('*')
                     if p.is_file() and '__pycache__' not in p.parts
                     and not(name=='round33' and p.name=='reproduction.json'))
    paths.extend(ROOT/p for p in ('proofs/scalar_attainment_intervals.md',
        'proofs/canonical_contrast_order.md','proofs/outer_variance_rationality.md',
        'proofs/full_three_round_degree.md','literature/round33.md','reports/round33_review.md',
        'experiments/round30_central/check.py'))
    return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest()for p in sorted(set(paths))}


def command(argv):
    return subprocess.run([sys.executable,'-B',*argv],cwd=ROOT,text=True,
                          capture_output=True,check=True,timeout=470).stdout


def run(report=None):
    start=time.monotonic();before=inventory()
    if report is None:
        assert before==read('experiments/round33/reproduction.json')['sha256'],'provenance changed'
    results={}
    with tempfile.TemporaryDirectory(prefix='finite-causal-round33-')as folder:
        folder=Path(folder)
        dest=folder/'interval_certificate.json'
        command(['experiments/round33/build_intervals.py',str(dest)])
        assert dest.read_bytes()==(ROOT/'experiments/round33/interval_certificate.json').read_bytes()
        output=command(['experiments/round33/check_intervals.py',str(dest)])
        assert output==(ROOT/'experiments/round33/interval_verification.json').read_text()
        results['intervals']=json.loads(output)
        dest=folder/'full_circuits.json'
        command(['experiments/round33/build_full_circuits.py',str(dest)])
        assert dest.read_bytes()==(ROOT/'experiments/round33/full_circuits.json').read_bytes()
    output=command(['experiments/round33/check_outer_factors.py'])
    assert output==(ROOT/'experiments/round33/outer_factor_verification.json').read_text()
    results['outer_factors']=json.loads(output)
    order=json.loads(command(['experiments/round33_order/reproduce.py']))
    circuits=json.loads(command(['experiments/round33_full_review/reproduce.py']))
    meta=read('experiments/round33_claude/metadata.json')
    for name,digest in meta['sha256'].items():
        assert sha256((ROOT/'experiments/round33_claude'/name).read_bytes()).hexdigest()==digest,name
    assert meta['requested_model']=='claude-opus-5-5' and meta['requested_effort']=='high'
    assert meta['timeout_seconds']==1800 and meta['status']=='success'
    assert meta['served_models']==['claude-opus-5-5'] and not meta['timed_out']
    snapshot=read('experiments/round33_claude/input_snapshot.json')
    invocation=read('experiments/round33_claude/command.json')
    assert sorted(snapshot)==['RESEARCH_QUESTION.md','proofs/integer_gap_limit.md']
    for doc in invocation['authorized_documents']:
        assert sha256(snapshot[doc['path']].encode()).hexdigest()==doc['sha256']
    assert inventory()==before,'sources changed during verification'
    result=dict(status='PASS',root=results,order=order,circuits=circuits,claude_status=meta['status'],
                certificate_bytes_identical=True,sha256=before,
                max_simultaneous_local_computations=1,local_process_limit_seconds=590,
                elapsed_seconds=time.monotonic()-start)
    if report:report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path)
    args=parser.parse_args();signal.alarm(590)
    print(json.dumps(run(args.report),indent=2,sort_keys=True))

"""Reproduce round32 certificates without rerunning any external reviewer."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2]


def read(name):return json.loads((ROOT/name).read_text())


def inventory():
    paths=[]
    for name in ('round32','round32_interior','round32_claude'):
        paths.extend(p for p in (ROOT/'experiments'/name).iterdir()
                     if p.is_file() and not(name=='round32' and p.name=='reproduction.json'))
    paths.extend(ROOT/p for p in ('proofs/repeated_three_category_rationality.md',
        'proofs/odd_horizon_corner_classes.md','proofs/interior_corner_dilation.md',
        'literature/round32.md','reports/round32_review.md',
        'experiments/round30_central/check.py','experiments/round31/check_single_mode.py'))
    return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest()for p in sorted(set(paths))}


def command(argv):
    return subprocess.run([sys.executable,'-B',*argv],cwd=ROOT,text=True,
                          capture_output=True,check=True,timeout=470).stdout


def run(report=None):
    start=time.monotonic();before=inventory()
    if report is None:
        assert before==read('experiments/round32/reproduction.json')['sha256'],'provenance changed'
    results={}
    with tempfile.TemporaryDirectory(prefix='finite-causal-round32-')as folder:
        folder=Path(folder)
        for build,check,name,verification in [
                ('build_factors.py','check_factors.py','factor_certificate.json','factor_verification.json'),
                ('build_odd_classes.py','check_odd_classes.py','odd_classes.json','odd_verification.json')]:
            dest=folder/name;command(['experiments/round32/'+build,str(dest)])
            assert dest.read_bytes()==(ROOT/'experiments/round32'/name).read_bytes(),name
            output=command(['experiments/round32/'+check,str(dest)])
            assert output==(ROOT/'experiments/round32'/verification).read_text(),verification
            results[check]=json.loads(output)
    sol=json.loads(command(['experiments/round32_interior/reproduce.py']))
    meta=read('experiments/round32_claude/metadata.json')
    for name,digest in meta['sha256'].items():
        assert sha256((ROOT/'experiments/round32_claude'/name).read_bytes()).hexdigest()==digest,name
    assert meta['requested_model']=='claude-opus-5-5' and meta['requested_effort']=='high'
    assert meta['timeout_seconds']==1800 and meta['status']=='success'
    assert meta['served_models']==['claude-opus-5-5'] and not meta['timed_out']
    snapshot=read('experiments/round32_claude/input_snapshot.json')
    invocation=read('experiments/round32_claude/command.json')
    assert sorted(snapshot)==['RESEARCH_QUESTION.md','proofs/integer_gap_limit.md']
    for doc in invocation['authorized_documents']:
        assert sha256(snapshot[doc['path']].encode()).hexdigest()==doc['sha256']
    assert inventory()==before,'sources changed during verification'
    result=dict(status='PASS',root=results,sol=sol,claude_status=meta['status'],
                certificate_bytes_identical=True,sha256=before,
                max_simultaneous_local_computations=1,local_process_limit_seconds=590,
                elapsed_seconds=time.monotonic()-start)
    if report:report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path)
    args=parser.parse_args();signal.alarm(590)
    print(json.dumps(run(args.report),indent=2,sort_keys=True))

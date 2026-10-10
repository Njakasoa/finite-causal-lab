"""Reproduce exact local certificates; never invoke an external reviewer."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2]


def read(name):return json.loads((ROOT/name).read_text())


def inventory():
    paths=[]
    for name in ('round31','round31_contrasts','round31_claude'):
        paths.extend(p for p in (ROOT/'experiments'/name).iterdir()
                     if p.is_file() and not(name=='round31' and p.name=='reproduction.json'))
    paths.extend(ROOT/p for p in ('proofs/canonical_variance_face.md',
        'proofs/global_contrast_order.md','proofs/single_active_mode_rationality.md','literature/round31.md','reports/round31_review.md',
        'experiments/round30_central/check.py','experiments/round21_escape/search.py',
        'experiments/round19/explore_attainment.py','experiments/round19/analyze_obstruction.py'))
    return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest()for p in sorted(set(paths))}


def command(argv):
    return subprocess.run([sys.executable,'-B',*argv],cwd=ROOT,text=True,
                          capture_output=True,check=True,timeout=470).stdout


def run(report=None):
    start=time.monotonic();before=inventory()
    if report is None:
        assert before==read('experiments/round31/reproduction.json')['sha256'],'provenance changed'
    with tempfile.TemporaryDirectory(prefix='finite-causal-round31-')as folder:
        folder=Path(folder)
        for script,name in [('discovery_facets.py','facets.json'),('build_faces.py','hulls.json')]:
            dest=folder/name;command(['experiments/round31/'+script,str(dest)])
            assert dest.read_bytes()==(ROOT/'experiments/round31'/name).read_bytes(),name
        verification=command(['experiments/round31/check_faces.py',str(folder/'hulls.json')])
        assert verification==(ROOT/'experiments/round31/verification.json').read_text()
    single_mode=command(['experiments/round31/check_single_mode.py'])
    assert single_mode==(ROOT/'experiments/round31/single_mode_verification.json').read_text()
    sol=json.loads(command(['experiments/round31_contrasts/reproduce.py']))
    meta=read('experiments/round31_claude/metadata.json')
    for name,digest in meta['sha256'].items():
        assert sha256((ROOT/'experiments/round31_claude'/name).read_bytes()).hexdigest()==digest,name
    assert meta['requested_model']=='claude-opus-5-5' and meta['requested_effort']=='high'
    assert meta['timeout_seconds']==1800 and meta['status']=='success'
    assert meta['served_models']==['claude-opus-5-5'] and not meta['timed_out']
    snapshot=read('experiments/round31_claude/input_snapshot.json')
    invocation=read('experiments/round31_claude/command.json')
    assert sorted(snapshot)==['RESEARCH_QUESTION.md','proofs/integer_gap_limit.md']
    for doc in invocation['authorized_documents']:
        assert sha256(snapshot[doc['path']].encode()).hexdigest()==doc['sha256']
    assert inventory()==before,'sources changed during verification'
    result=dict(status='PASS',root=json.loads(verification),single_mode=json.loads(single_mode),sol=sol,
                claude_status=meta['status'],certificate_bytes_identical=True,
                sha256=before,max_simultaneous_local_computations=1,
                local_process_limit_seconds=590,elapsed_seconds=time.monotonic()-start)
    if report:
        report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path)
    args=parser.parse_args();signal.alarm(590)
    print(json.dumps(run(args.report),indent=2,sort_keys=True))

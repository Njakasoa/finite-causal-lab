"""Reproduce exact local certificates; never re-invoke the external reviewer."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
def read(name):return json.loads((ROOT/name).read_text())
def inventory():
 paths=[]
 for name in ('round29','round29_canonical','round29_claude'):
  paths.extend(p for p in (ROOT/'experiments'/name).iterdir() if p.is_file() and not(name=='round29' and p.name=='reproduction.json'))
 paths.extend(ROOT/p for p in ('proofs/constant_support_global_optimizer.md','proofs/sparse_marking_rationality.md','proofs/canonical_two_group_rationality.md','literature/round29.md','reports/round29_review.md','experiments/round28/build_orbits.py','experiments/round21_escape/search.py','experiments/round19/explore_attainment.py','experiments/round19/analyze_obstruction.py'))
 return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest()for p in sorted(set(paths))}
def run(report=None):
 start=time.monotonic();before=inventory()
 if report is None:assert before==read('experiments/round29/reproduction.json')['sha256'],'provenance changed'
 from experiments.round29.verify_support import verify
 from experiments.round29.audit_corruptions import run as negative
 checks=verify(read('experiments/round29/support_certificate.json'));assert checks==read('experiments/round29/support_verification.json')
 from experiments.round29.verify_nx import verify as nx_check
 nx=nx_check();assert nx==read('experiments/round29/nx_verification.json')
 corruptions=negative();assert corruptions==read('experiments/round29/corruptions.json')
 with tempfile.TemporaryDirectory(prefix='finite-causal-round29-')as tmp:
  out=Path(tmp)/'support_certificate.json'
  subprocess.run([sys.executable,'-B','experiments/round29/build_support.py',str(out)],cwd=ROOT,check=True,capture_output=True,timeout=470)
  assert out.read_bytes()==(ROOT/'experiments/round29/support_certificate.json').read_bytes()
 sol=json.loads(subprocess.run([sys.executable,'-B','experiments/round29_canonical/reproduce.py'],cwd=ROOT,check=True,capture_output=True,text=True,timeout=470).stdout)
 meta=read('experiments/round29_claude/metadata.json')
 for name,digest in meta['sha256'].items():assert sha256((ROOT/'experiments/round29_claude'/name).read_bytes()).hexdigest()==digest,name
 assert meta['requested_model']=='claude-opus-5-5'and meta['requested_effort']=='high'and meta['timeout_seconds']==1800
 assert meta['status']=='success'and meta['served_models']==['claude-opus-5-5']and not meta['timed_out']
 snapshot=read('experiments/round29_claude/input_snapshot.json');command=read('experiments/round29_claude/command.json')
 assert sorted(snapshot)==['RESEARCH_QUESTION.md','proofs/integer_gap_limit.md']
 for doc in command['authorized_documents']:assert sha256(snapshot[doc['path']].encode()).hexdigest()==doc['sha256']
 assert inventory()==before,'sources changed during verification'
 result=dict(status='PASS',checks=checks,nx=nx,corruptions=corruptions,sol=sol,claude_status=meta['status'],certificate_bytes_identical=True,sha256=before,max_simultaneous_local_computations=1,local_process_limit_seconds=590,elapsed_seconds=time.monotonic()-start)
 if report:
  with report.open('x')as f:f.write(json.dumps(result,indent=2,sort_keys=True)+'\n')
 return result
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--report',type=Path);args=p.parse_args();signal.alarm(590);print(json.dumps(run(args.report),indent=2,sort_keys=True))

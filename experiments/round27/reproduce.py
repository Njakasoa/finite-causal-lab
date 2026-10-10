"""Exact sequential reproduction; no service invocation and no archived rewrites."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))

def read(name):return json.loads((ROOT/name).read_text())
def inventory():
 paths=[]
 for name in ('round27','round27_profiles','round27_claude'):
  paths.extend(p for p in (ROOT/'experiments'/name).iterdir() if p.is_file() and not(name=='round27' and p.name=='reproduction.json'))
 paths.extend(ROOT/p for p in ('proofs/automatic_fraction_divisibility.md','proofs/global_arithmetic_norm_bound.md','proofs/global_minimal_profile_question.md','proofs/exchangeable_profile_rationality.md','proofs/three_round_block_projection.md','literature/round27.md','reports/round27_review.md','experiments/round19/analyze_obstruction.py','experiments/round25/build_controls.py'))
 return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest()for p in sorted(set(paths))}

def run(report=None):
 start=time.monotonic();before=inventory()
 if report is None:assert before==read('experiments/round27/reproduction.json')['sha256'],'provenance changed'
 from experiments.round27.verify_extreme import verify as extreme
 from experiments.round27.verify_exchangeable import verify as exchangeable
 from experiments.round27.audit_corruptions import run as negative
 checks={}
 for name,verify in [('extreme',extreme),('exchangeable',exchangeable)]:
  checks[name]=verify(read('experiments/round27/'+name+'_certificate.json'))
  assert checks[name]==read('experiments/round27/'+name+'_verification.json')
 corruptions=negative();assert corruptions==read('experiments/round27/corruptions.json')
 with tempfile.TemporaryDirectory(prefix='finite-causal-round27-')as tmp:
  for script,archive in [('build_extreme.py','extreme_certificate.json'),('build_exchangeable.py','exchangeable_certificate.json'),('common_fraction_scan.py','common_fraction_scan.json')]:
   out=Path(tmp)/archive
   subprocess.run([sys.executable,'-B','experiments/round27/'+script,str(out)],cwd=ROOT,check=True,capture_output=True,timeout=470)
   if script=='common_fraction_scan.py':
    old=read('experiments/round27/'+archive);old.pop('seconds');new=json.loads(out.read_text());new.pop('seconds');assert new==old
   else:assert out.read_bytes()==(ROOT/'experiments/round27'/archive).read_bytes(),archive
 sol=json.loads(subprocess.run([sys.executable,'-B','experiments/round27_profiles/reproduce.py'],cwd=ROOT,check=True,capture_output=True,text=True,timeout=470).stdout)
 meta=read('experiments/round27_claude/metadata.json')
 for name,digest in meta['sha256'].items():assert sha256((ROOT/'experiments/round27_claude'/name).read_bytes()).hexdigest()==digest,name
 assert meta['requested_model']=='claude-opus-5-5'and meta['requested_effort']=='high'and meta['timeout_seconds']==1800
 assert meta['status']=='success'and meta['served_models']==['claude-opus-5-5']and not meta['timed_out']
 snapshot=read('experiments/round27_claude/input_snapshot.json');command=read('experiments/round27_claude/command.json')
 assert sorted(snapshot)==['RESEARCH_QUESTION.md','proofs/integer_gap_limit.md']
 for doc in command['authorized_documents']:assert sha256(snapshot[doc['path']].encode()).hexdigest()==doc['sha256']
 assert inventory()==before,'sources changed during verification'
 result=dict(status='PASS',**checks,corruptions=corruptions,sol=sol,claude_status=meta['status'],arithmetic_classes=1368,certificate_bytes_identical=True,discovery_identical_except_duration=True,sha256=before,max_simultaneous_local_computations=1,local_process_limit_seconds=590,elapsed_seconds=time.monotonic()-start)
 if report:
  with report.open('x')as f:f.write(json.dumps(result,indent=2,sort_keys=True)+'\n')
 return result
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--report',type=Path);args=p.parse_args();signal.alarm(590);print(json.dumps(run(args.report),indent=2,sort_keys=True))

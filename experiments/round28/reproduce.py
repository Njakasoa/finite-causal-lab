"""Reproduce rational witnesses sequentially without invoking external services."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))

def read(name):return json.loads((ROOT/name).read_text())
def inventory():
 paths=[]
 for name in ('round28','round28_profiles','round28_claude'):
  paths.extend(p for p in (ROOT/'experiments'/name).iterdir() if p.is_file() and not(name=='round28' and p.name=='reproduction.json'))
 paths.extend(ROOT/p for p in ('proofs/replication_global_rationality.md','proofs/population_balancing_global.md','proofs/uniform_dimension_global_algorithm.md','proofs/asymmetric_minimal_profiles.md','literature/round28.md','reports/round28_review.md','experiments/round27/build_exchangeable.py','experiments/round27/verify_exchangeable.py','experiments/round27/exchangeable_certificate.json','experiments/round25/build_controls.py','experiments/round19/analyze_obstruction.py'))
 return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest()for p in sorted(set(paths))}

def run(report=None):
 start=time.monotonic();before=inventory()
 if report is None:assert before==read('experiments/round28/reproduction.json')['sha256'],'provenance changed'
 from experiments.round28.verify_global import verify as global_check
 from experiments.round28.verify_replication import verify as replication
 from experiments.round28.verify_population import verify as population
 from experiments.round28.verify_orbits import verify as orbits
 from experiments.round28.audit_corruptions import run as negative
 checks={}
 for name,verify in [('global',global_check),('replication',replication),('population',population),('orbit',orbits)]:
  checks[name]=verify(read('experiments/round28/'+name+'_certificate.json'))
  assert checks[name]==read('experiments/round28/'+name+'_verification.json')
 corruptions=negative();assert corruptions==read('experiments/round28/corruptions.json')
 with tempfile.TemporaryDirectory(prefix='finite-causal-round28-')as tmp:
  for script,archive in [('build_global.py','global_certificate.json'),('build_replication.py','replication_certificate.json'),('build_population.py','population_certificate.json'),('build_orbits.py','orbit_certificate.json')]:
   out=Path(tmp)/archive
   subprocess.run([sys.executable,'-B','experiments/round28/'+script,str(out)],cwd=ROOT,check=True,capture_output=True,timeout=470)
   assert out.read_bytes()==(ROOT/'experiments/round28'/archive).read_bytes(),archive
 sol=json.loads(subprocess.run([sys.executable,'-B','experiments/round28_profiles/reproduce.py'],cwd=ROOT,check=True,capture_output=True,text=True,timeout=470).stdout)
 meta=read('experiments/round28_claude/metadata.json')
 for name,digest in meta['sha256'].items():assert sha256((ROOT/'experiments/round28_claude'/name).read_bytes()).hexdigest()==digest,name
 assert meta['requested_model']=='claude-opus-5-5'and meta['requested_effort']=='high'and meta['timeout_seconds']==1800
 assert meta['status']=='success'and meta['served_models']==['claude-opus-5-5']and not meta['timed_out']
 snapshot=read('experiments/round28_claude/input_snapshot.json');command=read('experiments/round28_claude/command.json')
 assert sorted(snapshot)==['RESEARCH_QUESTION.md','proofs/integer_gap_limit.md']
 for doc in command['authorized_documents']:assert sha256(snapshot[doc['path']].encode()).hexdigest()==doc['sha256']
 assert inventory()==before,'sources changed during verification'
 result=dict(status='PASS',checks=checks,corruptions=corruptions,sol=sol,claude_status=meta['status'],certificate_bytes_identical=True,sha256=before,max_simultaneous_local_computations=1,local_process_limit_seconds=590,elapsed_seconds=time.monotonic()-start)
 if report:
  with report.open('x')as f:f.write(json.dumps(result,indent=2,sort_keys=True)+'\n')
 return result
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--report',type=Path);args=p.parse_args();signal.alarm(590);print(json.dumps(run(args.report),indent=2,sort_keys=True))

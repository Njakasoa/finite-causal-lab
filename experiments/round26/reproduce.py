"""Sequential exact reproduction of cube parity and global scalar equality."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))

def read(name):return json.loads((ROOT/name).read_text())
def inventory():
 paths=[]
 for name in ('round26','round26_equal','round26_claude'):
  paths.extend(p for p in (ROOT/'experiments'/name).iterdir()if p.is_file()and not(name=='round26'and p.name=='reproduction.json'))
 paths.extend(ROOT/p for p in ('proofs/two_group_parity_criterion.md','proofs/equal_fraction_obstruction.md','proofs/three_round_equality_profiles.md','literature/round26.md','reports/round26_review.md','experiments/round21_escape/search.py','experiments/round19/analyze_obstruction.py'))
 return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest()for p in sorted(set(paths))}

def run(report=None):
 start=time.monotonic();before=inventory()
 if report is None:assert before==read('experiments/round26/reproduction.json')['sha256'],'provenance changed'
 from experiments.round26.verify_cube import verify as check_cube
 from experiments.round26.verify_decompositions import verify as check_decompositions
 from experiments.round26.audit_corruptions import run as negative
 cube=check_cube(read('experiments/round26/cube_certificate.json'))
 assert json.loads(json.dumps(cube))==read('experiments/round26/cube_verification.json')
 dec=check_decompositions(read('experiments/round26/decompositions.json'));assert dec==read('experiments/round26/decomposition_verification.json')
 from experiments.round26.check_claude_profiles import check as claude_profiles
 profile_check=claude_profiles();assert profile_check==read('experiments/round26/claude_profile_check.json')
 corruptions=negative();assert corruptions==read('experiments/round26/corruptions.json')
 with tempfile.TemporaryDirectory(prefix='finite-causal-round26-')as tmp:
  for script,archive in [('build_cube.py','cube_certificate.json'),('build_decompositions.py','decompositions.json'),('arithmetic_filter.py','arithmetic_cases.json'),('parity_arithmetic.py','parity_arithmetic_discovery.json')]:
   out=Path(tmp)/archive
   subprocess.run([sys.executable,'-B','experiments/round26/'+script,str(out)],cwd=ROOT,check=True,capture_output=True,timeout=480)
   if script=='parity_arithmetic.py':
    old=read('experiments/round26/'+archive);old.pop('seconds');assert json.loads(out.read_text())==old
   else:assert out.read_bytes()==(ROOT/'experiments/round26'/archive).read_bytes(),archive
 sol=json.loads(subprocess.run([sys.executable,'-B','experiments/round26_equal/reproduce.py'],cwd=ROOT,check=True,capture_output=True,text=True,timeout=480).stdout)
 meta=read('experiments/round26_claude/metadata.json')
 for name,digest in meta['sha256'].items():assert sha256((ROOT/'experiments/round26_claude'/name).read_bytes()).hexdigest()==digest,name
 assert meta['requested_model']=='claude-opus-5-5'and meta['requested_effort']=='high'and meta['timeout_seconds']==1800
 if meta['status']=='success':assert meta['served_models']==['claude-opus-5-5']
 assert inventory()==before,'sources changed during verification'
 result=dict(status='PASS',cube=cube,decompositions=dec,claude_profiles=profile_check,corruptions=corruptions,sol=sol,claude_status=meta['status'],arithmetic_classes=1264,arithmetic_checks=20564,certificate_bytes_identical=True,discovery_identical_except_duration=True,sha256=before,max_simultaneous_local_computations=1,local_process_limit_seconds=590,elapsed_seconds=time.monotonic()-start)
 if report:
  with report.open('x')as f:f.write(json.dumps(result,indent=2,sort_keys=True)+'\n')
 return result
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--report',type=Path);args=p.parse_args();signal.alarm(590);print(json.dumps(run(args.report),indent=2,sort_keys=True))

"""Sequential exact reproduction of the fixed-profile irrationality milestone."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))

def inventory():
 paths=[]
 for name in ('round24','round24_asymmetric','round24_reduced','round24_claude'):
  paths.extend(p for p in (ROOT/'experiments'/name).iterdir() if p.is_file() and not (name=='round24' and p.name=='reproduction.json'))
 paths.extend(ROOT/p for p in ('proofs/irrational_profile_energy.md','proofs/asymmetric_profile_structure.md','proofs/invariant_profile_rationality.md','proofs/reduced_irrational_profile.md','certificates/irrational_profile.py','tests/test_irrational_profile.py','literature/round24.md'))
 return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(paths)}

def run(report=None):
 start=time.monotonic();before=inventory()
 if report is None:assert before==json.loads((ROOT/'experiments/round24/reproduction.json').read_text())['sha256'],'provenance changed'
 from certificates.irrational_profile import verify,verify_rational,verify_unique
 c=json.loads((ROOT/'experiments/round24_asymmetric/quartic_review.json').read_text())
 algebraic=verify(c);unique=verify_unique(c)
 assert algebraic==json.loads((ROOT/'experiments/round24/independent_verification.json').read_text())
 assert unique==json.loads((ROOT/'experiments/round24/independent_unique.json').read_text())
 from experiments.round24.verify_claude_controls import verify as verify_claude
 claude_controls=verify_claude(json.loads((ROOT/'experiments/round24/claude_controls.json').read_text()))
 assert claude_controls==json.loads((ROOT/'experiments/round24/claude_controls_verification.json').read_text())
 rational=verify_rational(json.loads((ROOT/'experiments/round24/rational_bounds.json').read_text()))
 with tempfile.TemporaryDirectory(prefix='finite-causal-round24-') as tmp:
  for script,name in [('ternary_moment_polytope.py','ternary_moments.json'),('algebraic_candidate.py','algebraic_candidate.json'),('build_rational_bounds.py','rational_bounds.json'),('smaller_candidates.py','smaller_candidates.json'),('build_claude_controls.py','claude_controls.json')]:
   out=Path(tmp)/name
   subprocess.run([sys.executable,'-B',str(ROOT/'experiments/round24'/script),str(out)],cwd=ROOT,capture_output=True,check=True,timeout=480)
   assert out.read_bytes()==(ROOT/'experiments/round24'/name).read_bytes(),name
 sol=json.loads(subprocess.run([sys.executable,'-B','experiments/round24_asymmetric/reproduce.py'],cwd=ROOT,capture_output=True,text=True,check=True,timeout=480).stdout)
 reduced=json.loads(subprocess.run([sys.executable,'-B','experiments/round24_reduced/reproduce.py'],cwd=ROOT,capture_output=True,text=True,check=True,timeout=480).stdout)
 reduced_manifest=json.loads((ROOT/'experiments/round24_reduced/manifest.json').read_text())
 for rec in reduced_manifest['files']+reduced_manifest['read_only_dependencies']:
  assert sha256((ROOT/rec['path']).read_bytes()).hexdigest()==rec['sha256'],rec['path']
 manifest=json.loads((ROOT/'experiments/round24_asymmetric/manifest.json').read_text())
 for rec in manifest['files']+manifest['read_only_dependencies']:
  assert sha256((ROOT/rec['path']).read_bytes()).hexdigest()==rec['sha256'],rec['path']
 meta=json.loads((ROOT/'experiments/round24_claude/metadata.json').read_text())
 for name,digest in meta['sha256'].items():assert sha256((ROOT/'experiments/round24_claude'/name).read_bytes()).hexdigest()==digest,name
 assert inventory()==before,'sources changed during reproduction'
 result=dict(status='PASS',algebraic=algebraic,unique=unique,rational=rational,claude_controls=claude_controls,sol=sol,reduced=reduced,claude_status=meta['status'],all_certificate_bytes_identical=True,sha256=before,max_simultaneous_local_computations=1,local_process_limit_seconds=590,elapsed_seconds=time.monotonic()-start)
 if report:
  with report.open('x') as f:f.write(json.dumps(result,indent=2,sort_keys=True)+'\n')
 return result

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--report',type=Path);args=p.parse_args();signal.alarm(590)
 print(json.dumps(run(args.report),indent=2,sort_keys=True))

"""Sequential exact reproduction for the round23 research milestone."""
from hashlib import sha256
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))


def inventory():
 paths=[]
 for name in ('round23','round23_claude','round23_claude_extended','round23_algebraic','round23_followup'):
  paths.extend(p for p in (ROOT/'experiments'/name).iterdir() if p.is_file() and not (name=='round23' and p.name=='reproduction.json'))
 paths.extend(ROOT/p for p in ('proofs/two_round_profile_rationality.md','proofs/algebraic_profile_obstruction.md','proofs/boundary_optimal_polytope.md','proofs/second_moment_rationality.md','certificates/two_round_ordered_profiles.py','tests/test_two_round_ordered_profiles.py','literature/round23.md'))
 return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(paths)}


def boundary_review():
 c=json.loads((ROOT/'experiments/round23_algebraic/boundary_case.json').read_text())['certificates'][0]
 d=c['instance'];h=list(map(F,c['potential']));dual=list(map(F,c['global_dual']));A=[list(map(F,a)) for a in d['A']]
 slacks=[]
 for j,o in enumerate(d['orbits']):
  counts=o['counts'];q=d['T']*sum(a*x*x for a,x in zip(counts,h))-sum(a*x for a,x in zip(counts,h))**2
  slacks.append(sum(x*row[j] for x,row in zip(dual,A))-q)
 assert slacks[18]==F(6006600,221249489)
 assert all(v>0 for j,v in enumerate(slacks) if j not in c['face_ids'])
 assert [j for j in c['face_ids'] if slacks[j]]==[18]
 result=dict(status='PASS',energy=c['energy'],forced_zero_orbit=18,gap=str(slacks[18]),all_slacks=list(map(str,slacks)),strict_outside_face=6)
 assert result==json.loads((ROOT/'experiments/round23/boundary_dual_review.json').read_text())
 return result


def run(report=None):
 start=time.monotonic();before=inventory()
 if report is None:assert before==json.loads((ROOT/'experiments/round23/reproduction.json').read_text())['sha256'],'provenance changed'
 from certificates.two_round_ordered_profiles import verify
 with tempfile.TemporaryDirectory(prefix='finite-causal-round23-') as tmp:
  p=Path(tmp)/'two_round.json'
  subprocess.run([sys.executable,'-B','experiments/round23/build_two_round.py',str(p)],cwd=ROOT,capture_output=True,check=True,timeout=580)
  assert p.read_bytes()==(ROOT/'experiments/round23/two_round.json').read_bytes(),'certificate changed'
  tr=verify(json.loads(p.read_text()))
  p=Path(tmp)/'boundary_optima.json'
  subprocess.run([sys.executable,'-B','experiments/round23/build_boundary_optima.py',str(p)],cwd=ROOT,capture_output=True,check=True,timeout=480)
  assert p.read_bytes()==(ROOT/'experiments/round23/boundary_optima.json').read_bytes(),'optimal polytope changed'
  from experiments.round23.verify_boundary_optima import run as verify_optima
  optima=verify_optima()
  p=Path(tmp)/'symmetric_three_round.json'
  subprocess.run([sys.executable,'-B','experiments/round23/build_symmetric_three_round.py',str(p)],cwd=ROOT,capture_output=True,check=True,timeout=480)
  assert p.read_bytes()==(ROOT/'experiments/round23/symmetric_three_round.json').read_bytes(),'symmetric profile changed'
  from experiments.round23.verify_symmetric_three_round import run as verify_symmetric
  symmetric=verify_symmetric()
 support=json.loads(subprocess.run([sys.executable,'-B','experiments/round23_algebraic/reproduce.py'],cwd=ROOT,capture_output=True,text=True,check=True,timeout=580).stdout)
 followup=json.loads(subprocess.run([sys.executable,'-B','experiments/round23_followup/reproduce.py'],cwd=ROOT,capture_output=True,text=True,check=True,timeout=480).stdout)
 for folder in ('round23_claude','round23_claude_extended'):
  meta=json.loads((ROOT/'experiments'/folder/'metadata.json').read_text())
  for name,digest in meta['sha256'].items():assert sha256((ROOT/'experiments'/folder/name).read_bytes()).hexdigest()==digest,name
 assert inventory()==before,'sources changed during verification'
 result=dict(status='PASS',two_round=tr,support=support,recursive_followup=followup,optimal_polytope=optima,symmetric_three_round=symmetric,boundary_review=boundary_review(),all_certificate_bytes_identical=True,sha256=before,max_simultaneous_computations=1,process_limit_seconds=590,elapsed_seconds=time.monotonic()-start)
 if report:
  with report.open('x') as f:f.write(json.dumps(result,indent=2,sort_keys=True)+'\n')
 return result

if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path);args=parser.parse_args();signal.alarm(590)
 print(json.dumps(run(args.report),indent=2,sort_keys=True))

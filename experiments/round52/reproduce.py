"""Targeted exact reproduction of D6 and CP arithmetic; Claude is not a dependency."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
COMMANDS=[('round52_candidate/build_exact.py','round52_candidate/algebra.json'),('round52_candidate/check_exact.py','round52_candidate/verification.json'),('round52_candidate_review/check.py','round52_candidate_review/verification.json'),('round52_arithmetic/check.py','round52_arithmetic/verification.json'),('round52/audit_claude.py','round52/claude_verification.json')]
def stable(x):
 if isinstance(x,dict):return {k:stable(v)for k,v in x.items()if k!='elapsed_seconds'}
 if isinstance(x,list):return [stable(v)for v in x]
 return x

def inventory():
 paths=[]
 for name in ('round52','round52_candidate','round52_candidate_review','round52_arithmetic','round52_claude'):
  paths.extend(p for p in (ROOT/'experiments'/name).rglob('*')if p.is_file()and '__pycache__'not in p.parts and p.suffix!='.pyc'and not(name=='round52'and p.name=='reproduction.json'))
 for p in subprocess.check_output(['git','ls-tree','-r','--name-only','7b82d191caa7fd8ebbb24b0f6b895185346223dc'],cwd=ROOT,text=True).splitlines():
  if p.startswith(('experiments/','proofs/'))and p!='experiments/round4/entropy_provenance.json':paths.append(ROOT/p)
 paths.extend(ROOT/p for p in ('experiments/round52/reproduce.py','experiments/round52/d6_root_review.md','proofs/degree_six_integer_gap.md','proofs/canonical_profile_congruences.md','literature/round52.md','reports/round52_review.md'))
 return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest()for p in sorted(set(paths))}

def main():
 signal.alarm(590);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path);args=parser.parse_args();before=inventory()
 if args.report is None:assert before==json.loads((HERE/'reproduction.json').read_text())['sha256']
 with tempfile.TemporaryDirectory(prefix='finite-causal-d6-')as folder:
  for i,(script,archived)in enumerate(COMMANDS):
   output=Path(folder)/f'{i}.json';subprocess.run([sys.executable,'-B',str(ROOT/'experiments'/script),'--output',str(output)],cwd=ROOT,check=True,capture_output=True,text=True,timeout=540)
   assert stable(json.loads(output.read_text()))==stable(json.loads((ROOT/'experiments'/archived).read_text())),archived
 meta=json.loads((ROOT/'experiments/round52_claude/provenance.json').read_text());assert meta['calls']==1 and meta['timeout_seconds'] is None and meta['run']['returncode']==0
 for name,h in meta['sha256'].items():assert sha256((ROOT/'experiments/round52_claude'/name).read_bytes()).hexdigest()==h
 assert inventory()==before
 root=json.loads((ROOT/'experiments/round52_candidate/verification.json').read_text());review=json.loads((ROOT/'experiments/round52_candidate_review/verification.json').read_text())
 assert root['theta_polynomial']==review['theta_polynomial']and root['energy_minimal_polynomial']==review['energy_minimal_polynomial']
 assert root['energy_degree']==review['energy_field_degree']==6
 out=dict(status='PASS',scope='D6 global via IG/CP/PB; exact independent labeled review; historical sources frozen, prior tests not rerun',scientific_replays=len(COMMANDS),energy_degree=6,ig_coefficient_degree=6,allowed_labeled_triples=review['allowed_labeled_triples'],positive_labeled_triples=review['positive_labeled_triples'],labeled_margin_identities=review['labeled_margin_identities'],labeled_stationarity_identities=review['labeled_stationarity_identities'],rejected_mutations=review.get('rejected_mutations',[]),claude_dependency=False,claude_calls=1,claude_elapsed_seconds=meta['run']['elapsed_seconds'],claude_timeout_seconds=None,claude_selected_identities=116,sha256=before,elapsed_seconds=time.monotonic()-start)
 if args.report:args.report.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()

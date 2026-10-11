"""Replay exact SO57/EE57 certificates and audit frozen provenance."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
BASE='6e108536632e9c22c08ad13db62f22bd7b5cd014'
def stable(x):
 if isinstance(x,dict):return {k:stable(v) for k,v in x.items() if k!='elapsed_seconds'}
 if isinstance(x,list):return [stable(v) for v in x]
 return x

def inventory():
 paths=[]
 for folder in ('round57','round57_exact','round57_review','round57_search','round57_physical_search'):
  paths.extend(p for p in (ROOT/'experiments'/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and not(folder=='round57' and p.name=='reproduction.json'))
 for name in subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines():
  if name.startswith(('experiments/','proofs/')) and name!='experiments/round4/entropy_provenance.json':paths.append(ROOT/name)
 paths.extend(ROOT/name for name in ('proofs/four_round_scalar_optimum.md','proofs/energetic_exclusion_ef56.md','reports/round57_review.md','reports/round57_next_steps.md','experiments/round56_claude/command.json','experiments/round56_claude/prompt.txt'))
 return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(set(paths))}

def main():
 signal.alarm(540);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path);args=parser.parse_args();before=inventory()
 if args.report is None:assert before==json.loads((HERE/'reproduction.json').read_text())['sha256']
 manifest=json.loads((ROOT/'experiments/round57_review/manifest.json').read_text());assert manifest['status']=='FROZEN_FAVORABLE_EXACT_REVIEW'
 for entry in manifest['owned_files']+manifest['read_dependencies']:assert sha256((ROOT/entry['path']).read_bytes()).hexdigest()==entry['sha256'],entry['path']
 checks=[('round57_exact','check.py','verification.json'),('round57_review','check_scalar.py','scalar_verification.json'),('round57_review','check_exchanges.py','exchange_verification.json')]
 outputs=[]
 with tempfile.TemporaryDirectory(prefix='finite-causal-round57-') as folder:
  for i,(where,script,saved) in enumerate(checks):
   destination=Path(folder)/f'{i}.json'
   subprocess.run([sys.executable,'-B',str(ROOT/'experiments'/where/script),'--output',str(destination)],cwd=ROOT,check=True,capture_output=True,text=True,timeout=120)
   result=json.loads(destination.read_text());assert stable(result)==stable(json.loads((ROOT/'experiments'/where/saved).read_text()));outputs.append(result)
 labeled,scalar,exchanges=outputs
 assert labeled['energy']==scalar['energy']=='16854/7949'
 assert labeled['IG_constant']==scalar['IG_constant']=='4494400/558234423'
 assert labeled['EF56_segment_energy_gap']==scalar['EF56_energy_gap']=='15730400/63186601'
 assert labeled['unique_optimal_potential'] and scalar['graph_connected_vertices']==36
 assert labeled['labeled_cells_checked']==scalar['labeled_cells_covered_by_category_lift']==4400
 assert exchanges['omega2_size']==34 and len(exchanges['exchanges'])==4
 assert exchanges['range_checks_case_A']==1024 and exchanges['range_checks_case_B']==256
 command=json.loads((ROOT/'experiments/round56_claude/command.json').read_text())
 prompt=(ROOT/'experiments/round56_claude/prompt.txt').read_bytes()
 assert prompt==(ROOT/'experiments/round56/claude_prompt_prepared.md').read_bytes()
 assert sha256(prompt).hexdigest()==command['prompt_sha256'] and command['timeout_seconds'] is None
 assert inventory()==before
 out=dict(status='PASS',scope='SO57 exact fixed-profile global optimum and closed-segment gap; EE57 exact identities supporting the separate uniform analytical proof',scientific_replays=3,energy=labeled['energy'],IG_constant=labeled['IG_constant'],labeled_cells=4400,positive_orbits=16,unique_optimal_potential=True,EF56_closed_segment_energy_gap=labeled['EF56_segment_energy_gap'],exchange_identities=4,range_checks=1280,rejected_mutations=labeled['rejected_mutations'],independent_reconstruction=True,claude_calls_authorized_and_started=1,claude_output_imported=False,claude_scope='Historical checkpoint: pending call; evolving raw outputs excluded from scientific inventory',sha256=before,elapsed_seconds=time.monotonic()-start)
 if args.report:args.report.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()

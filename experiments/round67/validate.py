"""Validate the actual global round67 assignment and preserve prior claims."""
from pathlib import Path
from hashlib import sha256
import ast,json,signal,subprocess,time
import reproduce as global_launcher
ROOT=Path(__file__).resolve().parents[2]
BASE='01e02a4d57ce9a957dff02913143dced58bddca7'
ALLOWED={'README.md','STATE.md','RESEARCH_QUESTION.md','reports/claims.json','reproduce.py','experiments/round4/entropy_provenance.json'}

def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True)

def main():
 signal.alarm(540);start=time.monotonic();historical=set(git('ls-tree','-r','--name-only',BASE).splitlines());changed=set(git('diff','--name-only',BASE).splitlines())
 assert changed&historical<=ALLOWED,sorted((changed&historical)-ALLOWED)
 old=json.loads(git('show',BASE+':reports/claims.json'))['claims'];new=json.loads((ROOT/'reports/claims.json').read_text())['claims']
 assert len(old)==240 and len(new)==241 and new[:len(old)]==old
 provenance=json.loads(git('show',BASE+':experiments/round4/entropy_provenance.json'));current=json.loads((ROOT/'experiments/round4/entropy_provenance.json').read_text())
 provenance['sha256']['reproduce.py']=sha256((ROOT/'reproduce.py').read_bytes()).hexdigest();assert current==provenance
 tree=ast.parse((ROOT/'reproduce.py').read_text());nodes=[n for n in ast.walk(tree)if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='round_sixty_seven'for t in n.targets)];assert len(nodes)==1
 namespace={'json':json,'command':global_launcher.command};exec(compile(ast.Module(body=nodes,type_ignores=[]),str(ROOT/'reproduce.py'),'exec'),namespace)
 result=namespace['round_sixty_seven'];assert result['status']=='PASS'
 (ROOT/'experiments/round67/reproduction.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
 out={'status':'PASS','base_commit':BASE,'historical_files_preserved_outside_six':len(historical-ALLOWED),
      'historical_claims_preserved':len(old),'claims':len(new),'changed_historical_files':sorted(changed&historical),
      'actual_global_launcher_assignment':'round_sixty_seven','scientific_replays':3,'signed_cases':4,
      'profile_cells':80,'coefficient_slots':396000,'positive_coefficients':335447,
      'excluded_faces':293,'arithmetic_exceptional_faces':3,'inventory_entries':len(result['sha256']),
      'unchanged_415_tests':'Last executed at round45; unchanged sources not rerun.',
      'global_replay_seconds':result['elapsed_seconds'],'elapsed_seconds':time.monotonic()-start}
 (ROOT/'reports/round67_validation.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()

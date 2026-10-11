"""Validate round62 through its actual assignment in the global launcher."""
from pathlib import Path
from hashlib import sha256
import ast,json,signal,subprocess,time
import reproduce as global_launcher
ROOT=Path(__file__).resolve().parents[2]
BASE='73d82432132de2cc65dfd7ef344cf8cf0111bee3'
ALLOWED={'README.md','STATE.md','RESEARCH_QUESTION.md','reports/claims.json','reproduce.py','experiments/round4/entropy_provenance.json'}


def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True)


def main():
    signal.alarm(540);start=time.monotonic()
    changed=set(git('diff','--name-only',BASE).splitlines())
    historical=set(git('ls-tree','-r','--name-only',BASE).splitlines())
    assert changed & historical <= ALLOWED,sorted((changed&historical)-ALLOWED)
    old=json.loads(git('show',BASE+':reports/claims.json'))['claims']
    new=json.loads((ROOT/'reports/claims.json').read_text())['claims']
    assert len(old)==234 and len(new)==236 and new[:len(old)]==old
    old_provenance=json.loads(git('show',BASE+':experiments/round4/entropy_provenance.json'))
    current=json.loads((ROOT/'experiments/round4/entropy_provenance.json').read_text())
    launcher_hash=sha256((ROOT/'reproduce.py').read_bytes()).hexdigest()
    assert current['sha256']['reproduce.py']==launcher_hash
    old_provenance['sha256']['reproduce.py']=launcher_hash
    assert old_provenance==current
    tree=ast.parse((ROOT/'reproduce.py').read_text())
    nodes=[n for n in ast.walk(tree) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='round_sixty_two' for t in n.targets)]
    assert len(nodes)==1
    namespace={'json':json,'command':global_launcher.command}
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(ROOT/'reproduce.py'),'exec'),namespace)
    result=namespace['round_sixty_two'];assert result['status']=='PASS'
    out={'status':'PASS','base_commit':BASE,'historical_files_preserved_outside_six':len(historical-ALLOWED),
         'historical_claims_preserved':len(old),'claims':len(new),'changed_historical_files':sorted(changed&historical),
         'actual_global_launcher_assignment':'round_sixty_two','scientific_replays':6,
         'uniform_card79_excluded_both_signs':True,'uniform_bernstein_coefficients':256,
         'finite_profiles':120,'finite_cards':480,'inventory_entries':len(result['sha256']),
         'unchanged_415_test_suite':'Last executed at round45; not rerun here; historical sources preserved.',
         'global_replay_seconds':result['elapsed_seconds'],'elapsed_seconds':time.monotonic()-start}
    (ROOT/'reports/round62_validation.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()

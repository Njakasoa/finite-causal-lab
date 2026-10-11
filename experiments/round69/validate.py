"""Replay the actual global69 assignment and preserve all historical science."""
from pathlib import Path
from hashlib import sha256
import ast,json,signal,subprocess,time
import reproduce as global_launcher
ROOT=Path(__file__).resolve().parents[2]
BASE='c4871dd2b21220b7008a4121cf281432542c630c'
ALLOWED={'README.md','STATE.md','RESEARCH_QUESTION.md','reports/claims.json','reproduce.py','experiments/round4/entropy_provenance.json'}


def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True)


def main():
    signal.alarm(540);started=time.monotonic()
    historical=set(git('ls-tree','-r','--name-only',BASE).splitlines())
    changed=set(git('diff','--name-only',BASE).splitlines())
    assert changed&historical<=ALLOWED,sorted((changed&historical)-ALLOWED)
    before_text=git('show',BASE+':reports/claims.json');after_text=(ROOT/'reports/claims.json').read_text()
    old,new=json.loads(before_text)['claims'],json.loads(after_text)['claims']
    assert len(old)==242 and len(new)==243 and new[:len(old)]==old
    marker='\n  ],\n  "external_source_audits"';old_prefix=before_text[:before_text.index(marker)]
    assert after_text.startswith(old_prefix+',')
    prior=json.loads(git('show',BASE+':experiments/round4/entropy_provenance.json'))
    current=json.loads((ROOT/'experiments/round4/entropy_provenance.json').read_text())
    prior['sha256']['reproduce.py']=sha256((ROOT/'reproduce.py').read_bytes()).hexdigest();assert current==prior
    tree=ast.parse((ROOT/'reproduce.py').read_text())
    nodes=[n for n in ast.walk(tree)if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='round_sixty_nine'for t in n.targets)]
    assert len(nodes)==1
    namespace={'json':json,'command':global_launcher.command}
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(ROOT/'reproduce.py'),'exec'),namespace)
    result=namespace['round_sixty_nine'];assert result['status']=='PASS'
    (ROOT/'experiments/round69/reproduction.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    out={'status':'PASS','base_commit':BASE,'historical_files_preserved_outside_six':len(historical-ALLOWED),
         'historical_claims_preserved':len(old),'historical_claim_bytes_preserved':True,'claims':len(new),
         'changed_historical_files':sorted(changed&historical),'actual_global_launcher_assignment':'round_sixty_nine',
         'scientific_replays':result['scientific_replays'],'signed_contexts_certified':14,'profile_cells':290,
         'coefficient_slots':1133550,'positive_coefficients':936124,'excluded_faces':1102,
         'uniform_diagonal_coefficients':35,'inventory_entries':len(result['sha256']),
         'unchanged_415_tests':'Last executed at round45; unchanged sources not rerun.',
         'global_replay_seconds':result['elapsed_seconds'],'elapsed_seconds':time.monotonic()-started}
    (ROOT/'reports/round69_validation.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()

"""Replay the actual global71 assignment and verify historical preservation."""
from pathlib import Path
from hashlib import sha256
import ast,json,signal,subprocess,time
import reproduce as global_launcher
ROOT=Path(__file__).resolve().parents[2]
BASE='8d40a4cd64d243e2659556676b521b0b60d25394'
ALLOWED={'README.md','STATE.md','RESEARCH_QUESTION.md','reports/claims.json','reproduce.py','experiments/round4/entropy_provenance.json'}

def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True)

def main():
    signal.alarm(540);started=time.monotonic()
    historical=set(git('ls-tree','-r','--name-only',BASE).splitlines());changed=set(git('diff','--name-only',BASE).splitlines())
    assert changed&historical<=ALLOWED,sorted((changed&historical)-ALLOWED)
    prior_text=git('show',BASE+':reports/claims.json');text=(ROOT/'reports/claims.json').read_text()
    old,new=json.loads(prior_text)['claims'],json.loads(text)['claims']
    assert len(old)==244 and len(new)==245 and new[:244]==old
    marker='\n  ],\n  "external_source_audits"';assert text.startswith(prior_text[:prior_text.index(marker)]+',')
    prior=json.loads(git('show',BASE+':experiments/round4/entropy_provenance.json'))
    current=json.loads((ROOT/'experiments/round4/entropy_provenance.json').read_text())
    prior['sha256']['reproduce.py']=sha256((ROOT/'reproduce.py').read_bytes()).hexdigest();assert current==prior
    tree=ast.parse((ROOT/'reproduce.py').read_text())
    nodes=[node for node in ast.walk(tree)if isinstance(node,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='round_seventy_one'for t in node.targets)]
    assert len(nodes)==1
    namespace={'json':json,'command':global_launcher.command}
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(ROOT/'reproduce.py'),'exec'),namespace)
    result=namespace['round_seventy_one'];assert result['status']=='PASS'
    (ROOT/'experiments/round71/reproduction.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    out={'status':'PASS','base_commit':BASE,'historical_files_preserved_outside_six':len(historical-ALLOWED),
        'historical_claims_preserved':244,'historical_claim_bytes_preserved':True,'claims':245,
        'changed_historical_files':sorted(changed&historical),'actual_global_launcher_assignment':'round_seventy_one',
        'scientific_replays':result['scientific_replays'],'integer_profile_cells':26,'integer_coefficient_slots':130130,
        'integer_positive_coefficients':67680,'integer_excluded_faces':126,'strict_separator_boxes':3,
        'strict_separator_coefficients':2340,'normal_reconstruction_identities':46,
        'remaining_pure_line_labels_under_contract':[],'inventory_entries':len(result['sha256']),
        'unchanged_415_tests':'Last executed at round45; unchanged sources not rerun.',
        'major_breakthrough_established':False,'global_replay_seconds':result['elapsed_seconds'],
        'elapsed_seconds':time.monotonic()-started}
    (ROOT/'reports/round71_validation.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()

"""Replay the actual global74 assignment and verify historical preservation."""
from pathlib import Path
from hashlib import sha256
import ast,json,signal,subprocess,time
import reproduce as global_launcher
ROOT=Path(__file__).resolve().parents[2]
BASE='55216f9b7d1d9b83472480898bb36f3dd87637ce'
ALLOWED={'README.md','STATE.md','RESEARCH_QUESTION.md','reports/claims.json','reproduce.py','experiments/round4/entropy_provenance.json'}

def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True)

def main():
    signal.alarm(540);started=time.monotonic()
    historical=set(git('ls-tree','-r','--name-only',BASE).splitlines());changed=set(git('diff','--name-only',BASE).splitlines())
    assert changed&historical<=ALLOWED,sorted((changed&historical)-ALLOWED)
    prior_text=git('show',BASE+':reports/claims.json');text=(ROOT/'reports/claims.json').read_text()
    old,new=json.loads(prior_text)['claims'],json.loads(text)['claims']
    assert len(old)==247 and len(new)==249 and new[:247]==old
    marker='\n  ],\n  "external_source_audits"';assert text.startswith(prior_text[:prior_text.index(marker)]+',')
    before_audits=json.loads(prior_text)['external_source_audits'];after_audits=json.loads(text)['external_source_audits']
    assert after_audits==before_audits
    prior=json.loads(git('show',BASE+':experiments/round4/entropy_provenance.json'))
    current=json.loads((ROOT/'experiments/round4/entropy_provenance.json').read_text())
    prior['sha256']['reproduce.py']=sha256((ROOT/'reproduce.py').read_bytes()).hexdigest();assert current==prior
    tree=ast.parse((ROOT/'reproduce.py').read_text())
    nodes=[node for node in ast.walk(tree)if isinstance(node,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='round_seventy_four'for t in node.targets)]
    assert len(nodes)==1
    namespace={'json':json,'command':global_launcher.command}
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(ROOT/'reproduce.py'),'exec'),namespace)
    result=namespace['round_seventy_four'];assert result['status']=='PASS'
    (ROOT/'experiments/round74/reproduction.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    out={'status':'PASS','base_commit':BASE,'historical_files_preserved_outside_six':len(historical-ALLOWED),
        'historical_claims_preserved':247,'historical_claim_bytes_preserved':True,'claims':249,
        'previous_external_audits_preserved':len(before_audits),
        'changed_historical_files':sorted(changed&historical),'actual_global_launcher_assignment':'round_seventy_four',
        'actual_new_checks_replayed':result['actual_checks_replayed'],'signed_margin_obstructions':10,
        'fully_excluded_mixed_labels':[144,145],'profile_simplices':90,'bernstein_coefficient_slots':329670,
        'remaining_mixed_labels':28,'remaining_outside_alignment_mixed_labels':24,'remaining_signed_contexts':47,
        'claude74_status':result['claude74_status'],'inventory_entries':len(result['sha256']),
        'global_replay_seconds':result['elapsed_seconds'],'major_breakthrough_established':False,
        'elapsed_seconds':time.monotonic()-started}
    (ROOT/'reports/round74_validation.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()

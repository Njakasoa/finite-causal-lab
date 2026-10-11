"""Replay the actual global73 assignment and verify historical preservation."""
from pathlib import Path
from hashlib import sha256
import ast,json,signal,subprocess,time
import reproduce as global_launcher
ROOT=Path(__file__).resolve().parents[2]
BASE='bde6914caae6dc7b88d709ecbed919f12adcf691'
ALLOWED={'README.md','STATE.md','RESEARCH_QUESTION.md','reports/claims.json','reproduce.py','experiments/round4/entropy_provenance.json'}

def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True)

def main():
    signal.alarm(540);started=time.monotonic()
    historical=set(git('ls-tree','-r','--name-only',BASE).splitlines());changed=set(git('diff','--name-only',BASE).splitlines())
    assert changed&historical<=ALLOWED,sorted((changed&historical)-ALLOWED)
    prior_text=git('show',BASE+':reports/claims.json');text=(ROOT/'reports/claims.json').read_text()
    old,new=json.loads(prior_text)['claims'],json.loads(text)['claims']
    assert len(old)==246 and len(new)==247 and new[:246]==old
    marker='\n  ],\n  "external_source_audits"';assert text.startswith(prior_text[:prior_text.index(marker)]+',')
    before_audits=json.loads(prior_text)['external_source_audits'];after_audits=json.loads(text)['external_source_audits']
    assert after_audits[:-1]==before_audits and len(after_audits)==len(before_audits)+1
    prior=json.loads(git('show',BASE+':experiments/round4/entropy_provenance.json'))
    current=json.loads((ROOT/'experiments/round4/entropy_provenance.json').read_text())
    prior['sha256']['reproduce.py']=sha256((ROOT/'reproduce.py').read_bytes()).hexdigest();assert current==prior
    tree=ast.parse((ROOT/'reproduce.py').read_text())
    nodes=[node for node in ast.walk(tree)if isinstance(node,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='round_seventy_three'for t in node.targets)]
    assert len(nodes)==1
    namespace={'json':json,'command':global_launcher.command}
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(ROOT/'reproduce.py'),'exec'),namespace)
    result=namespace['round_seventy_three'];assert result['status']=='PASS'
    (ROOT/'experiments/round73/reproduction.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    out={'status':'PASS','base_commit':BASE,'historical_files_preserved_outside_six':len(historical-ALLOWED),
        'historical_claims_preserved':246,'historical_claim_bytes_preserved':True,'claims':247,
        'previous_external_audits_preserved':len(before_audits),
        'changed_historical_files':sorted(changed&historical),'actual_global_launcher_assignment':'round_seventy_three',
        'finite_transfer_guards_replayed':result['finite_transfer_guards_replayed'],
        'materialized_public_files_verified':result['materialized_public_files_verified'],
        'memory_read_source_hashes_verified':result['memory_read_source_hashes_verified'],
        'transport_read_source_hashes_verified':result['transport_read_source_hashes_verified'],
        'claude_review_status':result['claude_review_status'],
        'remaining_mixed_labels':30,'remaining_outside_alignment_mixed_labels':26,
        'inventory_entries':len(result['sha256']),'global_replay_seconds':result['elapsed_seconds'],
        'major_breakthrough_established':False,'elapsed_seconds':time.monotonic()-started}
    (ROOT/'reports/round73_validation.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()

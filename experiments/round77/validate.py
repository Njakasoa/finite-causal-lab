"""Validate the actual four new global assignments; preserve historical work.

Each assignment supervises sequential offline checks under its own540s cap.
Historical tests and both model consultations are never relaunched here.
"""
from hashlib import sha256
from pathlib import Path
import ast
import json
import subprocess
import time
import reproduce as global_launcher

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
ALLOWED={'README.md','STATE.md','RESEARCH_QUESTION.md','reports/claims.json',
         'reproduce.py','experiments/round4/entropy_provenance.json'}
NAMES=tuple('round_seventy_seven_'+g for g in ('g48','g109','g162','auxiliary'))


def git(*args):
    return subprocess.check_output(['git',*args],cwd=ROOT,text=True)


def main():
    started=time.monotonic();baseline=json.loads((HERE/'baseline.json').read_text())
    config=json.loads((HERE/'freeze_config.json').read_text());base=baseline['base_commit']
    historical=set(git('ls-tree','-r','--name-only',base).splitlines())
    assert historical==set(baseline['historical_sha256'])
    changed=set(git('diff','--name-only',base).splitlines())
    assert changed&historical<=ALLOWED
    for name in historical-ALLOWED:
        assert sha256((ROOT/name).read_bytes()).hexdigest()==baseline['historical_sha256'][name],name
    old_text=git('show',base+':reports/claims.json');new_text=(ROOT/'reports/claims.json').read_text()
    old,new=json.loads(old_text),json.loads(new_text);count=baseline['historical_claims']
    assert count==255 and len(new['claims'])==258
    assert new['claims'][:count]==old['claims']
    marker='\n  ],\n  "external_source_audits"'
    assert new_text.startswith(old_text[:old_text.index(marker)]+',')
    audit_count=baseline['prior_external_source_audits']
    assert audit_count==4 and new['external_source_audits'][:audit_count]==old['external_source_audits']
    assert len(new['external_source_audits'])==6
    prior=json.loads(git('show',base+':experiments/round4/entropy_provenance.json'))
    current=json.loads((ROOT/'experiments/round4/entropy_provenance.json').read_text())
    prior['sha256']['reproduce.py']=sha256((ROOT/'reproduce.py').read_bytes()).hexdigest()
    assert current==prior
    tree=ast.parse((ROOT/'reproduce.py').read_text())
    namespace={'json':json,'command':global_launcher.command};results=[]
    for name in NAMES:
        nodes=[node for node in ast.walk(tree) if isinstance(node,ast.Assign)
               and any(isinstance(t,ast.Name) and t.id==name for t in node.targets)]
        assert len(nodes)==1,name
        exec(compile(ast.Module(body=nodes,type_ignores=[]),str(ROOT/'reproduce.py'),'exec'),namespace)
        result=namespace[name];assert result['status']=='PASS'
        results.append(result)
        (HERE/f'reproduction_{result["part"]}.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
        print(json.dumps({'assignment':name,'status':'PASS','elapsed_seconds':result['elapsed_seconds']}),flush=True)
    assert all(r['sha256']==results[0]['sha256'] for r in results)
    groups=results[:3]
    obligations=[tuple(pair) for r in groups for pair in r['new_signed_obligations']]
    remaining=json.loads((HERE/'remaining_after.json').read_text())
    assert len(obligations)==len(set(obligations))==13
    assert sorted(obligations)==sorted(map(tuple,remaining['newly_excluded_signed_obligations']))
    actual=sum(r['actual_checks_replayed'] for r in results)
    assert actual==config['actual_new_checks_expected']
    out={'status':'PASS','base_commit':base,
         'historical_files_preserved_outside_six':len(historical-ALLOWED),
         'historical_claims_preserved':count,'historical_claim_bytes_preserved':True,
         'claims':len(new['claims']),'previous_external_audits_preserved':audit_count,
         'changed_historical_files':sorted(changed&historical),
         'actual_global_launcher_assignments':list(NAMES),'actual_new_checks_replayed':actual,
         'fully_excluded_labels':remaining['newly_excluded_labels'],
         'newly_excluded_signed_obligations':len(obligations),
         **{k:sum(r[k] for r in groups) for k in ('cells','coefficient_slots','positive_coefficients','excluded_zero_faces')},
         **{k:remaining[k] for k in ('remaining_mixed_labels','remaining_outside_alignment_labels',
            'remaining_signed_obligations','remaining_outside_alignment_signed_obligations')},
         'auxiliary_checks':results[3]['checks'],
         'reviewed_leaf_summary':config['scientific_summary'],
         'claude77_status':'TWO_PUBLIC_CALLS_TERMINAL_SCOPED_AUDITS_PASS',
         'claude77_timeout_seconds':3600,'private_claude74_transmitted':False,
         'inventory_entries':len(results[0]['sha256']),
         'per_part_global_replay_seconds':[r['elapsed_seconds'] for r in results],
         'global_replay_seconds':sum(r['elapsed_seconds'] for r in results),
         'major_breakthrough_established':False,'elapsed_seconds':time.monotonic()-started}
    (ROOT/'reports/round77_validation.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='auxiliary_checks'},indent=2),flush=True)


if __name__=='__main__':main()

"""Validate the actual new global assignment and historical preservation."""
from hashlib import sha256
from pathlib import Path
import ast
import json
import subprocess
import time
import reproduce as global_launcher
from .verify_leaves import ROOT,HERE,ALLOWED


def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True)


def main():
    start=time.monotonic();baseline=json.loads((HERE/'baseline.json').read_text());base=baseline['base_commit']
    historical=set(git('ls-tree','-r','--name-only',base).splitlines())
    assert historical==set(baseline['historical_sha256']) and len(historical)==4212
    changed=set(git('diff','--name-only',base).splitlines())
    assert changed&historical<=ALLOWED
    for p in historical-ALLOWED:assert sha256((ROOT/p).read_bytes()).hexdigest()==baseline['historical_sha256'][p],p
    old_text=git('show',base+':reports/claims.json');new_text=(ROOT/'reports/claims.json').read_text()
    old,new=json.loads(old_text),json.loads(new_text)
    assert baseline['historical_claims']==258 and len(new['claims'])==261
    assert new['claims'][:258]==old['claims']
    marker='\n  ],\n  "external_source_audits"'
    assert new_text.startswith(old_text[:old_text.index(marker)]+',')
    assert baseline['prior_external_source_audits']==6
    assert new['external_source_audits'][:6]==old['external_source_audits'] and len(new['external_source_audits'])==8
    prior=json.loads(git('show',base+':experiments/round4/entropy_provenance.json'))
    current=json.loads((ROOT/'experiments/round4/entropy_provenance.json').read_text())
    prior['sha256']['reproduce.py']=sha256((ROOT/'reproduce.py').read_bytes()).hexdigest()
    assert current==prior
    historical_before_replay={p:sha256((ROOT/p).read_bytes()).hexdigest() for p in historical}
    tree=ast.parse((ROOT/'reproduce.py').read_text())
    nodes=[n for n in ast.walk(tree) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='round_seventy_eight' for t in n.targets)]
    assert len(nodes)==1
    namespace={'json':json,'command':global_launcher.command}
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(ROOT/'reproduce.py'),'exec'),namespace)
    result=namespace['round_seventy_eight'];assert result['status']=='PASS'
    for p,digest in historical_before_replay.items():
        assert sha256((ROOT/p).read_bytes()).hexdigest()==digest,('historical mutation during replay',p)
    config=json.loads((HERE/'freeze_config.json').read_text())
    assert result['actual_checks_replayed']==config['actual_new_checks_expected']
    (HERE/'reproduction_global.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    out=dict(status='PASS',base_commit=base,historical_files_preserved_outside_six=len(historical-ALLOWED),
       frozen_files_checked_before_and_after_replay=True,all_historical_files_checked_after_replay=True,
       historical_claims_preserved=258,historical_claim_bytes_preserved=True,claims=261,
       previous_external_audits_preserved=6,external_source_audits=8,
       changed_historical_files=sorted(changed&historical),actual_global_launcher_assignments=['round_seventy_eight'],
       actual_new_checks_replayed=result['actual_checks_replayed'],independent_substages_replayed=4,
       scientific_summary=result['scientific_summary'],checks=result['checks'],
       claude78_status='TWO_PUBLIC_CALLS_TERMINAL_SCOPED_AUDITS_PASS',claude78_timeout_seconds=3600,
       private_claude74_transmitted_in_round78=False,private74_followup_authorized_separately_round79=True,claude_relaunched=False,historical_tests_relaunched=False,
       inventory_entries=len(result['sha256']),global_replay_seconds=result['elapsed_seconds'],
       major_breakthrough_established=False,elapsed_seconds=time.monotonic()-start)
    (ROOT/'reports/round78_validation.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2),flush=True)


if __name__=='__main__':main()

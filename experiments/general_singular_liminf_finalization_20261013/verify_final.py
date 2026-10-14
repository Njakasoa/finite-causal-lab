#!/usr/bin/env python3
"""Check the full local G036 milestone and all inherited evidence without rebuilding."""
from pathlib import Path
import hashlib
import json
import subprocess
HERE=Path(__file__).resolve().parent;REPO=HERE.parents[1]
read=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
lot=REPO/'experiments/lean_general_singular_liminf_20261013'
base=read(lot/'baseline.json')
math=REPO/'experiments/lean_global_20261012/validation_036/verification.json';r=read(math)
mc=REPO/'experiments/manuscript_general_singular_liminf_sync_20261013/verification.json';m=read(mc)
assert r['status']=='PASS_LEAN_GENERAL_SINGULAR_IG_LIMINF'
assert m['status']=='PASS_WSL_MANUSCRIPT_V0_12_GENERAL_SINGULAR_LIMINF_SYNC'
assert m['lean_validation_sha256']==sha(math)
assert sha(REPO/base['previous_validation'])==base['previous_validation_sha256']
assert sha(REPO/base['previous_final_integrity'])==base['previous_final_integrity_sha256']
for p,h in r['source_sha256'].items():
 assert sha(REPO/p)==h and sha(math.parent/'sources'/p)==h,p
for module,d in r['builds'].items():
 rel=module.replace('.','/')+'.olean'
 assert d['returncode']==0
 assert sha(REPO/'formal/degree_six/.lake/build/lib/lean'/rel)==d['olean_sha256'],module
 assert sha(math.parent/'compiled'/rel)==d['olean_sha256'],module
 log=math.parent/(module.replace('.','_')+'.log')
 assert sha(log)==d['log_sha256'] and 'warning:' not in log.read_text() and 'error:' not in log.read_text(),module
assert len(r['builds'])==395 and r['audited_declarations']==2538
assert r['new_audited_declarations']==82 and r['freshly_recompiled_modules']==14
assert all(set(a)<= {'propext','Classical.choice','Quot.sound'} for a in r['axiom_audit'].values())
exceptions={'AGENTS.md','README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md','manuscripts/degree_six/README.md','reports/claims.json'}
protected={p:h for p,h in read(REPO/'experiments/lean_global_20261012/baseline_sha256.json')['files'].items() if p not in exceptions}
assert len(protected)==4976
for p,h in protected.items():assert sha(REPO/p)==h,p
for p,h in base['preserved_manuscript_artifacts'].items():assert sha(REPO/p)==h,p
for key in ['artifacts_sha256','frozen_previous_manuscript_artifacts_sha256','frozen_previous_verification_artifacts_sha256','frozen_v0_10_verification_artifacts_sha256']:
 for p,h in m[key].items():assert sha(REPO/p)==h,p
oldfinal=read(REPO/base['previous_final_integrity'])
for key in ['independent_reviews_sha256','abstract_consultation_sha256']:
 for p,h in oldfinal[key].items():assert sha(REPO/p)==h,p
registry=read(REPO/'reports/claims.json');prior=read(lot/'registry_before.json')
assert len(registry['claims'])==262 and len(registry['formal_verifications'])==38
changed=[a['id'] for a,b in zip(prior['claims'],registry['claims']) if a!=b]
assert changed==['FCL-075']
assert registry['formal_verifications'][:-1]==prior['formal_verifications']
assert registry['manuscript_drafts'][:-1]==prior['manuscript_drafts']
assert registry['manuscript_outputs'][:-1]==prior['manuscript_outputs']
assert registry['formal_verifications'][-1]['verification_sha256']==sha(math)
assert registry['manuscript_drafts'][-1]==m['registry_draft']
assert registry['manuscript_outputs'][-1]==m['registry_output']
assert registry['external_source_audits']==prior['external_source_audits']
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=REPO,text=True).strip()==base['base_commit']
scope=r['general_singular_ig_liminf_scope']
assert scope['gh_exact_raccord_completed'] and not scope['full_singular_limit']
assert not scope['fcl073_full_claim_closed'] and not scope['fcl075_full_claim_closed']
assert not r['goal_complete'] and not m['goal_complete']
checkpoint=read(HERE/'goal_checkpoint.json')
assert checkpoint['observed']['goal']['status']=='active' and checkpoint['goal_complete'] is False
final_status=checkpoint['final_observed']['goal']['status']
assert final_status=='blocked'
incident=read(HERE/'goal_runtime_incident.json')
assert incident['scientific_blocker_identified'] is False
assert incident['root_called_update_goal'] is False
assert incident['failed_turn']['completedAt']==checkpoint['final_observed']['goal']['updatedAt']
reviews=[HERE/'math_independent_review.md',HERE/'manuscript_independent_review.md']
assert all(p.exists() for p in reviews)
result={
 'status':'PASS_GENERAL_SINGULAR_IG_LIMINF_FINALIZATION',
 'math_validation_sha256':sha(math),'manuscript_validation_sha256':sha(mc),
 'frozen_inputs_preserved':len(r['source_sha256']),'compiled_modules_preserved':len(r['builds']),
 'protected_historical_files_preserved':len(protected),'old_manuscript_artifacts_preserved':20,
 'old_manuscript_verification_artifacts_preserved':len(m['frozen_previous_verification_artifacts_sha256']),
 'new_manuscript_artifacts_verified':len(m['artifacts_sha256']),
 'registry_claims':262,'registry_formal_verifications':38,'registry_sha256':sha(REPO/'reports/claims.json'),
 'source_sha256':m['registry_draft']['source_sha256'],'pdf_sha256':m['registry_output']['sha256'],
 'independent_reviews_sha256':{str(p.relative_to(REPO)):sha(p) for p in reviews},
 'abstract_consultation_sha256':oldfinal['abstract_consultation_sha256'],
 'private_source_files_transmitted_in_consultation':0,'base_commit':base['base_commit'],
 'goal_status':final_status,'goal_runtime_incident_sha256':sha(HERE/'goal_runtime_incident.json'),
 'scientific_blocker_identified':False,'goal_complete':False,'fcl073_full_claim_closed':False,'fcl075_full_claim_closed':False,
 'external_publication':False,'novelty_established':False}
path=HERE/'final_integrity.json';assert not path.exists(),'Final integrity report is immutable'
path.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':result['status'],'sha256':sha(path),'modules':len(r['builds']),'goal_complete':False}))

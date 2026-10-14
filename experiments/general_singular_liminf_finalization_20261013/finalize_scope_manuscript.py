#!/usr/bin/env python3
"""Integrate the additive 0.13 hypothesis clarification, preserving accepted 0.12."""
from pathlib import Path
import hashlib,json
HERE=Path(__file__).resolve().parent;REPO=HERE.parents[1]
read=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
prior_path=HERE/'final_integrity.json';prior=read(prior_path)
assert sha(prior_path)=='de532ca5c4815d82ab45639920bd7d08b975f98c6d22c83d29eb38d31b88607a'
math=REPO/'experiments/lean_global_20261012/validation_036/verification.json'
assert sha(math)==prior['math_validation_sha256']
previous=REPO/'experiments/manuscript_general_singular_liminf_sync_20261013/verification.json';old=read(previous)
assert sha(previous)==prior['manuscript_validation_sha256']
mc=REPO/'experiments/manuscript_general_singular_liminf_scope_sync_20261013/verification.json';m=read(mc)
assert m['status']=='PASS_WSL_MANUSCRIPT_V0_13_GENERAL_SINGULAR_HYPOTHESES_SYNC'
assert m['lean_validation_sha256']==sha(math) and m['goal_complete'] is False
for key in ['artifacts_sha256','frozen_previous_manuscript_artifacts_sha256','frozen_previous_verification_artifacts_sha256','frozen_v0_11_verification_artifacts_sha256','frozen_v0_10_verification_artifacts_sha256']:
 for rel,h in m[key].items():assert sha(REPO/rel)==h,rel
assert len(m['frozen_previous_manuscript_artifacts_sha256'])==22
assert len(m['frozen_previous_verification_artifacts_sha256'])==35
assert len(m['audited_lean_identifiers'])==114
assert m['all_14_mathematical_statements_and_13_proofs_preserved']
assert m['all_15_bibliographic_entries_preserved']
review=HERE/'manuscript_v013_independent_review.md'
assert review.exists() and sha(mc) in review.read_text()
p=REPO/'reports/claims.json';assert sha(p)==prior['registry_sha256'];before=read(p);data=read(p)
assert before['manuscript_drafts'][-1]==old['registry_draft'] and before['manuscript_outputs'][-1]==old['registry_output']
assert not any(d['version']=='0.13-local' for d in data['manuscript_drafts'])
data['manuscript_drafts'].append(m['registry_draft']);data['manuscript_outputs'].append(m['registry_output'])
assert data['claims']==before['claims'] and data['formal_verifications']==before['formal_verifications']
assert data['external_source_audits']==before['external_source_audits']
p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
needle='manuscrit0.12-local et PDF WSL de 31 pages synchronisés avec G036, 114 identifiants Lean audités, 14 énoncés, 13 preuves et 15 références antérieurs préservés.'
replacement=f"manuscrit0.13-local et PDF WSL de {m['pages']} pages synchronisés avec G036, 114 identifiants Lean audités, 14 énoncés, 13 preuves et 15 références antérieurs préservés. La version0.12 reste intacte ; 0.13 explicite q→∞ et les paramètres scalaires généraux."
for name in ['README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md']:
 path=REPO/name;s=path.read_text();assert s.count(needle)==1,name;path.write_text(s.replace(needle,replacement,1))
path=REPO/'manuscripts/degree_six/README.md';s=path.read_text();end=s.index('\n')+1
heading='## Version 0.13-local — hypothèses explicites, 13 octobre 2026'
assert heading not in s
note=f'''{heading}

[Source 0.13](main_v0_13.tex) et [PDF WSL](main_v0_13.pdf), {m['pages']} pages. Précisions documentaires : q→∞ explicite dans G036, paramètres généraux p, β, g et V définis avant c=g/V. Aucun théorème ni résultat Lean modifié. Les 22 fichiers manuscrits antérieurs, dont la version0.12 certifiée, restent intacts. Même frontière395modules/2538déclarations G036,114identifiants Lean,14énoncés/13preuves/15références. Certificat : `experiments/manuscript_general_singular_liminf_scope_sync_20261013/verification.json`. Tout local, non soumis ; limite complète FCL-075 et pont causal général ouverts.

'''
path.write_text(s[:end]+'\n'+note+s[end:])
r=read(math)
for rel,h in r['source_sha256'].items():assert sha(REPO/rel)==h,rel
assert len(data['claims'])==262 and len(data['formal_verifications'])==38
result={
 'status':'PASS_G036_AND_MANUSCRIPT_V0_13_HYPOTHESES_FINALIZATION',
 'previous_g036_final_integrity_sha256':sha(prior_path),
 'math_validation_sha256':sha(math),'manuscript_validation_sha256':sha(mc),
 'previous_manuscript_validation_sha256':sha(previous),
 'frozen_inputs_preserved':len(r['source_sha256']),'compiled_modules_preserved':len(r['builds']),
 'audited_declarations':r['audited_declarations'],'old_manuscript_artifacts_preserved':22,
 'old_v012_verification_artifacts_preserved':35,'new_manuscript_artifacts_verified':len(m['artifacts_sha256']),
 'registry_claims':262,'registry_formal_verifications':38,'registry_sha256':sha(p),
 'source_sha256':m['registry_draft']['source_sha256'],'pdf_sha256':m['registry_output']['sha256'],
 'manuscript_independent_review_sha256':sha(review),
 'goal_status':prior['goal_status'],'scientific_blocker_identified':False,'goal_complete':False,
 'fcl073_full_claim_closed':False,'fcl075_full_claim_closed':False,
 'novelty_established':False,'external_publication':False}
result_path=HERE/'manuscript_scope_final_integrity.json';assert not result_path.exists()
result_path.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':result['status'],'pages':m['pages'],'sha256':sha(result_path),'goal_complete':False}))

#!/usr/bin/env python3
"""Register the locally compiled 0.12 manuscript and preserve all previous entries."""
from pathlib import Path
import hashlib
import json
HERE=Path(__file__).resolve().parent;REPO=HERE.parents[1]
read=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
p=REPO/'reports/claims.json';before=read(p);data=read(p)
math=REPO/'experiments/lean_global_20261012/validation_036/verification.json'
mc=REPO/'experiments/manuscript_general_singular_liminf_sync_20261013/verification.json'
r=read(mc);g=read(math)
assert r['status']=='PASS_WSL_MANUSCRIPT_V0_12_GENERAL_SINGULAR_LIMINF_SYNC'
assert r['lean_validation_sha256']==sha(math) and g['goal_complete'] is False
assert len(data['formal_verifications'])==38 and len(data['claims'])==262
assert not any(d['version']=='0.12-local' for d in data['manuscript_drafts'])
for rel,h in r['artifacts_sha256'].items(): assert sha(REPO/rel)==h,rel
for key in ['frozen_previous_manuscript_artifacts_sha256','frozen_previous_verification_artifacts_sha256','frozen_v0_10_verification_artifacts_sha256']:
 for rel,h in r[key].items(): assert sha(REPO/rel)==h,rel
assert len(r['audited_lean_identifiers'])==114
assert r['all_14_mathematical_statements_and_13_proofs_preserved']
assert r['all_15_bibliographic_entries_preserved']
data['manuscript_drafts'].append(r['registry_draft']);data['manuscript_outputs'].append(r['registry_output'])
assert data['claims']==before['claims'] and data['formal_verifications']==before['formal_verifications']
p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
old='Les 20 artefacts manuscrits0.2–0.11 sont préservés ; synchronisation0.12 en cours.'
new=f"Les 20 artefacts manuscrits0.2–0.11 sont préservés ; manuscrit0.12-local et PDF WSL de {r['pages']} pages synchronisés avec G036, 114 identifiants Lean audités, 14 énoncés, 13 preuves et 15 références antérieurs préservés."
for name in ['README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md']:
 path=REPO/name;s=path.read_text();assert s.count(old)==1,name;path.write_text(s.replace(old,new,1))
path=REPO/'manuscripts/degree_six/README.md';s=path.read_text();end=s.index('\n')+1
heading='## Version 0.12-local — noyau IG singulier, 13 octobre 2026'
assert heading not in s
note=f'''{heading}

[Source 0.12](main_v0_12.tex) et [PDF WSL] (main_v0_12.pdf), {r['pages']} pages, synchronisent G036 : vrai test normalisé, énergie étendue, borne de clusters et divergence à énergie infinie, avec raccord GH exact sous orientation fixée et convergences explicites. L’extraction globale, la borne supérieure, la limite entière complète et le pont causal restent ouverts. Les 20 artefacts antérieurs, 14 énoncés, 13 preuves et 15 références sont préservés ; 114 identifiants Lean audités. Certificat : `experiments/manuscript_general_singular_liminf_sync_20261013/verification.json`. Tout local, non soumis.

'''.replace('[PDF WSL] (','[PDF WSL](')
path.write_text(s[:end]+'\n'+note+s[end:])
(HERE/'manuscript_integration.json').write_text(json.dumps({
 'status':'PASS_G036_LOCAL_MANUSCRIPT_INTEGRATION','verification_sha256':sha(mc),
 'source_sha256':r['registry_draft']['source_sha256'],'pdf_sha256':r['registry_output']['sha256'],
 'pages':r['pages'],'registry_after_sha256':sha(p),'goal_complete':False},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'PASS_G036_LOCAL_MANUSCRIPT_INTEGRATION','pages':r['pages'],'goal_complete':False}))

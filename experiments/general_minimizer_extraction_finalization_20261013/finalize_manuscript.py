#!/usr/bin/env python3
"""Register the locally checked 0.14 manuscript without changing prior entries."""
from pathlib import Path
import hashlib,json
HERE=Path(__file__).resolve().parent;REPO=HERE.parents[1]
read=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
write=lambda p,d:p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
p=REPO/'reports/claims.json';before=read(p);data=read(p)
math=REPO/'experiments/lean_global_20261012/validation_037/verification.json'
mc=REPO/'experiments/manuscript_general_minimizer_extraction_sync_20261013/verification.json'
r=read(mc);g=read(math)
assert r['status']=='PASS_WSL_MANUSCRIPT_V0_14_GENERAL_MINIMIZER_LIMINF_SYNC'
assert r['lean_validation_sha256']==sha(math) and g['goal_complete'] is False
assert len(data['formal_verifications'])==39 and len(data['claims'])==262
assert not any(d['version']=='0.14-local' for d in data['manuscript_drafts'])
for key in ['artifacts_sha256','frozen_previous_manuscript_artifacts_sha256',
 'frozen_previous_verification_artifacts_sha256','frozen_v0_12_verification_artifacts_sha256',
 'frozen_v0_11_verification_artifacts_sha256','frozen_v0_10_verification_artifacts_sha256']:
 for rel,h in r[key].items():assert sha(REPO/rel)==h,rel
assert len(r['audited_lean_identifiers'])==124
assert r['all_14_mathematical_statements_and_13_proofs_preserved']
assert r['all_15_bibliographic_entries_preserved'] and r['all_114_previous_lean_identifiers_preserved']
assert (HERE/'manuscript_independent_review.md').exists()
data['manuscript_drafts'].append(r['registry_draft']);data['manuscript_outputs'].append(r['registry_output'])
assert data['claims']==before['claims'] and data['formal_verifications']==before['formal_verifications']
for k in before:
 if k not in {'manuscript_drafts','manuscript_outputs'}:assert data[k]==before[k],k
old='Les 24 fichiers manuscrits 0.2–0.13 et 110 artefacts de vérification antérieurs sont préservés ; synchronisation 0.14 en cours.'
new=f"Les 24 fichiers manuscrits 0.2–0.13 et 110 artefacts de vérification antérieurs sont préservés ; manuscrit 0.14-local et PDF WSL de {r['pages']} pages synchronisés avec G037, 124 identifiants Lean audités, 14 énoncés, 13 preuves et 15 références antérieurs préservés."
paths=[REPO/name for name in ['README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md']]
for path in paths:assert path.read_text().count(old)==1,path
path=REPO/'manuscripts/degree_six/README.md';s=path.read_text();end=s.index('\n')+1
heading='## Version 0.14-local — extraction et liminf par classe, 13 octobre 2026'
assert heading not in s
note=f"""{heading}

[Source 0.14](main_v0_14.tex) et [PDF WSL](main_v0_14.pdf), {r['pages']} pages, synchronisent G037 : extraction des vrais minimiseurs, famille uniforme choisie avant toutes les classes, graines naturelles effectives, minimum variationnel de classe fini et atteint, puis minoration du vrai liminf. Une graine structurée n’est pas nécessairement optimale. Limsup, récupération, limite entière complète, période suffisante pour l’égalité et pont causal général restent ouverts. Les 24 fichiers antérieurs, 14 énoncés, 13 preuves et 15 références sont préservés ; 124 identifiants Lean audités. Certificat : `experiments/manuscript_general_minimizer_extraction_sync_20261013/verification.json`. Tout local, non soumis.

"""
write(p,data)
for path2 in paths:path2.write_text(path2.read_text().replace(old,new,1))
path.write_text(s[:end]+'\n'+note+s[end:])
write(HERE/'manuscript_integration.json',{
 'status':'PASS_G037_LOCAL_MANUSCRIPT_INTEGRATION','verification_sha256':sha(mc),
 'source_sha256':r['registry_draft']['source_sha256'],'pdf_sha256':r['registry_output']['sha256'],
 'pages':r['pages'],'registry_after_sha256':sha(p),'goal_complete':False})
print(json.dumps({'status':'PASS_G037_LOCAL_MANUSCRIPT_INTEGRATION','pages':r['pages'],'goal_complete':False}))

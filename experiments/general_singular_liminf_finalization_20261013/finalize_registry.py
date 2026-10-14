#!/usr/bin/env python3
"""Promote only the audited conditional singular IG scope; keep the full goal open."""
from pathlib import Path
import hashlib
import json

HERE=Path(__file__).resolve().parent
REPO=HERE.parents[1]
read=lambda p:json.loads(p.read_text())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
write=lambda p,d:p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
lot=REPO/'experiments/lean_general_singular_liminf_20261013'
path=REPO/'reports/claims.json'
prior=lot/'registry_before.json'
assert path.read_bytes()==prior.read_bytes()
before=read(prior); data=read(path)
certificate=REPO/'experiments/lean_global_20261012/validation_036/verification.json'
r=read(certificate)
assert r['status']=='PASS_LEAN_GENERAL_SINGULAR_IG_LIMINF'
assert r['preserved_compiled_modules']==381 and r['previous_milestone_inputs_preserved']==695
assert r['goal_complete'] is False
scope=r['general_singular_ig_liminf_scope']
assert scope['gh_exact_raccord_completed'] is True
assert scope['fcl073_full_claim_closed'] is False and scope['fcl075_full_claim_closed'] is False
assert scope['full_singular_limit'] is False and scope['finite_energy_upper_bound'] is False
assert len(before['claims'])==262 and len(before['formal_verifications'])==37
entry_id='LEAN-GENERAL-SINGULAR-IG-LIMINF-20261013'
assert not any(d['id']==entry_id for d in data['formal_verifications'])
for p,h in r['source_sha256'].items(): assert sha(REPO/p)==h,p
for c in data['claims']:
 if c['id']=='FCL-075':
  c['status']=[s for s in c['status'] if s!='transport des groupes hauts indépendants, caractérisation des graines par profil/classe, énergie singulière, régularisation, deux bornes et vraie limite complète du minimum et conséquences opérationnelles restent ouverts ; FCL-075 intégral non clos']+[
   'G036 : vrai test d’amplitude centré et normalisé, reste cubique et correction q⁴ du normaliseur compilés ; énergie IG EReal incluant +∞, changement bijectif de coordonnées et minoration de tout cluster fini par cette énergie, sans connexité ni cellules strictement positives',
   'G036 : pour une orientation high fixée le long du filtre mais indépendante entre modes, sous structure naturelle GH éventuelle et convergences explicites A/q→B et profil→δ, évaluation=λ, résidu qR→−scalarRootSlope·δ/m, contraintes IG de B et centrage de δ dérivés ; Φ≤L pour tout cluster fini du vrai gap q³(norm−λ), et Φ=+∞ force la divergence',
   'restent ouverts : extraction depuis tous les minimiseurs à orientation variable, liminf global par classe, transport des incréments et graines de tous les profils/classes, densité et régularisation rationnelles, limsup, finitude/atteinte du minimum énergétique, vraie limite complète et conséquences D6/générales/opérationnelles ; FCL-075 intégral non clos']
  c['evidence']+=[
   'formal/degree_six/DegreeSix/GeneralTensorAmplitudeNormalization.lean',
   'formal/degree_six/DegreeSix/GeneralTensorAmplitudeNormalizedLimit.lean',
   'formal/degree_six/DegreeSix/GeneralTensorAmplitudeEnergy.lean',
   'formal/degree_six/DegreeSix/GeneralTensorIGEnergyCoordinates.lean',
   'formal/degree_six/DegreeSix/GeneralTensorGHAmplitudeBridge.lean',
   'formal/degree_six/DegreeSix/GeneralTensorGHLimitTensorData.lean',
   'formal/degree_six/DegreeSix/GeneralTensorGHLimitLayerData.lean',
   'formal/degree_six/DegreeSix/GeneralTensorSingularIGLiminf.lean',
   'formal/degree_six/DegreeSix/GeneralTensorGHSingularIGLiminf.lean',
   'experiments/lean_general_singular_liminf_20261013/gh_singular_ig_liminf_scope.md',
   str(certificate.relative_to(REPO))]
data['audit_date']='2026-10-13'
data['note']=data['note'].replace('37 jalons formels (dernier G035)','38 jalons formels (dernier G036)')
data['formal_verifications'].append({
 'id':entry_id,'date':'2026-10-13','status':r['status'],'language':'Lean 4','lean':r['lean'],
 'mathlib_commit':r['dependencies']['mathlib'],'base_commit':r['base_commit'],
 'verification':str(certificate.relative_to(REPO)),'verification_sha256':sha(certificate),
 'compiled_modules':len(r['builds']),'audited_declarations':r['audited_declarations'],
 'new_audited_declarations':r['new_audited_declarations'],
 'freshly_recompiled_modules':r['freshly_recompiled_modules'],
 'preserved_compiled_modules':381,'previous_milestone_inputs_preserved':695,
 'frozen_inputs':len(r['source_sha256']),'generation_checks':len(r['generation']),
 'elapsed_seconds':r['elapsed_seconds'],'scope':scope,
 'development_attempts':r['development_attempts'],
 'conditional_gh_cluster_lower_bound_closed':True,'finite_energy_upper_bound':False,
 'fcl073_full_claim_closed':False,'fcl075_full_claim_closed':False,
 'goal_complete':False,'novelty_established':False,'external_publication':False})
changed=[a['id'] for a,b in zip(before['claims'],data['claims']) if a!=b]
assert changed==['FCL-075']
assert len(data['claims'])==262 and len(data['formal_verifications'])==38
assert data['formal_verifications'][:-1]==before['formal_verifications']
for k in before:
 if k not in {'audit_date','note','claims','formal_verifications'}: assert before[k]==data[k],k
write(path,data)
write(HERE/'registry_integration.json',{
 'status':'PASS_G036_PARTIAL_SCOPE_INTEGRATION','changed_claims':changed,
 'claims':262,'formal_verifications':38,'registry_before_sha256':sha(prior),
 'registry_after_sha256':sha(path),'verification_sha256':sha(certificate),
 'goal_complete':False})
print(json.dumps({'status':'PASS_G036_PARTIAL_SCOPE_INTEGRATION','changed_claims':changed,
 'claims':262,'formal_verifications':38}))

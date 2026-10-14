#!/usr/bin/env python3
"""Promote only compiled extraction, attained class energy and lower limit."""
from pathlib import Path
import hashlib,json
HERE=Path(__file__).resolve().parent;REPO=HERE.parents[1]
read=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
write=lambda p,d:p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
lot=REPO/'experiments/lean_general_minimizer_extraction_20261013'
p=REPO/'reports/claims.json';prior=lot/'registry_before.json'
assert p.read_bytes()==prior.read_bytes();before=read(prior);data=read(p)
certificate=REPO/'experiments/lean_global_20261012/validation_037/verification.json';r=read(certificate)
assert r['status']=='PASS_LEAN_GENERAL_MINIMIZER_EXTRACTION_AND_CLASS_LOWER'
assert r['preserved_compiled_modules']==395 and r['previous_milestone_inputs_preserved']==735
assert len(r['builds'])==410 and r['audited_declarations']==2576 and r['new_audited_declarations']==38
assert r['goal_complete'] is False
assert (HERE/'math_independent_review.md').exists(), 'Independent read-only G037 audit required before registry integration'
scope=r['general_minimizer_extraction_scope'];assert scope['fcl073_full_claim_closed'] is False and scope['fcl075_full_claim_closed'] is False
assert len(before['claims'])==262 and len(before['formal_verifications'])==38
entry_id='LEAN-GENERAL-MINIMIZER-EXTRACTION-AND-CLASS-LOWER-20261013'
assert not any(d['id']==entry_id for d in data['formal_verifications'])
for rel,h in r['source_sha256'].items():assert sha(REPO/rel)==h,rel
for c in data['claims']:
 if c['id']=='FCL-075':
  old='restent ouverts : extraction depuis tous les minimiseurs à orientation variable, liminf global par classe, transport des incréments et graines de tous les profils/classes, densité et régularisation rationnelles, limsup, finitude/atteinte du minimum énergétique, vraie limite complète et conséquences D6/générales/opérationnelles ; FCL-075 intégral non clos'
  assert old in c['status'];c['status'].remove(old)
  c['status'] += [
   'G037 : depuis toute suite divergente de vrais minimiseurs, extraction réelle d’une orientation et d’un profil exactement constants, puis d’un tenseur limite IG faisable et d’un cluster fini du vrai gap, sans convergences ou graine postulées',
   'G037 : D uniforme choisi avant toutes les classes P>0,s<P ; profils de classe restreints aux couples high/δ possédant une vraie graine, candidat faisable d’énergie finie construit depuis les vrais minimiseurs de chaque rayon ; minimum énergétique EReal fini et atteint, sans positivité stricte ni connexité',
   'G037 : pour toute suite q_n→∞ restant finalement dans la classe, le minimum variationnel de cette famille uniforme de profils réellement ensemencés minore le liminf EReal exact du vrai écart q_n³(M_qn−λ_qn)',
   'restent ouverts : transport des incréments et récupération sur toute classe pour chaque profil ensemencé, densité/régularisation rationnelles, limsup et égalité de limite, période explicite suffisante pour cette égalité, positivité dans les classes obstructives, formule pseudo-inverse complète et correspondances D6/générales/opérationnelles ; FCL-075 intégral non clos']
  c['evidence'] += [
   'formal/degree_six/DegreeSix/GeneralTensorGHMinimizerExtraction.lean',
   'formal/degree_six/DegreeSix/GeneralTensorGHMinimizerUniformExtraction.lean',
   'formal/degree_six/DegreeSix/GeneralTensorIGVariationalCompactness.lean',
   'formal/degree_six/DegreeSix/GeneralTensorGHClassVariationalData.lean',
   'formal/degree_six/DegreeSix/GeneralTensorGHClassEnergyAttainment.lean',
   'formal/degree_six/DegreeSix/GeneralTensorGHClassSeedCluster.lean',
   'formal/degree_six/DegreeSix/GeneralTensorGHClassLiminf.lean',
   'formal/degree_six/DegreeSix/GeneralTensorGHClassVariationalLower.lean',
   'experiments/lean_general_minimizer_extraction_20261013/global_class_lower_scope.md',
   str(certificate.relative_to(REPO))]
data['audit_date']='2026-10-13'
data['note']=data['note'].replace('38 jalons formels (dernier G036)','39 jalons formels (dernier G037)')
data['formal_verifications'].append({
 'id':entry_id,'date':'2026-10-13','status':r['status'],'language':'Lean 4','lean':r['lean'],
 'mathlib_commit':r['dependencies']['mathlib'],'base_commit':r['base_commit'],
 'verification':str(certificate.relative_to(REPO)),'verification_sha256':sha(certificate),
 'compiled_modules':len(r['builds']),'audited_declarations':r['audited_declarations'],
 'new_audited_declarations':r['new_audited_declarations'],'freshly_recompiled_modules':r['freshly_recompiled_modules'],
 'preserved_compiled_modules':395,'previous_milestone_inputs_preserved':735,
 'frozen_inputs':len(r['source_sha256']),'generation_checks':len(r['generation']),
 'elapsed_seconds':r['elapsed_seconds'],'scope':scope,'development_attempts':r['development_attempts'],
 'actual_minimizer_cluster_extraction_closed':True,'attained_finite_seeded_class_energy_closed':True,
 'global_class_lower_limit_closed':True,'class_upper_limit_closed':False,
 'fcl073_full_claim_closed':False,'fcl075_full_claim_closed':False,'goal_complete':False,
 'novelty_established':False,'external_publication':False})
changed=[a['id'] for a,b in zip(before['claims'],data['claims']) if a!=b];assert changed==['FCL-075']
assert data['formal_verifications'][:-1]==before['formal_verifications']
for k in before:
 if k not in {'audit_date','note','claims','formal_verifications'}:assert before[k]==data[k],k
assert len(data['claims'])==262 and len(data['formal_verifications'])==39
write(p,data)
write(HERE/'registry_integration.json',{'status':'PASS_G037_PARTIAL_SCOPE_INTEGRATION','changed_claims':changed,
 'claims':262,'formal_verifications':39,'registry_before_sha256':sha(prior),'registry_after_sha256':sha(p),
 'verification_sha256':sha(certificate),'goal_complete':False})
print(json.dumps({'status':'PASS_G037_PARTIAL_SCOPE_INTEGRATION','changed_claims':changed,'claims':262,'formal_verifications':39}))

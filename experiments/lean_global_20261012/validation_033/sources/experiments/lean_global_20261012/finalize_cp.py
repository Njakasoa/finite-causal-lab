#!/usr/bin/env python3
"""Record audited general D6 CP equivalence, keeping the full goal open."""
from pathlib import Path
import hashlib
import json
SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
status = 'PASS_LEAN_D6_GENERAL_CP_EQUIVALENCE'
reports = [(p,json.loads(p.read_text())) for p in SESSION.glob('validation_*/verification.json')]
REPORT, report = sorted((p,r) for p,r in reports if r['status']==status)[-1]
assert len(report['builds'])==87 and report['audited_declarations']==583
assert report['new_audited_declarations']==22 and report['general_cp_iff_formalized']
assert not report['full_tensor_norm_asymptotic_formalized']
assert all(sha(REPO/p)==h for p,h in report['source_sha256'].items())
p=REPO/'reports/claims.json'
assert sha(p)==report['registry_before_sha256']
original=json.loads(p.read_text()); registry=json.loads(p.read_text())
assert len(registry['claims'])==262 and len(registry['formal_verifications'])==9
entry_id='LEAN-D6-GENERAL-CP-EQUIVALENCE-20261012'
entry={'id':entry_id,'status':status,'date':'2026-10-12','base_commit':report['base_commit'],
 'language':'Lean 4','lean':report['lean'],'mathlib_commit':report['dependencies']['mathlib'],
 'scope':'For all real D6 profiles and all natural q with q%45=7, the explicit CP degree '
         'conditions are equivalent to existence of an actual central integer plan. '
         'Finite assignments and binary three-mode schedules are constructed, including '
         'zero counts. The plans belong to the actual integer tensor domain. No large-q, '
         'positive-degree, canonical-profile, symmetry, or accessibility assumption. '
         'The full tensor gap limit, causal reduction, consequences and historical formal catchup remain open.',
 'modules':list(report['builds']),'audited_declarations':report['audited_declarations'],
 'new_audited_declarations':22,'allowed_logical_axioms':report['allowed_logical_axioms'],
 'new_axioms':False,'sorry':False,'native_decide':False,
 'remaining_obligations':report['remaining_obligations'],'novelty_established':False,
 'external_publication':False,'verification':str(REPORT.relative_to(REPO)),
 'verification_sha256':sha(REPORT),'source_manifest':report['source_sha256'],
 'elapsed_seconds':report['elapsed_seconds'],'general_cp_scope':report['general_cp_scope']}
entry.update({k:v for k,v in report.items() if k.endswith('_formalized')})
registry['formal_verifications'].append(entry)
report_rel=str(REPORT.relative_to(REPO))
title='Lean : équivalence CP pour tous les profils D6 — 12 octobre 2026'
brief=(
 '**Pour tout q naturel tel que q≡7mod45 et tout profil réel δ, les conditions CP '
 'explicites sont équivalentes à l’existence d’un véritable plan entier central '
 'réalisant δ.** La suffisance ne suppose ni grand q, ni profil canonique, ni '
 'degrés strictement positifs, ni symétrie. Les affectations finies et les '
 'calendriers à trois modes sont construits avec comptes nuls inclus. Les plans '
 'sont raccordés au vrai domaine tensoriel entier et au minimum M_q. Ce résultat '
 'porte sur la famille D6, sans assertion CP générale à tout format ou horizon.\n\n'
 f'Le [rejeu intégral]({report_rel}) passe en {report["elapsed_seconds"]:.3f}s : '
 '**87 modules, 583 déclarations auditées dont 22 nouveaux théorèmes**, sans '
 'avertissement, sorry ni nouvel axiome. Les 113 entrées du jalon précédent '
 'et les 4976 fichiers historiques protégés sont conservés. Le registre contient '
 'dix jalons formels et toujours 262 affirmations scientifiques.\n\n'
 '**Le point2 complet et le rattrapage intégral restent ouverts.** Prochaine '
 'étape : réparation entière des marges après arrondi pour tous les q≥7200, '
 'puis majorant uniforme en q⁻³, courbure, stabilité, Taylor, extraction et '
 'récupération. Le raccord causal et les conséquences restent à formaliser. '
 'Manuscrit/PDF inchangés, priorité historique non établie ; tout local, '
 'sans commit ni publication.\n')
updates={}
def prepend(path,text):
 old=path.read_text(); assert title not in old
 first,rest=old.split('\n',1)
 updates[path]=first+'\n\n## '+title+'\n\n'+text+'\n'+rest.lstrip('\n')
for name in ['README.md','STATE.md','RESEARCH_QUESTION.md']:
 prepend(REPO/name,brief)
prepend(REPO/'formal/degree_six/README.md',brief.replace('(experiments/','(../../experiments/'))
prepend(REPO/'reports/lab_status_20261012.md',brief.replace('(experiments/','(../experiments/')+
 '\nCe jalon ferme CP pour tous les profils de la famille D6. Les mentions '
 '« CP général ouvert » des checkpoints conservés ci-dessous sont historiques. '
 'La limite tensorielle complète reste ouverte.\n')
prepend(REPO/'manuscripts/degree_six/README.md',
 'Manuscrit0.2 et PDF WSL20pages inchangés. La suffisance CP est désormais '
 'compilée pour tous les profils de la famille D6 et toute la classe7mod45, '
 'avec nécessité déjà compilée et raccord aux tenseurs entiers. '
 f'[Rejeu intégral](../../{report_rel}) :87modules,583déclarations auditées. '
 'La limite tensorielle complète, le raccord causal, les conséquences et '
 'l’audit bibliographique restent à achever. Tout reste local.\n')
p=REPO/'formal/degree_six/FORMALIZATION_PLAN.md'; t=p.read_text()
old='| Construire CP pour tout profil satisfaisant les conditions | Ouvert ; la nécessité est compilée, la réalisation canonique est compilée, la suffisance générale reste à formaliser |'
assert old in t
t=t.replace(old,'| Construire CP pour tout profil satisfaisant les conditions | Compilé et audité : FiniteAssignment, BinarySchedule, IntegerSchedule, CentralIntegerConstruction, ProfileConstruction ; équivalence pour tout profil réel D6 et tout q%45=7, comptes nuls inclus, raccord aux vrais tenseurs entiers |')
t+='\nDernier jalon :'+REPORT.parent.name+' PASS,87modules,583déclarations auditées '+\
 'dont22nouveaux théorèmes. CP pour tous les profils D6 est clos. La construction '+\
 'entière préalable pour tous les q≥7200 et les estimations du point2 restent '+\
 'à formaliser ; prochain travail, arrondi et réparation des marges. Le raccord '+\
 'causal, les conséquences et le rattrapage historique restent ouverts.\n'
updates[p]=t
p=SESSION/'tensor_limit_obligations.md'; t=p.read_text()
t+='\n## CP de tous les profils D6 désormais compilé et audité\n\n'+\
 REPORT.parent.name+' passe :87modules,583déclarations dont22nouveaux théorèmes. '+\
 'La suffisance CP est construite sur toute la classe7mod45, sans hypothèse '+\
 'de grand q ou de positivité des degrés ; équivalence avec les conditions '+\
 'explicites et raccord aux vrais tenseurs entiers. Ce jalon ne prouve pas '+\
 'encore le majorant entier de l’étape4 sur tous les q≥7200. Étapes4à9 et '+\
 'rattrapage au-delà de D6 restent ouverts.\n'
updates[p]=t
attempts=[json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')
 if p.name.split('_DegreeSix_')[-1].split('.')[0] in {
 'FiniteAssignment','BinarySchedule','IntegerSchedule','CentralIntegerConstruction',
 'ProfileConstruction','CPConstructionAudit'}]
stats={'attempts':len(attempts),'failed_attempts':sum(a['returncode']!=0 for a in attempts),
 'maximum_seconds':max(a['elapsed_seconds'] for a in attempts)}
p=SESSION/'session.md'
updates[p]=p.read_text()+'\n## Jalon : équivalence CP de tous les profils D6\n\n'+\
 brief.replace('(experiments/','(../../experiments/')+\
 '\nConstruction : équivalences finies de fibres, choix du mode unique haut '+\
 'ou bas, raffinement en étiquettes individuelles, conversion en IntegerPlan, '+\
 'complément exact des premiers degrés. Toutes les hypothèses CP sont explicites ; '+\
 'la nécessité et la suffisance sont reliées. Les essais échoués sont conservés : '+\
 f'{stats["attempts"]}tentatives, dont{stats["failed_attempts"]}échecs ; '+\
 f'maximum{stats["maximum_seconds"]:.3f}s. Quinze générateurs et neuf dépendances '+\
 'figées vérifiés. Commande : `timeout 590s python3 -B experiments/lean_global_20261012/'+\
 'verify_cp.py > experiments/lean_global_20261012/cp_replay.log 2>&1`. '+\
 'Un processus Lean, deux threads, plafond540s par compilation. Les262affirmations '+\
 'scientifiques restent inchangées ; dixième jalon formel séparé. Objectif intégral '+\
 'actif, sans accès réseau, sous-agent, commit ou publication.\n'
baseline=json.loads((SESSION/'baseline_sha256.json').read_text())
allowed={'AGENTS.md','README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md',
 'manuscripts/degree_six/README.md','reports/claims.json'}
protected={p:h for p,h in baseline['files'].items() if p not in allowed}
assert all(sha(REPO/p)==h for p,h in protected.items())
registry_path=REPO/'reports/claims.json'
registry_path.write_text(json.dumps(registry,ensure_ascii=False,indent=2)+'\n')
for p,t in updates.items(): p.write_text(t)
actual=json.loads(registry_path.read_text())
for field in ['claims','external_source_audits','manuscript_drafts','manuscript_outputs']:
 assert actual[field]==original[field]
assert actual['formal_verifications'][:-1]==original['formal_verifications']
assert all(sha(REPO/p)==h for p,h in protected.items())
assert all(sha(REPO/p)==h for p,h in report['source_sha256'].items())
integrity={'status':status,'verification':report_rel,'formal_entry':entry_id,
 'historical_protected':len(protected),'historical_sources_unchanged':True,
 'previous_milestone_inputs_preserved':report['previous_milestone_inputs_preserved'],
 'registry_prior_entries_preserved':True,'development_attempts':stats,
 'general_cp_iff_formalized':True,'general_cp_scope':report['general_cp_scope'],
 'full_tensor_norm_asymptotic_formalized':False,'goal_complete':False,'no_commit':True,
 'registry_sha256':sha(registry_path),
 'source_sha256':{str(p.relative_to(REPO)):sha(p) for p in updates}}
(SESSION/'cp_final_integrity.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':status,'modules':len(report['builds']),
 'audited_declarations':report['audited_declarations'],'new_theorems':22,
 'formal_entries':len(actual['formal_verifications']),
 'elapsed_seconds':report['elapsed_seconds']},ensure_ascii=False))

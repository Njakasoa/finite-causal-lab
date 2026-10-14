#!/usr/bin/env python3
"""Record audited universal integer rounding; curvature and full goal stay open."""
from pathlib import Path
import hashlib
import json
SESSION=Path(__file__).resolve().parent
REPO=SESSION.parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
status='PASS_LEAN_UNIVERSAL_INTEGER_ROUNDING'
reports=[(p,json.loads(p.read_text())) for p in SESSION.glob('validation_*/verification.json')]
REPORT,r=sorted((p,r) for p,r in reports if r['status']==status)[-1]
assert len(r['builds'])==95 and r['audited_declarations']==629
assert r['new_audited_declarations']==46
assert r['universal_integer_rounding_all_q_ge_7200_formalized']
assert not r['integer_norm_gap_upper_q_minus_three_formalized']
assert not r['full_tensor_norm_asymptotic_formalized']
assert len(r['replay_batches'])==2 and all(b['elapsed_seconds']<590 for b in r['replay_batches'])
assert all(sha(REPO/p)==h for p,h in r['source_sha256'].items())
registry_path=REPO/'reports/claims.json'
assert sha(registry_path)==r['registry_before_sha256']
original=json.loads(registry_path.read_text());registry=json.loads(registry_path.read_text())
assert len(registry['claims'])==262 and len(registry['formal_verifications'])==10
entry_id='LEAN-UNIVERSAL-INTEGER-ROUNDING-20261012'
entry={'id':entry_id,'status':status,'date':'2026-10-12','base_commit':r['base_commit'],
 'language':'Lean 4','lean':r['lean'],'mathlib_commit':r['dependencies']['mathlib'],
 'scope':'For every natural q>=7200, construct an actual integer tensor of mass16q+10 '
         'with total margins q and q+1, central support, integral nonnegative layer cells '
         'at least q/7200 on every allowed cell, and errors below2880 for all4096 merged '
         'cells and all48 first-layer degrees. Natural floor arithmetic is universal, '
         'not a residue enumeration. Mixed schedules include zero residues and deficits. '
         'The q^-3 norm upper bound still requires curvature; full tensor gap limit, '
         'causal reduction, consequences and historical formal catchup remain open.',
 'modules':list(r['builds']),'audited_declarations':r['audited_declarations'],
 'new_audited_declarations':46,'allowed_logical_axioms':r['allowed_logical_axioms'],
 'new_axioms':False,'sorry':False,'native_decide':False,
 'remaining_obligations':r['remaining_obligations'],'novelty_established':False,
 'external_publication':False,'verification':str(REPORT.relative_to(REPO)),
 'verification_sha256':sha(REPORT),'source_manifest':r['source_sha256'],
 'elapsed_seconds':r['elapsed_seconds'],'replay_batches':r['replay_batches']}
entry.update({k:v for k,v in r.items() if k.endswith('_formalized')})
registry['formal_verifications'].append(entry)
rel=str(REPORT.relative_to(REPO))
title='Lean : construction entière uniforme après arrondi — 12 octobre 2026'
batches=' et '.join(f'{b["elapsed_seconds"]:.3f}s' for b in r['replay_batches'])
brief=(
 '**Pour tout q≥7200, un véritable tenseur entier de masse16q+10 est construit '
 'avec marges totales q/q+1 et support central.** Ses cellules de couche sont '
 'naturelles, non négatives et au moins q/7200 sur chaque cellule permise. '
 'L’erreur de chacune des4096cellules fusionnées au tenseur relaxé de référence '
 'et l’erreur de chacun des48degrés de première couche sont strictement '
 'inférieures à2880. Le constructeur couvre tous les q≥7200, sans restriction '
 'de congruence ni recherche bornée de résidus, avec restes et déficits nuls inclus.\n\n'
 f'Le [rejeu intégral]({rel}) valide **95modules,629déclarations auditées '
 f'dont46nouveaux théorèmes**, en deux lots bornés ({batches}). Les entrées '
 'et les objets compilés du premier lot sont contrôlés avant la reprise ; '
 'chaque module est effectivement recompilé. Aucun avertissement, sorry '
 'ou nouvel axiome. Les125entrées du jalon précédent et les4976fichiers '
 'historiques protégés sont conservés. Le registre contient onze jalons '
 'formels et toujours262affirmations scientifiques.\n\n'
 '**Le majorant de norme en q⁻³ n’est pas encore compilé.** Prochaine étape : '
 'courbure globale jusqu’au bord, puis gradient résiduel et majorant, avant '
 'stabilité, Taylor, extraction et récupération. Le point2 complet, le '
 'raccord causal, les conséquences et le rattrapage historique restent '
 'ouverts. Manuscrit/PDF inchangés, priorité historique non établie ; '
 'tout local, sans commit ni publication.\n')
updates={}
def prepend(path,text):
 old=path.read_text();assert title not in old
 first,rest=old.split('\n',1)
 updates[path]=first+'\n\n## '+title+'\n\n'+text+'\n'+rest.lstrip('\n')
for n in ['README.md','STATE.md','RESEARCH_QUESTION.md']:
 prepend(REPO/n,brief)
prepend(REPO/'formal/degree_six/README.md',brief.replace('(experiments/','(../../experiments/'))
prepend(REPO/'reports/lab_status_20261012.md',brief.replace('(experiments/','(../experiments/')+
 '\nCe jalon ferme la construction d’arrondi et ses erreurs uniformes. Il '
 'ne ferme pas encore la proposition complète de majoration de norme : '
 'la courbure doit être démontrée pour ces objets.\n')
prepend(REPO/'manuscripts/degree_six/README.md',
 'Manuscrit0.2 et PDF WSL20pages inchangés. La construction entière uniforme '
 'de la proposition de majoration est compilée sur tous les q≥7200, avec '
 'marges exactes, positivité centrale et erreurs<2880. La courbure et le '
 'majorant de norme en q⁻³ restent ouverts. '
 f'[Rejeu complet](../../{rel}) :95modules,629déclarations auditées, deux '
 'lots bornés. Raccord causal, conséquences et antériorité restent à achever ; tout local.\n')
p=REPO/'formal/degree_six/FORMALIZATION_PLAN.md';t=p.read_text()
old='| Majoration entière préalable uniforme | Ouvert |'
assert old in t
t=t.replace(old,
 '| Construction entière uniforme et erreurs de cellules/degrés | Compilé et audité : MixedBinarySchedule, VariableIntegerSchedule, UniformRoundingArithmetic, UniformFloorTensor, UniformResidualRepair, UniformReferenceRemainder, UniformRoundedTensor ; tout q≥7200, marges exactes, positivité q/7200, erreurs<2880 |\n'
 '| Majoration entière préalable uniforme de la norme en q⁻³ | Ouvert ; construction entière close, courbure et contrôle du gradient restent à formaliser |')
t+='\nDernier jalon :'+REPORT.parent.name+' PASS,95modules,629déclarations auditées '+\
 'dont46nouveaux théorèmes. Construction arrondie et réparée sur tous les '+\
 'q≥7200, comptes nuls inclus, close. Prochaine étape : courbure globale '+\
 'jusqu’au bord et gradient résiduel pour le majorant de norme en q⁻³. '+\
 'Point2 complet, raccord causal, conséquences et rattrapage historique ouverts.\n'
updates[p]=t
p=SESSION/'tensor_limit_obligations.md';t=p.read_text()
t+='\n## Construction entière uniforme désormais compilée et auditée\n\n'+\
 REPORT.parent.name+' passe :95modules,629déclarations dont46nouveaux théorèmes. '+\
 'La partie constructive de l’étape4 est close pour tous les q≥7200 : '+\
 'tenseur naturel de masse16q+10, support central, marges totales exactes, '+\
 'couches intégrales, positivité q/7200 et erreurs de cellules et degrés<2880. '+\
 'La courbure et le gradient doivent encore fermer le majorant de norme en '+\
 'q⁻³ ; étapes4à9 au sens complet et rattrapage historique restent ouverts.\n'
updates[p]=t
p=SESSION/'integer_upper_next_steps.md';t=p.read_text()
t=t.replace('Plan de travail, pas une preuve compilée.',
 'Plan historique ; la construction entière et ses erreurs sont désormais compilées\net auditées par '+REPORT.parent.name+'. La courbure et le majorant de norme restent ouverts.')
t+='\n## Frontière actuelle après le rejeu complet\n\n'+\
 'exists_uniform_rounded_tensor clôt universellement la construction et ses '+\
 'bornes de proximité et de positivité. Le choix des motifs est réalisé par '+\
 'splitHigh et deux calendriers binaires, puis un raffinement unique par '+\
 'étiquettes. La réparation est un véritable IntegerPlan à couches variables. '+\
 'Le majorant C0/q³, la courbure, le gradient, la stabilité et la suite du '+\
 'raccord restent ouverts. Les mentions de construction non compilée '+\
 'ci-dessus décrivent le plan antérieur conservé. CP D6 est déjà clos.\n'
updates[p]=t
mods={'MixedBinarySchedule','VariableIntegerSchedule','UniformRoundingArithmetic',
 'UniformFloorTensor','UniformResidualRepair','UniformReferenceRemainder',
 'UniformRoundedTensor','UniformRoundingAudit'}
attempts=[json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')
 if p.name.split('_DegreeSix_')[-1].split('.')[0] in mods]
stats={'attempts':len(attempts),'failed_attempts':sum(a['returncode']!=0 for a in attempts),
 'maximum_seconds':max(a['elapsed_seconds'] for a in attempts)}
p=SESSION/'session.md'
updates[p]=p.read_text()+'\n## Jalon : construction entière uniforme\n\n'+\
 brief.replace('(experiments/','(../../experiments/')+\
 '\nLes échecs d’élaboration et leurs sources sont archivés : '+\
 f'{stats["attempts"]}tentatives, dont{stats["failed_attempts"]}échecs ; '+\
 f'maximum{stats["maximum_seconds"]:.3f}s. Seize générateurs et neuf dépendances '+\
 'figées vérifiés. Rejeu en deux commandes `timeout 590s python3 -B '+\
 'experiments/lean_global_20261012/verify_rounding.py`, puis la même commande '+\
 'avec `--resume '+REPORT.parent.name+' '+r['phase1_sha256']+'`. '+\
 'Les60premiers modules sont recompilés dans le premier lot, les35derniers '+\
 'dans le second. La reprise exige l’empreinte du checkpoint, les mêmes '+\
 'sources et snapshots, dépendances, journaux et objets compilés du premier '+\
 'lot ; la validation finale contrôle aussi les objets des95modules. Un '+\
 'processus Lean et deux threads. Les262affirmations scientifiques et '+\
 'toutes les entrées antérieures restent inchangées ; onzième jalon formel '+\
 'séparé. Objectif intégral actif, sans réseau, sous-agent, commit ou publication.\n'
baseline=json.loads((SESSION/'baseline_sha256.json').read_text())
allowed={'AGENTS.md','README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md',
 'manuscripts/degree_six/README.md','reports/claims.json'}
protected={p:h for p,h in baseline['files'].items() if p not in allowed}
assert all(sha(REPO/p)==h for p,h in protected.items())
registry_path.write_text(json.dumps(registry,ensure_ascii=False,indent=2)+'\n')
for p,t in updates.items():p.write_text(t)
actual=json.loads(registry_path.read_text())
for f in ['claims','external_source_audits','manuscript_drafts','manuscript_outputs']:
 assert actual[f]==original[f]
assert actual['formal_verifications'][:-1]==original['formal_verifications']
assert all(sha(REPO/p)==h for p,h in protected.items())
assert all(sha(REPO/p)==h for p,h in r['source_sha256'].items())
integrity={'status':status,'verification':rel,'formal_entry':entry_id,
 'historical_protected':len(protected),'historical_sources_unchanged':True,
 'previous_milestone_inputs_preserved':r['previous_milestone_inputs_preserved'],
 'registry_prior_entries_preserved':True,'development_attempts':stats,
 'universal_integer_rounding_all_q_ge_7200_formalized':True,
 'integer_norm_gap_upper_q_minus_three_formalized':False,
 'full_tensor_norm_asymptotic_formalized':False,'goal_complete':False,'no_commit':True,
 'registry_sha256':sha(registry_path),'replay_batches':r['replay_batches'],
 'source_sha256':{str(p.relative_to(REPO)):sha(p) for p in updates}}
(SESSION/'rounding_final_integrity.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':status,'modules':len(r['builds']),'audited_declarations':r['audited_declarations'],
 'new_theorems':46,'formal_entries':len(actual['formal_verifications']),
 'replay_batches':r['replay_batches'],'elapsed_seconds':r['elapsed_seconds']},ensure_ascii=False))

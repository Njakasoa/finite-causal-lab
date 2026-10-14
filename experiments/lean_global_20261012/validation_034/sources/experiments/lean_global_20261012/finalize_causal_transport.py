#!/usr/bin/env python3
"""Register compiled controlled transport, attained original minimax and operational limits."""
from pathlib import Path
import hashlib
import json
import subprocess

SESSION=Path(__file__).resolve().parent
REPO=SESSION.parents[1]
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
STATUS='PASS_LEAN_ORIGINAL_D6_MINIMAX_CONTROLLED_TRANSPORT'
reports=[(p,json.loads(p.read_text())) for p in SESSION.glob('validation_*/verification.json')]
REPORT,r=sorted((p,v) for p,v in reports if v['status']==STATUS)[-1]
assert len(r['builds'])==233 and r['audited_declarations']==1252 and r['new_audited_declarations']==38
assert r['calendar_spectral_optimality_formalized']
assert r['calendar_spectral_attainment_singular_supports_formalized']
assert r['original_causal_minimax_spectral_lower_bound_formalized']
assert r['causal_operational_spectral_reduction_formalized']
assert r['operational_success_inverse_cube_limits_formalized']
assert all(b['elapsed_seconds']<590 for b in r['replay_batches'])
assert all(sha(REPO/p)==h for p,h in r['source_sha256'].items())
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=REPO,text=True).strip()==r['base_commit']
registry_path=REPO/'reports/claims.json'
assert sha(registry_path)==r['registry_before_sha256']
original=json.loads(registry_path.read_text())
assert original==json.loads((SESSION/'causal_transport_registry_before.json').read_text())
assert len(original['claims'])==262 and len(original['formal_verifications'])==24
entry_id='LEAN-ORIGINAL-D6-MINIMAX-20261013'
assert all(e['id']!=entry_id for e in original['formal_verifications'])
rel=str(REPORT.relative_to(REPO))
entry={'id':entry_id,'status':STATUS,'date':'2026-10-13','base_commit':r['base_commit'],
       'language':'Lean 4','lean':r['lean'],'mathlib_commit':r['dependencies']['mathlib'],
       'scope':r['transport_scope'],'modules':list(r['builds']),
       'audited_declarations':1252,'new_audited_declarations':38,
       'allowed_logical_axioms':r['allowed_logical_axioms'],
       'new_axioms':False,'sorry':False,'native_decide':False,
       'remaining_obligations':r['remaining_obligations'],'novelty_established':False,
       'external_publication':False,'verification':rel,'verification_sha256':sha(REPORT),
       'source_manifest':r['source_sha256'],'elapsed_seconds':r['elapsed_seconds'],
       'replay_batches':r['replay_batches'],'transport_scope':r['transport_scope']}
entry.update({k:v for k,v in r.items() if k.endswith('_formalized')})
registry=json.loads(registry_path.read_text())
registry['formal_verifications'].append(entry)
title='Lean : minimax causal D6 atteint et limites opérationnelles — 13 octobre 2026'
batches=' et '.join(f'{b["elapsed_seconds"]:.3f} s' for b in r['replay_batches'])
brief=f"""**Le minimax causal original est identifié et atteint pour tout q naturel, y compris 0 : ε_q=1−M_q⁻³.** Une machine commune est construite à partir d’un vrai minimiseur entier et d’un calendrier spectral optimal. L’encodeur lit le label une fois ; les trois noyaux reçoivent seulement temps externe, état courant et action. Ils tirent une proposition z, émettent z+a modulo 16q+10, puis mettent à jour l’état à partir de z. Toute mémoire persistante reste dans Fin16.

L’identité du transcript complet est compilée sous chaque table déterministe adaptative : l’injectivité de la réponse impose trois propositions égales au label pour le transcript idéal, dont la probabilité est exactement le produit des poids d’incidence. La réduction des testeurs déjà compilée donne la majoration du vrai supremum comportemental. Elle rejoint la minoration du jalon021 ; un choix de machine optimale, indépendant des préparations et testeurs, atteint l’infimum.

Le supremum sur toutes les préparations mélangées et son minimax sont égaux aux versions ponctuelles originales. Une même machine optimale garantit la borne pour toutes les politiques comportementales, tous les espaces de graine privés indépendants finis ou probabilisés à fibres de tables mesurables, et tous les mélanges de préparations. Aucune graine partagée avec le simulateur n’est introduite.

Le succès s_q est défini par 1−ε_q, puis prouvé égal à M_q⁻³. Il est strictement positif et q³s_q→1 sur tous les q. Les déficits relatif q⁴(1−s_q/λ_q⁻³) et absolu q⁷(λ_q⁻³−s_q) tendent vers 3γ·pencilEnergy(θ) sur toute la classe q≡7 mod45, pour θ dans l’intervalle isolant et thetaPoly(θ)=0. Un seuil ε commun et toutes les suites divergentes finalement dans la classe sont couverts. λ_q⁻³ reste une référence tensorielle ; aucun modèle causal relaxé distinct n’est affirmé.

Le [rejeu intégral]({rel}) valide **233 modules et 1252 déclarations auditées, dont 38 nouveaux théorèmes**, en deux lots bornés ({batches}). Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. Les 341 entrées du jalon021 et les 4976 fichiers historiques protégés sont conservés. Vingt-cinq jalons formels ; toujours 262 affirmations scientifiques.

**L’objectif intégral reste actif.** Le raccord causal D6 est clos ; restent dérivées/hessienne explicites, autres conséquences arithmétiques/de rigidité et formalisation exhaustive des affirmations historiques, notamment formats IG généraux, autres nombres de tours/états, exigences pondérées et anciennes conjectures réfutées. PB global D6, courbure au bord, majorant universel q⁻³ et vraie limite de degré six restent compilés. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.
"""
updates={}
def prepend(path,text):
    old=path.read_text()
    assert title not in old
    first,rest=old.split('\n',1)
    updates[path]=first+'\n\n## '+title+'\n\n'+text+'\n'+rest.lstrip('\n')
for name in ['README.md','STATE.md','RESEARCH_QUESTION.md']:
    prepend(REPO/name,brief)
prepend(REPO/'formal/degree_six/README.md',brief.replace('(experiments/','(../../experiments/'))
prepend(REPO/'reports/lab_status_20261012.md',brief.replace('(experiments/','(../experiments/'))
prepend(REPO/'manuscripts/degree_six/README.md',
    'Manuscrit 0.2 et PDF WSL de 20 pages inchangés. Le transport contrôlé, le minimax causal D6 atteint et les limites du succès opérationnel sont compilés. Dérivées/hessienne explicites et rattrapage intégral restent ouverts. Aucune publication.\n\n'+brief.replace('(experiments/','(../../experiments/'))
prepend(SESSION/'tensor_limit_obligations.md',brief.replace('(experiments/','(../../experiments/'))
p=REPO/'formal/degree_six/FORMALIZATION_PLAN.md'
updates[p]=p.read_text()+'\n## '+title+'\n\n'+brief.replace('(experiments/','(../../experiments/')+'''
| Obligation | État |
|---|---|
| Historiques contrôlés et injectivité de la réponse | Compilé : CausalControlledHistory, CausalD6ControlledCalendar |
| Loi du transcript sous toute table adaptative | Compilé : CausalControlledCalendar ; trois propositions, action avant observation |
| Minimax original atteint, tout q y compris 0 | Compilé : CausalD6OperationalMinimax |
| Une machine pour toutes préparations et graines privées indépendantes | Compilé : CausalD6OptimalMachine |
| Supremum et minimax sur toutes les préparations mélangées | Compilé : CausalD6PreparationMinimax |
| Succès causal et limites inverses cubiques | Compilé : CausalD6OperationalLimits ; λ reste une référence tensorielle |
| Dérivées/hessienne explicites, conséquences et rattrapage historique intégral | Ouvert |
'''
new_modules=set(r['builds'])-set(json.loads((SESSION/'validation_021/verification.json').read_text())['builds'])
attempts=[json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')]
attempts=[a for a in attempts if a['module'] in new_modules]
stats={'attempts':len(attempts),'failed_attempts':sum(a['returncode']!=0 for a in attempts),
       'maximum_seconds':max(a['elapsed_seconds'] for a in attempts)}
p=SESSION/'session.md'
updates[p]=p.read_text()+'\n## Jalon : minimax causal D6 atteint et limites opérationnelles\n\n'+brief.replace('(experiments/','(../../experiments/')
updates[p]+=f'\nTentatives archivées : {stats["attempts"]}, dont {stats["failed_attempts"]} échecs ; maximum {stats["maximum_seconds"]:.3f}s. '
updates[p]+='Les instantanés, commandes, paramètres et journaux des échecs sont conservés : inférence du type dépendant dans Fin.snoc et fermeture définitionnelle de la loi de transcript, avec nettoyage des simp non utilisés. Les dépendances n’ont été utilisées qu’après compilation propre. Les objets des tentatives échouées ou avec avertissement ne sont pas acceptés comme jalons. Trente générateurs et neuf dépendances figées contrôlés. Un processus Lean à la fois, deux threads, timeout540s par compilation ; chaque lot de rejeu sous590s. Revue de l’auteur uniquement, aucune revue indépendante revendiquée. Aucun réseau, sous-agent, commit ou publication.\n'
updates[p]+='\nCommandes : `timeout 590s python3 -B experiments/lean_global_20261012/verify_causal_transport.py`, puis `--resume '+REPORT.parent.name+' '+r['phase1_sha256']+'`.\n'
baseline=json.loads((SESSION/'baseline_sha256.json').read_text())
allowed={'AGENTS.md','README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md','manuscripts/degree_six/README.md','reports/claims.json'}
protected={p:h for p,h in baseline['files'].items() if p not in allowed}
assert all(sha(REPO/p)==h for p,h in protected.items())
tracked=list(updates)+[SESSION/'causal_transport_construction_review.md',SESSION/'causal_transport_next_steps.md']
assert all(p.exists() for p in tracked)
registry_path.write_text(json.dumps(registry,ensure_ascii=False,indent=2)+'\n')
for p,t in updates.items():
    p.write_text(t)
actual=json.loads(registry_path.read_text())
assert actual['formal_verifications'][:-1]==original['formal_verifications']
for f in original:
    if f!='formal_verifications':
        assert actual[f]==original[f]
assert all(sha(REPO/p)==h for p,h in protected.items())
assert all(sha(REPO/p)==h for p,h in r['source_sha256'].items())
integrity={'status':STATUS,'verification':rel,'formal_entry':entry_id,
           'historical_protected':len(protected),'historical_sources_unchanged':True,
           'previous_milestone_inputs_preserved':r['previous_milestone_inputs_preserved'],
           'registry_prior_entries_preserved':True,'development_attempts':stats,
           'goal_complete':False,'no_commit':True,'calendar_spectral_optimality_formalized':True,
           'original_causal_minimax_spectral_lower_bound_formalized':True,
           'causal_operational_spectral_reduction_formalized':True,
           'operational_success_inverse_cube_limits_formalized':True,
           'registry_sha256':sha(registry_path),'replay_batches':r['replay_batches'],
           'source_sha256':{str(p.relative_to(REPO)):sha(p) for p in tracked}}
(SESSION/'causal_transport_final_integrity.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':STATUS,'modules':233,'audited_declarations':1252,
                  'new_theorems':38,'formal_entries':len(actual['formal_verifications']),
                  'elapsed_seconds':r['elapsed_seconds']},ensure_ascii=False))

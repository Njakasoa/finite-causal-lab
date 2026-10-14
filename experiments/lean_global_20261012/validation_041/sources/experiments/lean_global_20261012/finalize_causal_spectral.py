#!/usr/bin/env python3
"""Register compiled calendar spectral optimality and original minimax lower bound."""
from pathlib import Path
import hashlib
import json
import subprocess

SESSION=Path(__file__).resolve().parent
REPO=SESSION.parents[1]
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
STATUS='PASS_LEAN_CALENDAR_SPECTRAL_OPTIMALITY_CAUSAL_LOWER_BOUND'
reports=[(p,json.loads(p.read_text())) for p in SESSION.glob('validation_*/verification.json')]
REPORT,r=sorted((p,v) for p,v in reports if v['status']==STATUS)[-1]
assert len(r['builds'])==225 and r['audited_declarations']==1214 and r['new_audited_declarations']==57
assert r['calendar_spectral_optimality_formalized']
assert r['calendar_spectral_attainment_singular_supports_formalized']
assert r['original_causal_minimax_spectral_lower_bound_formalized']
assert not r['causal_operational_spectral_reduction_formalized']
assert not r['operational_success_inverse_cube_limits_formalized']
assert all(b['elapsed_seconds']<590 for b in r['replay_batches'])
assert all(sha(REPO/p)==h for p,h in r['source_sha256'].items())
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=REPO,text=True).strip()==r['base_commit']
registry_path=REPO/'reports/claims.json'
assert sha(registry_path)==r['registry_before_sha256']
original=json.loads(registry_path.read_text())
assert original==json.loads((SESSION/'causal_spectral_registry_before.json').read_text())
assert len(original['claims'])==262 and len(original['formal_verifications'])==23
entry_id='LEAN-CALENDAR-SPECTRAL-OPTIMALITY-20261013'
assert all(e['id']!=entry_id for e in original['formal_verifications'])
rel=str(REPORT.relative_to(REPO))
entry={'id':entry_id,'status':STATUS,'date':'2026-10-13','base_commit':r['base_commit'],
       'language':'Lean 4','lean':r['lean'],'mathlib_commit':r['dependencies']['mathlib'],
       'scope':r['spectral_scope'],'modules':list(r['builds']),
       'audited_declarations':1214,'new_audited_declarations':57,
       'allowed_logical_axioms':r['allowed_logical_axioms'],
       'new_axioms':False,'sorry':False,'native_decide':False,
       'remaining_obligations':r['remaining_obligations'],'novelty_established':False,
       'external_publication':False,'verification':rel,'verification_sha256':sha(REPORT),
       'source_manifest':r['source_sha256'],'elapsed_seconds':r['elapsed_seconds'],
       'replay_batches':r['replay_batches'],'spectral_scope':r['spectral_scope']}
entry.update({k:v for k,v in r.items() if k.endswith('_formalized')})
registry=json.loads(registry_path.read_text())
registry['formal_verifications'].append(entry)
title='Lean : optimalité spectrale des calendriers et minoration causale — 13 octobre 2026'
batches=' et '.join(f'{b["elapsed_seconds"]:.3f} s' for b in r['replay_batches'])
brief=f'''**La valeur spectrale des calendriers est compilée, supports singuliers inclus.** Pour tout ensemble fini non vide de labels et trois fonctions de blocs dans Fin16, A compte exactement leurs intersections avec multiplicité. Une même famille de vraies lois normalisées, supportées sur chaque bloc occupé, garantit à chaque label un produit de poids au moins ν(A)⁻³. Toute autre famille normalisée a au moins un label dont le produit est au plus ν(A)⁻³. La norme est le vrai maximum sur trois profils indépendants non négatifs de somme des cubes1, coordonnées nulles comprises.

La borne nécessaire utilise une identité AM–GM cubique et la normalisation des lignes, sans hypothèse de support. Pour l’atteinte, une variation additive et sa normalisation cubique donnent une condition nécessaire valable au bord. La positivité et les équations de stationnarité de chaque vrai maximiseur d’un tenseur strictement positif sont démontrées. Les poids d’incidence proposés sont complétés en lois sans diminuer les poids utiles. La régularisation positive rationnelle, la compacité des lignes et la continuité de la vraie norme traitent ensuite cellules nulles, supports disjoints, blocs vides et arêtes parallèles. Aucun label ni état supplémentaire n’est introduit.

Tout tenseur entier D6 est ainsi réalisé spectralement, pour tout q naturel, y compris0. Depuis les vrais transcripts aux actions nulles, Lean prouve également **1−M_q⁻³≤d6WorstCaseError(q,M)** pour toute machine, puis **1−M_q⁻³≤ε_q** pour le minimax original. Ce sont des minorations opérationnelles ; l’égalité n’est pas encore conclue.

Le [rejeu intégral]({rel}) valide **225 modules et1214déclarations auditées, dont57nouveaux théorèmes**, en deux lots bornés ({batches}). Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. Les322entrées du jalon020 et les4976fichiers historiques protégés sont conservés. Vingt-quatre jalons formels ; toujours262affirmations scientifiques.

**Restent le transport contrôlé des actions et l’inégalité opérationnelle opposée**, nécessaires à ε_q=1−M_q⁻³ et à l’interprétation causale des limites inverses cubiques. Dérivées/hessienne explicites, autres conséquences arithmétiques/de rigidité et rattrapage exhaustif des affirmations historiques restent également ouverts. PB global D6, courbure au bord, majorant universel q⁻³ et vraie limite D6 restent compilés. Objectif intégral actif ; manuscrit/PDF inchangés, priorité historique non établie. Tout local, sans commit ni publication.
'''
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
    'Manuscrit0.2 et PDF WSL de20pages inchangés. La formule spectrale calendaire et la minoration du minimax original sont compilées ; transport contrôlé et égalité minimax restent ouverts. Aucune publication.\n\n'+brief.replace('(experiments/','(../../experiments/'))
prepend(SESSION/'tensor_limit_obligations.md',brief.replace('(experiments/','(../../experiments/'))
p=REPO/'formal/degree_six/FORMALIZATION_PLAN.md'
updates[p]=p.read_text()+'\n## '+title+'\n\n'+brief.replace('(experiments/','(../../experiments/')+'''
| Obligation | État |
|---|---|
| Borne spectrale sur le domaine fermé | Compilé : CausalCalendarSpectralBound ; toutes lois normalisées et profils au bord |
| Vrais maximiseurs positifs et équations de stationnarité | Compilé : TensorAdditiveVariation, TensorCellBasis, TensorPositiveStationarity |
| Construction des poids normalisés sur les labels originaux | Compilé : CausalIncidenceCompletion, CausalPositiveSpectralCalendar |
| Régularisation, compacité et supports singuliers | Compilé : TensorPositiveRegularization, CausalEmissionCompactness, CausalCalendarSpectralAttainment |
| Valeur spectrale exacte et réalisation D6 | Compilé : CausalCalendarSpectralOptimality ; tout q naturel, y compris0 |
| Minoration du vrai pire cas et du minimax original | Compilé : CausalD6SpectralLowerBound |
| Transport contrôlé, majoration opérationnelle et égalité ε_q=1−M_q⁻³ | Ouvert |
| Dérivées/hessienne explicites, conséquences et rattrapage historique intégral | Ouvert |
'''
new_modules=set(r['builds'])-set(json.loads((SESSION/'validation_020/verification.json').read_text())['builds'])
attempts=[json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')]
attempts=[a for a in attempts if a['module'] in new_modules]
stats={'attempts':len(attempts),'failed_attempts':sum(a['returncode']!=0 for a in attempts),
       'maximum_seconds':max(a['elapsed_seconds'] for a in attempts)}
p=SESSION/'session.md'
updates[p]=p.read_text()+'\n## Jalon : optimalité spectrale des calendriers et minoration causale\n\n'+brief.replace('(experiments/','(../../experiments/')
updates[p]+=f'\nTentatives archivées : {stats["attempts"]}, dont {stats["failed_attempts"]} échecs ; maximum {stats["maximum_seconds"]:.3f}s. '
updates[p]+='Les instantanés, commandes, paramètres et journaux des échecs sont conservés : inférence des exposants et fonctions de somme, sélection conditionnelle des cellules, orientation des facteurs et des limites, hypothèses de section inutiles, lemmes dépréciés et tactiques après fermeture. Les dépendances n’ont été utilisées qu’après compilation propre. Les objets des tentatives échouées ou avec avertissement ne sont pas acceptés comme jalons. Vingt-neuf générateurs et neuf dépendances figées contrôlés. Un processus Lean à la fois, deux threads, timeout540s par compilation ; chaque lot de rejeu sous590s. Revue de l’auteur uniquement, aucune revue indépendante revendiquée. Aucun réseau, sous-agent, commit ou publication.\n'
updates[p]+='\nCommandes : `timeout 590s python3 -B experiments/lean_global_20261012/verify_causal_spectral.py`, puis `--resume '+REPORT.parent.name+' '+r['phase1_sha256']+'`.\n'
baseline=json.loads((SESSION/'baseline_sha256.json').read_text())
allowed={'AGENTS.md','README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md','manuscripts/degree_six/README.md','reports/claims.json'}
protected={p:h for p,h in baseline['files'].items() if p not in allowed}
assert all(sha(REPO/p)==h for p,h in protected.items())
tracked=list(updates)+[SESSION/'causal_spectral_construction_review.md',SESSION/'causal_spectral_next_steps.md']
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
           'causal_operational_spectral_reduction_formalized':False,
           'operational_success_inverse_cube_limits_formalized':False,
           'registry_sha256':sha(registry_path),'replay_batches':r['replay_batches'],
           'source_sha256':{str(p.relative_to(REPO)):sha(p) for p in tracked}}
(SESSION/'causal_spectral_final_integrity.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':STATUS,'modules':225,'audited_declarations':1214,
                  'new_theorems':57,'formal_entries':len(actual['formal_verifications']),
                  'elapsed_seconds':r['elapsed_seconds']},ensure_ascii=False))

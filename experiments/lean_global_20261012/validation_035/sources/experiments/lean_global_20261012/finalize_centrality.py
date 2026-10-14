#!/usr/bin/env python3
"""Record derived centrality without claiming individual balance or full limit."""
from pathlib import Path
import hashlib,json
SESSION=Path(__file__).resolve().parent
REPO=SESSION.parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
STATUS='PASS_LEAN_NO_CROSS_MIXING_DERIVED_CENTRALITY'
reports=[(p,json.loads(p.read_text())) for p in SESSION.glob('validation_*/verification.json')]
REPORT,r=sorted((p,r) for p,r in reports if r['status']==STATUS)[-1]
assert len(r['builds'])==142 and r['audited_declarations']==852 and r['new_audited_declarations']==62
for k in ['independent_profile_normalization_boundary_formalized','no_cross_level_mixing_eventually_formalized',
 'transpose_margin_matrix_action_formalized','derived_original_six_ten_level_groups_formalized',
 'derived_original_group_degree_sums_formalized','outer_integer_cell_q_minus_two_norm_loss_formalized',
 'all_near_integer_tensors_derived_centrality_formalized','all_integer_minimizers_derived_centrality_formalized']:
 assert r[k]
for k in ['canonical_relabeling_of_derived_groups_formalized','all_near_integer_tensors_individual_balance_formalized',
 'all_near_integer_tensors_central_balanced_formalized','finite_first_layer_profile_family_formalized',
 'full_tensor_norm_asymptotic_formalized']:
 assert not r[k]
assert all(b['elapsed_seconds']<590 for b in r['replay_batches'])
assert all(sha(REPO/p)==h for p,h in r['source_sha256'].items())
registry_path=REPO/'reports/claims.json'
assert sha(registry_path)==r['registry_before_sha256']
original=json.loads(registry_path.read_text())
assert len(original['claims'])==262 and len(original['formal_verifications'])==14
registry=json.loads(registry_path.read_text())
entry_id='LEAN-NO-CROSS-MIXING-DERIVED-CENTRALITY-20261012'
assert all(e['id']!=entry_id for e in registry['formal_verifications'])
entry={'id':entry_id,'status':STATUS,'date':'2026-10-12','base_commit':r['base_commit'],
 'language':'Lean 4','lean':r['lean'],'mathlib_commit':r['dependencies']['mathlib'],
 'scope':'Arbitrary independent nonnegative tensor profiles, including zero modes, '
 'satisfy evaluation^3<=norm^3 times the product of their cube masses. For q>=40 '
 'the actual scalar two-level gap is >=45/(1024*q). A common positive coefficient '
 'floor for finite smoothing matrices supplies a uniform cube loss for every '
 'mixed row. The loss is incompatible with K/q^3 proximity above a constructed '
 'threshold, simultaneously for every tested matrix and actual tensor. Every '
 'near integer tensor therefore admits a constructed balancing word with no '
 'cross-level mixing. The transpose matrix action on actual margins is proved. '
 'Original labels acquire derived groups of six low and ten high labels in each '
 'mode, with exact degree sums 6*q and 10*(q+1). An outer integer cell forces a '
 'norm gap >=(45/1024)^2/(4*q^2), so above a common threshold every near integer '
 'tensor and every actual integer minimizer is supported only on layers one '
 'and two for these derived groups. Canonical relabeling, individual degree '
 'balance, bounded first-layer profiles, Taylor, extraction, recovery, the full '
 'tensor asymptotic limit, causal reduction and historical catchup remain open.',
 'modules':list(r['builds']),'audited_declarations':852,'new_audited_declarations':62,
 'allowed_logical_axioms':r['allowed_logical_axioms'],'new_axioms':False,'sorry':False,
 'native_decide':False,'remaining_obligations':r['remaining_obligations'],
 'novelty_established':False,'external_publication':False,
 'verification':str(REPORT.relative_to(REPO)),'verification_sha256':sha(REPORT),
 'source_manifest':r['source_sha256'],'elapsed_seconds':r['elapsed_seconds'],
 'replay_batches':r['replay_batches']}
entry.update({k:v for k,v in r.items() if k.endswith('_formalized')})
registry['formal_verifications'].append(entry)
rel=str(REPORT.relative_to(REPO))
title='Lean : séparation des niveaux et centralité dérivée — 12 octobre 2026'
batches=' et '.join(f'{b["elapsed_seconds"]:.3f} s' for b in r['replay_batches'])
brief=(
 '**La séparation des niveaux et la centralité globale dans les groupes dérivés sont compilées.** '
 'Pour tout K≥0, au-delà d’un seuil commun à tous les q et tenseurs entiers '
 'de masse 16q+10 avec ν(A)−λ_q≤K/q³, les opérateurs de lissage construits '
 'ne mélangent aucun niveau bas et haut. Les labels du tenseur initial sont '
 'répartis en six bas et dix hauts par mode, avec sommes exactes de degrés '
 '6q et 10(q+1). Toute cellule des couches zéro ou trois est nulle. '
 'Le résultat couvre simultanément tous les vrais minimiseurs entiers.\n\n'
 'La normalisation de trois profils indépendants, y compris un mode nul, '
 'est compilée. Pour q≥40, l’écart scalaire bas/haut vaut au moins '
 '45/(1024q). La finitude des matrices fournit un seuil uniforme excluant '
 'les mélanges ; leurs actions transposées sur les marges sont prouvées. '
 'Une cellule extérieure de masse au moins un force une perte de norme '
 '≥(45/1024)²/(4q²), incompatible avec K/q³ à grand q. Les groupes, leur '
 'comptage, leurs moments de degrés et la centralité sont des conclusions '
 'du constructeur, sans équilibre individuel ou support central supposés.\n\n'
 f'Le [rejeu intégral]({rel}) valide **142 modules et 852 déclarations auditées, '
 f'dont 62 nouveaux théorèmes**, en deux lots bornés ({batches}). '
 'Aucun avertissement, sorry, admit ou nouvel axiome. Les 186 entrées du '
 'jalon précédent et les 4976 fichiers historiques protégés sont conservés. '
 'Quinze jalons formels, toujours 262 affirmations scientifiques.\n\n'
 '**Le point 2 complet reste ouvert.** Il faut encore aligner les groupes '
 'dérivés sur les labels canoniques, prouver l’équilibre individuel des '
 'degrés et borner les profils de première couche, puis achever Taylor, '
 'extraction et récupération. La centralité démontrée porte sur les groupes '
 'construits ; l’équilibre central complet n’est pas revendiqué. Raccord '
 'causal, conséquences et rattrapage historique restent ouverts. Manuscrit '
 'et PDF inchangés, priorité historique non établie ; objectif intégral '
 'actif, tout local, sans commit ni publication.\n')
updates={}
def prepend(path,text):
 old=path.read_text();assert title not in old
 first,rest=old.split('\n',1)
 updates[path]=first+'\n\n## '+title+'\n\n'+text+'\n'+rest.lstrip('\n')
for n in ['README.md','STATE.md','RESEARCH_QUESTION.md']:
 prepend(REPO/n,brief)
prepend(REPO/'formal/degree_six/README.md',brief.replace('(experiments/','(../../experiments/'))
prepend(REPO/'reports/lab_status_20261012.md',brief.replace('(experiments/','(../experiments/'))
prepend(REPO/'manuscripts/degree_six/README.md',
 'Manuscrit 0.2 et PDF WSL de 20 pages conservés. Séparation uniforme des '
 'niveaux et centralité de tous les tenseurs proches dans des groupes '
 'construits six/dix sont compilées, avec comptes et sommes de degrés. '
 f'[Rejeu](../../{rel}) : 142 modules, 852 déclarations auditées, 62 nouvelles. '
 'Alignement canonique, équilibre individuel, profils de première couche '
 'bornés et limite complète restent ouverts. Tout local.\n')
p=REPO/'formal/degree_six/FORMALIZATION_PLAN.md';t=p.read_text()
old='| Stabilité structurelle de tous les quasi-minimiseurs et finitude des profils de première couche | Partiel ; offsets totaux et lissage fini clos. Séparation des niveaux, centralité, équilibre individuel et profils de première couche restent ouverts |'
assert old in t
new=(
 '| Normalisation indépendante et seuil uniforme de perte cubique | Compilé et audité : TensorProfileNormalization, ScalarLevelGap, CubicNormGapExclusion, StochasticLevelLoss ; modes nuls inclus, écart≥45/(1024q) pour q≥40 |\n'
 '| Absence de mélange entre niveaux et groupes initiaux construits | Compilé et audité : NoCrossLevelMixing, NearNoCrossSmoothing, SmoothingMarginMatrix, StochasticLevelPartition, SeparatedGroupMargins, NearSeparatedGroups ; tous les tenseurs proches, seuil uniforme, comptes six/dix et sommes 6q,10(q+1) |\n'
 '| Centralité de tous les tenseurs proches dans leurs groupes dérivés | Compilé et audité : LayerChordDefect, NoncentralNormGap, NearIntegerCentrality ; cellule extérieure entière ⇒ perte≥(45/1024)²/(4q²), tous les vrais minimiseurs inclus |\n'
 '| Stabilité structurelle complète et finitude des profils de première couche | Partiel ; centralité dans les groupes dérivés close. Alignement canonique, équilibre individuel et profils de première couche restent ouverts |')
t=t.replace(old,new)
t+='\nDernier jalon : '+REPORT.parent.name+' PASS, 142 modules et 852 déclarations auditées '+\
 'dont 62 nouveaux théorèmes. Séparation uniforme, groupes initiaux six/dix '+\
 'et leurs sommes de degrés, centralité de tous les tenseurs proches dans '+\
 'ces groupes sont clos. L’alignement canonique et l’équilibre individuel '+\
 'restent ouverts, puis profils de première couche, Taylor, extraction, '+\
 'récupération et limite complète. Objectif intégral actif.\n'
updates[p]=t
for n in ['tensor_limit_obligations.md','stability_direct_next_steps.md','finite_smoothing_next_steps.md',
 'no_cross_level_mixing_next_steps.md','central_residual_stability_next_steps.md']:
 p=SESSION/n;old=p.read_text();first,rest=old.split('\n',1)
 updates[p]=first+'\n\n## Frontière après le rejeu '+REPORT.parent.name+'\n\n'+\
 'La normalisation indépendante, l’absence uniforme de mélange entre '+\
 'niveaux, les groupes initiaux construits six/dix et leurs sommes de '+\
 'degrés sont compilés. Les couches extérieures sont exclues pour tous '+\
 'les tenseurs entiers proches au-delà d’un seuil commun. Cette centralité '+\
 'porte sur les groupes dérivés. Restent alignement canonique, équilibre '+\
 'individuel, profils de première couche bornés, Taylor, extraction, '+\
 'récupération et limite complète. Le plan antérieur reste ci-dessous.\n\n'+rest.lstrip('\n')
mods={'TensorProfileNormalization','ScalarLevelGap','CubicNormGapExclusion','StochasticLevelLoss',
 'NoCrossLevelMixing','NearNoCrossSmoothing','SmoothingMarginMatrix','StochasticLevelPartition',
 'SeparatedGroupMargins','NearSeparatedGroups','LayerChordDefect','NoncentralNormGap',
 'NearIntegerCentrality','DerivedCentralityAudit'}
attempts=[json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')
 if p.name.split('_DegreeSix_')[-1].split('.')[0] in mods]
stats={'attempts':len(attempts),'failed_attempts':sum(a['returncode']!=0 for a in attempts),
 'maximum_seconds':max(a['elapsed_seconds'] for a in attempts)}
p=SESSION/'session.md'
updates[p]=p.read_text()+'\n## Jalon : séparation et centralité dérivée\n\n'+\
 brief.replace('(experiments/','(../../experiments/')+\
 f'\nTentatives archivées : {stats["attempts"]}, dont {stats["failed_attempts"]} échecs ; '+\
 f'maximum {stats["maximum_seconds"]:.3f} s. Les erreurs et avertissements '+\
 'intermédiaires restent conservés. Vingt générateurs et neuf dépendances '+\
 'figées vérifiés. Rejeu : `timeout 590s python3 -B '+\
 'experiments/lean_global_20261012/verify_centrality.py`, puis '+\
 '`--resume '+REPORT.parent.name+' '+r['phase1_sha256']+'`. '+\
 'Premier lot de 50 modules, second de 92 ; un processus Lean et deux threads. '+\
 'Chaque commande reste sous 590 s ; la somme des deux lots dépasse dix '+\
 'minutes. Revue locale de l’auteur, sans contre-revue indépendante '+\
 'revendiquée. Les 262 affirmations scientifiques et les quatorze entrées '+\
 'formelles antérieures sont conservées. Aucun réseau, sous-agent, commit '+\
 'ou publication ; objectif intégral toujours actif.\n'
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
integrity={'status':STATUS,'verification':rel,'formal_entry':entry_id,
 'historical_protected':len(protected),'historical_sources_unchanged':True,
 'previous_milestone_inputs_preserved':r['previous_milestone_inputs_preserved'],
 'registry_prior_entries_preserved':True,'development_attempts':stats,
 'full_tensor_norm_asymptotic_formalized':False,'goal_complete':False,'no_commit':True,
 'registry_sha256':sha(registry_path),'replay_batches':r['replay_batches'],
 'source_sha256':{str(p.relative_to(REPO)):sha(p) for p in updates}}
(SESSION/'centrality_final_integrity.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':STATUS,'modules':len(r['builds']),'audited_declarations':852,
 'new_theorems':62,'formal_entries':len(actual['formal_verifications']),
 'replay_batches':r['replay_batches'],'elapsed_seconds':r['elapsed_seconds']},ensure_ascii=False))

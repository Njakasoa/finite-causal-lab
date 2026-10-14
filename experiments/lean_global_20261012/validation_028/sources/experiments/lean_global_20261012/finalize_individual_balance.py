#!/usr/bin/env python3
"""Record uniform structural stability and keep the full asymptotic limit open."""
from pathlib import Path
import hashlib,json
SESSION=Path(__file__).resolve().parent
REPO=SESSION.parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
STATUS='PASS_LEAN_INDIVIDUAL_BALANCE_FINITE_FIRST_LAYER_PROFILES'
reports=[(p,json.loads(p.read_text())) for p in SESSION.glob('validation_*/verification.json')]
REPORT,r=sorted((p,r) for p,r in reports if r['status']==STATUS)[-1]
assert len(r['builds'])==153 and r['audited_declarations']==911 and r['new_audited_declarations']==59
for k in ['canonical_relabeling_of_derived_groups_formalized','all_near_integer_tensors_individual_balance_formalized',
 'all_near_integer_tensors_central_balanced_formalized','finite_first_layer_profile_family_formalized',
 'one_mode_polynomial_residual_gain_formalized','uniform_residual_square_control_formalized',
 'constructed_canonical_two_layer_decomposition_formalized','stationary_first_layer_profile_bound_formalized',
 'exact_first_layer_profile_grid_forty_five_formalized','all_integer_minimizers_structural_stability_formalized']:
 assert r[k]
assert not r['full_tensor_norm_asymptotic_formalized']
assert all(b['elapsed_seconds']<590 for b in r['replay_batches'])
assert all(sha(REPO/p)==h for p,h in r['source_sha256'].items())
registry_path=REPO/'reports/claims.json'
assert sha(registry_path)==r['registry_before_sha256']
original=json.loads(registry_path.read_text())
assert len(original['claims'])==262 and len(original['formal_verifications'])==15
registry=json.loads(registry_path.read_text())
entry_id='LEAN-INDIVIDUAL-BALANCE-FINITE-FIRST-LAYER-PROFILES-20261012'
assert all(e['id']!=entry_id for e in registry['formal_verifications'])
entry={'id':entry_id,'status':STATUS,'date':'2026-10-12','base_commit':r['base_commit'],
 'language':'Lean 4','lean':r['lean'],'mathlib_commit':r['dependencies']['mathlib'],
 'scope':'For every K>=0 a common threshold applies to every integer tensor of mass '
 '16*q+10 with actual norm minus relaxed minimum <=K/q^3. A generic one-mode '
 'polynomial perturbation gives a norm gain at least s*V/2 for a positive unit '
 'reference, without positivity of tensor cells. Actual residual squares are '
 '<=131072*K/q^2. Every incorrect integer degree has residual magnitude >=1/8 '
 'once q>=48; individual degrees therefore equal q+type in the derived groups. '
 'Independent canonical permutations are constructed from exact finite fiber '
 'counts and preserve mass, norm and margins. Actual canonical two-layer weights '
 'are constructed. Stationarity then bounds every first-layer profile coordinate '
 'square by 33554432*K. Exact denominator-45 integer tables give a single finite '
 'profile family independent of q, with no congruence restriction at this stage. '
 'All actual integer minimizers are covered uniformly. Taylor, Hessian estimates, '
 'singular limiting couplings, compactness extraction, limiting profile feasibility, '
 'recovery, the full tensor asymptotic limit, causal reduction, consequences and '
 'historical catchup remain open.',
 'modules':list(r['builds']),'audited_declarations':911,'new_audited_declarations':59,
 'allowed_logical_axioms':r['allowed_logical_axioms'],'new_axioms':False,'sorry':False,
 'native_decide':False,'remaining_obligations':r['remaining_obligations'],
 'novelty_established':False,'external_publication':False,
 'verification':str(REPORT.relative_to(REPO)),'verification_sha256':sha(REPORT),
 'source_manifest':r['source_sha256'],'elapsed_seconds':r['elapsed_seconds'],
 'replay_batches':r['replay_batches'],
 'all_near_integer_tensors_central_balanced_scope':r['all_near_integer_tensors_central_balanced_scope'],
 'residual_square_bound':r['residual_square_bound'],
 'first_layer_profile_square_bound':r['first_layer_profile_square_bound']}
entry.update({k:v for k,v in r.items() if k.endswith('_formalized')})
registry['formal_verifications'].append(entry)
rel=str(REPORT.relative_to(REPO))
title='Lean : équilibre individuel et famille finie des profils — 12 octobre 2026'
batches=' et '.join(f'{b["elapsed_seconds"]:.3f} s' for b in r['replay_batches'])
brief=(
 '**La stabilité structurelle uniforme des tenseurs proches est compilée.** '
 'Pour tout K≥0, au-delà d’un seuil commun, tous les tenseurs entiers de '
 'masse 16q+10 avec ν(A)−λ_q≤K/q³ ont exactement les degrés q et q+1 '
 'dans leurs groupes dérivés six/dix. Des permutations indépendantes '
 'construites les alignent sur les labels canoniques, en conservant masse, '
 'norme et marges. Le support canonique central et les deux couches '
 'effectives sont déduits, sans équilibre ou positivité des cellules supposés.\n\n'
 'Le test polynomial à un mode donne un gain ≥sV/2. Ses résidus vérifient '
 'ρ_i²≤131072K/q² ; tout degré entier incorrect impose |ρ_i|≥1/8 pour '
 'q≥48. Après équilibre, l’identité stationnaire donne δ_i²≤33554432K '
 'pour chaque coordonnée du profil de première couche. Les tables 45δ '
 'sont entières pour tout q ; leurs bornes définissent une même famille '
 'finie indépendante de q. Tous les vrais minimiseurs entiers sont '
 'couverts. Aucune congruence n’est nécessaire pour cette étape de stabilité.\n\n'
 f'Le [rejeu intégral]({rel}) valide **153 modules et 911 déclarations '
 f'auditées, dont 59 nouveaux théorèmes**, en deux lots bornés ({batches}). '
 'Aucun avertissement, sorry, admit ou nouvel axiome. Les 205 entrées du '
 'jalon précédent et les 4976 fichiers historiques protégés sont conservés. '
 'Seize jalons formels, toujours 262 affirmations scientifiques.\n\n'
 '**Le point 2 complet reste ouvert.** Restent Taylor, hessienne, contrôle '
 'des couplages limites singuliers, extraction compacte, faisabilité des '
 'profils limites et récupération pour la limite tensorielle complète. '
 'La stabilité ne fournit pas une minoration de toutes les cellules des '
 'tenseurs proches ; cette hypothèse reste explicite dans la localisation '
 'des maximiseurs. Raccord causal, conséquences et rattrapage historique '
 'restent ouverts. Manuscrit/PDF inchangés, priorité historique non '
 'établie ; objectif intégral actif, tout local, sans commit ni publication.\n')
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
 'Manuscrit 0.2 et PDF WSL de 20 pages conservés. Stabilité uniforme de '
 'tous les tenseurs proches compilée : équilibre individuel, alignement '
 'canonique, support central, deux couches effectives et famille finie '
 'commune de profils de première couche. '
 f'[Rejeu](../../{rel}) : 153 modules, 911 déclarations auditées, 59 nouvelles. '
 'Taylor, extraction, récupération et limite complète restent ouverts. Tout local.\n')
p=REPO/'formal/degree_six/FORMALIZATION_PLAN.md';t=p.read_text()
old='| Stabilité structurelle complète et finitude des profils de première couche | Partiel ; centralité dans les groupes dérivés close. Alignement canonique, équilibre individuel et profils de première couche restent ouverts |'
assert old in t
t=t.replace(old,
 '| Équilibre individuel de tous les tenseurs proches | Compilé et audité : WeightedPerturbationAlgebra, TensorModePerturbation, NearModeResidualBound, CentralTypeResidual, ScalarDegreeIntervals, NearIndividualBalance ; résidus²≤131072K/q², saut entier≥1/8, seuil commun |\n'
 '| Alignement canonique et deux couches effectives | Compilé et audité : CanonicalGroupAlignment, CanonicalCentralLayers ; permutations construites, norme/masse/marges conservées, aucune positivité des cellules ajoutée |\n'
 '| Bornitude et famille finie des profils de première couche | Compilé et audité : FirstLayerStability, FiniteFirstLayerProfiles ; δ²≤33554432K, grille exacte de pas1/45, famille commune indépendante de q |')
t+='\nDernier jalon : '+REPORT.parent.name+' PASS, 153 modules et 911 déclarations auditées '+ 'dont 59 nouveaux théorèmes. Stabilité structurelle uniforme et finitude des '+ 'profils de première couche closes. Taylor/hessienne, limites singulières, '+ 'extraction compacte, faisabilité limite, récupération et limite complète '+ 'restent ouvertes. Objectif intégral actif.\n'
updates[p]=t
frontier=('La stabilité structurelle uniforme est compilée pour tous les tenseurs '
 'proches : centralité, équilibre individuel, permutations canoniques et '
 'famille finie commune de profils de première couche. Restent Taylor, '
 'hessienne, limites singulières, extraction compacte, faisabilité limite, '
 'récupération et limite tensorielle complète. La minoration des cellules '
 'n’est pas une conclusion générale de stabilité. Le plan antérieur reste ci-dessous.\n')
for n in ['tensor_limit_obligations.md','stability_direct_next_steps.md','finite_smoothing_next_steps.md',
 'no_cross_level_mixing_next_steps.md','central_residual_stability_next_steps.md','individual_degree_balance_next_steps.md']:
 p=SESSION/n;old=p.read_text();first,rest=old.split('\n',1)
 updates[p]=first+'\n\n## Frontière après le rejeu '+REPORT.parent.name+'\n\n'+frontier+'\n'+rest.lstrip('\n')
mods={'WeightedPerturbationAlgebra','TensorModePerturbation','NearModeResidualBound','CentralTypeResidual',
 'ScalarDegreeIntervals','NearIndividualBalance','CanonicalGroupAlignment','CanonicalCentralLayers',
 'FirstLayerStability','FiniteFirstLayerProfiles','IndividualBalanceAudit'}
attempts=[json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')
 if p.name.split('_DegreeSix_')[-1].split('.')[0] in mods]
stats={'attempts':len(attempts),'failed_attempts':sum(a['returncode']!=0 for a in attempts),
 'maximum_seconds':max(a['elapsed_seconds'] for a in attempts)}
p=SESSION/'session.md'
updates[p]=p.read_text()+'\n## Jalon : équilibre individuel et finitude des profils\n\n'+ brief.replace('(experiments/','(../../experiments/')+ f'\nTentatives archivées : {stats["attempts"]}, dont {stats["failed_attempts"]} échecs ; '+ f'maximum {stats["maximum_seconds"]:.3f} s. Erreurs et avertissements '+ 'intermédiaires conservés avec leurs sources et empreintes. Vingt et un '+ 'générateurs et neuf dépendances figées contrôlés. Rejeu : `timeout 590s '+ 'python3 -B experiments/lean_global_20261012/verify_individual_balance.py`, '+ 'puis `--resume '+REPORT.parent.name+' '+r['phase1_sha256']+'`. '+ 'Premier lot de 50 modules, second de 103 ; un processus Lean au rejeu, '+ 'au plus deux pendant le développement, deux threads par processus. '+ 'Chaque commande reste sous 590 s ; leur somme dépasse dix minutes. '+ 'Revue locale de l’auteur, sans contre-revue indépendante revendiquée. '+ 'Les 262 affirmations scientifiques et les quinze entrées formelles '+ 'antérieures sont conservées. Aucun réseau, sous-agent, commit ou publication.\n'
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
(SESSION/'individual_balance_final_integrity.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':STATUS,'modules':len(r['builds']),'audited_declarations':911,
 'new_theorems':59,'formal_entries':len(actual['formal_verifications']),
 'replay_batches':r['replay_batches'],'elapsed_seconds':r['elapsed_seconds']},ensure_ascii=False))

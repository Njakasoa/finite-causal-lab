#!/usr/bin/env python3
"""Record compiled finite smoothing; retain full asymptotic obligations."""
from pathlib import Path
import hashlib,json
SESSION=Path(__file__).resolve().parent
REPO=SESSION.parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
STATUS='PASS_LEAN_FINITE_SMOOTHING_ADJOINT_CUBIC_DEFECT'
reports=[(p,json.loads(p.read_text())) for p in SESSION.glob('validation_*/verification.json')]
REPORT,r=sorted((p,r) for p,r in reports if r['status']==STATUS)[-1]
assert len(r['builds'])==128 and r['audited_declarations']==790
assert r['new_audited_declarations']==65
for k in ['explicit_smoothing_histories_and_length_bound_formalized',
 'all_near_integer_tensors_finite_smoothing_constructed_formalized',
 'exact_smoothing_adjoint_and_modewise_cube_contraction_formalized',
 'bistochastic_smoothing_matrices_and_positive_entry_floor_formalized',
 'weighted_cubic_jensen_and_pair_defect_formalized',
 'actual_relaxation_test_pulled_back_through_smoothing_formalized']:
 assert r[k]
for k in ['no_cross_level_mixing_eventually_formalized','all_near_integer_tensors_central_balanced_formalized',
 'finite_first_layer_profile_family_formalized','full_tensor_norm_asymptotic_formalized']:
 assert not r[k]
assert all(b['elapsed_seconds']<590 for b in r['replay_batches'])
assert all(sha(REPO/p)==h for p,h in r['source_sha256'].items())
registry_path=REPO/'reports/claims.json'
assert sha(registry_path)==r['registry_before_sha256']
original=json.loads(registry_path.read_text())
assert len(original['claims'])==262 and len(original['formal_verifications'])==13
registry=json.loads(registry_path.read_text())
entry_id='LEAN-FINITE-SMOOTHING-ADJOINT-CUBIC-DEFECT-20261012'
assert all(e['id']!=entry_id for e in registry['formal_verifications'])
entry={'id':entry_id,'status':STATUS,'date':'2026-10-12','base_commit':r['base_commit'],
 'language':'Lean 4','lean':r['lean'],'mathlib_commit':r['dependencies']['mathlib'],
 'scope':'For natural degree windows [q-N,q+N], every balancing history has '
 'length <=24*N^2 and every stored degree gap is in [2,2*N]. The actual '
 'tensor operator of the history preserves nonnegativity, total mass and '
 'integral margins and contracts the multilinear norm. For every K>=0 a '
 'single finite family of words and operators, independent of q, balances '
 'every integer tensor within K/q^3 of the true relaxed minimum, for all q>=6. '
 'Six q-margins and ten q+1-margins are derived in each mode. Exact adjunction '
 'uses fold-right order; its matrices are bistochastic and all their positive '
 'entries have a common positive lower bound. Nonnegative profiles, including '
 'boundary profiles, have modewise nonincreasing cube sums. Polynomial '
 'weighted cubic defects, variance identities and a quantitative pair defect '
 'are compiled. The balanced scalar test is pulled back to the original '
 'tensor with the actual relaxed minimum on the left. This does not yet '
 'exclude cross-level mixing or prove structural stability, Taylor, the full '
 'tensor limit, causal reduction or the remaining historical claims.',
 'modules':list(r['builds']),'audited_declarations':790,'new_audited_declarations':65,
 'new_theorems':64,'new_finite_type_instances':1,
 'allowed_logical_axioms':r['allowed_logical_axioms'],'new_axioms':False,'sorry':False,
 'native_decide':False,'remaining_obligations':r['remaining_obligations'],
 'novelty_established':False,'external_publication':False,
 'verification':str(REPORT.relative_to(REPO)),'verification_sha256':sha(REPORT),
 'source_manifest':r['source_sha256'],'elapsed_seconds':r['elapsed_seconds'],
 'replay_batches':r['replay_batches']}
entry.update({k:v for k,v in r.items() if k.endswith('_formalized')})
registry['formal_verifications'].append(entry)
rel=str(REPORT.relative_to(REPO))
title='Lean : lissage fini, adjoints et défaut cubique — 12 octobre 2026'
batches=' et '.join(f'{b["elapsed_seconds"]:.3f}s' for b in r['replay_batches'])
brief=(
 '**Le lissage fini effectif est compilé.** Toute trajectoire d’équilibrage '
 'de marges naturelles initialement dans [q−N,q+N] comporte au plus24N²pas, '
 'avec écarts entre2et2N. Les mots, leurs opérateurs tensoriels et leurs '
 'matrices appartiennent à des familles finies indépendantes de q. '
 'Pour tout K≥0, une même famille équilibre tous les tenseurs entiers '
 'de masse16q+10 avec ν(A)−λ_q≤K/q³, pour tous les q≥6. Le tenseur lissé '
 'conserve masse, non-négativité et marges entières ; sa norme diminue et '
 'ses six marges q et dix marges q+1 par mode sont déduites.\n\n'
 'L’adjoint exact, dans l’ordre de composition correct, est compilé. '
 'Ses matrices sont bistochastiques ; tous leurs coefficients positifs '
 'ont une minoration positive commune. Les sommes des cubes des trois '
 'modes diminuent sur tout profil non négatif, coordonnées nulles incluses. '
 'Lean prouve les identités polynomiales de variance et de défaut cubique '
 'pondéré, et le défaut quantitatif d’une ligne mélangeant deux coordonnées '
 'séparées. Le test scalaire du tenseur équilibré est ramené au tenseur '
 'original, avec le véritable λ_q dans l’inégalité.\n\n'
 f'Le [rejeu intégral]({rel}) valide **128 modules et790déclarations auditées, '
 'dont64nouveaux théorèmes et une instance de finitude**, en deux lots '
 f'bornés ({batches}). Aucun avertissement, sorry, admit ou nouvel axiome. '
 'Les169entrées du jalon précédent et les4976fichiers historiques protégés '
 'sont inchangés. Quatorze jalons formels, toujours262affirmations scientifiques.\n\n'
 '**Le point2 complet reste ouvert.** Il faut encore exclure les mélanges '
 'entre niveaux pour q assez grand, puis prouver centralité et équilibre '
 'individuel de tous les tenseurs proches, borner les profils de première '
 'couche et achever Taylor, extraction et récupération. Raccord causal, '
 'conséquences et rattrapage historique restent ouverts. Courbure au bord '
 'et majorant C0/q³ demeurent validés. Manuscrit/PDF inchangés ; priorité '
 'historique non établie ; objectif intégral actif, tout local, sans commit '
 'ni publication.\n')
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
 'Manuscrit0.2 et PDF WSL20pages conservés. Le lissage fini effectif de '
 'tous les tenseurs entiers proches, l’adjoint, les matrices bistochastiques '
 'et leurs coefficients positifs uniformes, le défaut cubique et le test '
 f'scalaire ramené au tenseur initial sont compilés. [Rejeu](../../{rel}) : '
 '128modules,790déclarations auditées,65nouvelles. L’exclusion des mélanges '
 'entre niveaux et la limite complète restent ouvertes. Tout local.\n')
p=REPO/'formal/degree_six/FORMALIZATION_PLAN.md';t=p.read_text()
old='| Stabilité structurelle de tous les quasi-minimiseurs et finitude des profils de première couche | Partiel ; offsets totaux bornés. Matrices de lissage, séparation des niveaux, centralité, équilibre individuel et profils de première couche restent ouverts |'
assert old in t
t=t.replace(old,
 '| Lissage effectif et famille finie commune | Compilé et audité : TransferWindowEnergy, TensorSmoothingHistory, TensorSmoothingRealization, FiniteSmoothingWords, NearIntegerSmoothing ; longueur≤24N², opérateur effectif, tous les tenseurs proches et q≥6 |\n'
 '| Adjoint, matrices bistochastiques, défaut cubique et test ramené | Compilé et audité : TensorSmoothingAdjoint, TensorSmoothingMatrices, CubicMixing, WeightedCubicDefect, StochasticCubicDefect, SmoothingScalarTest ; ordre correct, coefficient positif commun, frontière incluse, véritable λ_q |\n'
 '| Stabilité structurelle de tous les quasi-minimiseurs et finitude des profils de première couche | Partiel ; offsets totaux et lissage fini clos. Séparation des niveaux, centralité, équilibre individuel et profils de première couche restent ouverts |')
t+='\nDernier jalon :'+REPORT.parent.name+' PASS,128modules,790déclarations auditées '+\
 'dont64nouveaux théorèmes et une instance de finitude. Lissage effectif fini, '+\
 'adjoint et matrices bistochastiques, défaut cubique et test scalaire ramené '+\
 'sont clos. L’exclusion asymptotique des mélanges entre niveaux n’est pas '+\
 'encore compilée ; structure centrale équilibrée, profils de première couche, '+\
 'Taylor, extraction, récupération et limite complète restent ouverts. '+\
 'Objectif intégral actif.\n'
updates[p]=t
for n in ['tensor_limit_obligations.md','stability_direct_next_steps.md','finite_smoothing_next_steps.md']:
 p=SESSION/n;old=p.read_text();first,rest=old.split('\n',1)
 updates[p]=first+'\n\n## Frontière après le rejeu '+REPORT.parent.name+'\n\n'+\
 'Le lissage effectif avec longueur bornée, la famille finie commune aux '+\
 'tenseurs entiers proches, l’adjoint et ses matrices bistochastiques sont '+\
 'compilés. La minoration positive commune des coefficients, le défaut '+\
 'cubique pondéré et le test scalaire ramené au tenseur original sont clos. '+\
 'L’exclusion des mélanges entre niveaux reste ouverte ; elle exige encore '+\
 'la normalisation des tests et la contradiction asymptotique uniforme. '+\
 'Puis viennent centralité, équilibre individuel, profils de première couche, '+\
 'Taylor, extraction et récupération. Le plan antérieur est conservé ci-dessous.\n\n'+rest.lstrip('\n')
mods={'TransferWindowEnergy','TensorSmoothingHistory','TensorSmoothingRealization',
 'FiniteSmoothingWords','NearIntegerSmoothing','CubicMixing','TensorSmoothingAdjoint',
 'TensorSmoothingMatrices','WeightedCubicDefect','StochasticCubicDefect','SmoothingScalarTest',
 'FiniteSmoothingAudit'}
attempts=[json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')
 if p.name.split('_DegreeSix_')[-1].split('.')[0] in mods]
stats={'attempts':len(attempts),'failed_attempts':sum(a['returncode']!=0 for a in attempts),
 'maximum_seconds':max(a['elapsed_seconds'] for a in attempts)}
p=SESSION/'session.md'
updates[p]=p.read_text()+'\n## Jalon : lissage fini, adjoints et défaut cubique\n\n'+\
 brief.replace('(experiments/','(../../experiments/')+\
 f'\nTentatives conservées :{stats["attempts"]}, dont{stats["failed_attempts"]}échecs, '+\
 f'maximum{stats["maximum_seconds"]:.3f}s. Les avertissements et erreurs '+\
 'intermédiaires sont archivés ; aucune suppression ni désactivation des '+\
 'linters. Dix-neuf générateurs et neuf dépendances figées contrôlés. '+\
 'Rejeu : `timeout 590s python3 -B experiments/lean_global_20261012/verify_smoothing.py`, '+\
 'puis `--resume '+REPORT.parent.name+' '+r['phase1_sha256']+'`. '+\
 'Premier lot55modules, second73modules ; un processus Lean, deux threads. '+\
 'Le total des deux lots dépasse10minutes, chaque commande reste sous590s. '+\
 'La revue de construction locale est celle de l’auteur, sans contre-revue '+\
 'indépendante revendiquée. Les262affirmations scientifiques et les treize '+\
 'entrées formelles antérieures sont conservées. Aucun nouveau commit, '+\
 'réseau, sous-agent ou publication ; objectif intégral toujours actif.\n'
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
(SESSION/'smoothing_final_integrity.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':STATUS,'modules':len(r['builds']),'audited_declarations':790,
 'new_declarations':65,'formal_entries':len(actual['formal_verifications']),
 'replay_batches':r['replay_batches'],'elapsed_seconds':r['elapsed_seconds']},ensure_ascii=False))

#!/usr/bin/env python3
"""Record localization and total-margin stability; complete tensor stability stays open."""
from pathlib import Path
import hashlib,json
SESSION=Path(__file__).resolve().parent
REPO=SESSION.parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
status='PASS_LEAN_MAXIMIZER_LOCALIZATION_MARGIN_OFFSETS'
reports=[(p,json.loads(p.read_text())) for p in SESSION.glob('validation_*/verification.json')]
REPORT,r=sorted((p,r) for p,r in reports if r['status']==status)[-1]
assert len(r['builds'])==116 and r['audited_declarations']==725
assert r['new_audited_declarations']==39
for field in ['all_central_maximizers_localized_formalized','positive_limit_maximizers_eventually_interior_formalized',
 'actual_scalar_scaled_mean_limit_formalized','all_near_integer_tensors_total_margin_offsets_bounded_formalized',
 'finite_total_margin_offset_family_formalized']:
 assert r[field]
assert not r['full_tensor_norm_asymptotic_formalized']
assert not r['all_near_integer_tensors_central_balanced_formalized']
assert not r['finite_first_layer_profile_family_formalized']
assert all(b['elapsed_seconds']<590 for b in r['replay_batches'])
assert all(sha(REPO/p)==h for p,h in r['source_sha256'].items())
p=REPO/'reports/claims.json'
assert sha(p)==r['registry_before_sha256']
original=json.loads(p.read_text());registry=json.loads(p.read_text())
assert len(registry['claims'])==262 and len(registry['formal_verifications'])==12
entry_id='LEAN-MAXIMIZER-LOCALIZATION-MARGIN-OFFSETS-20261012'
entry={'id':entry_id,'status':status,'date':'2026-10-12','base_commit':r['base_commit'],
 'language':'Lean 4','lean':r['lean'],'mathlib_commit':r['dependencies']['mathlib'],
 'scope':'All central balanced tensor maximizers are localized in cubic coordinates '
 'with squared distance <=48*(2R/3)^2*(83165184/kappa)^2/q^4, under explicit '
 'positive central cell and bounded first-layer degree hypotheses. A strictly '
 'positive normalized central limit supplies a common positive cell bound and '
 'all maximizers eventually have cubic coordinates in (1/64,1]. The actual '
 'relaxation obeys 0<=lambda_q-q-5/8<=2/q and '
 'q*(lambda_q-q-5/8)->2025/16384. Every nonnegative tensor of positive mass n '
 'satisfies sum_i(d_i-n/16)^2<=32n*(norm(A)-n/16), zero margins included. '
 'For all natural q>=6 and every integer tensor within K/q^3 of lambda_q, '
 'the total-margin offsets have sum of squares <=832*(2+K)+25/4 and lie '
 'in a common finite integer family independent of q. This does not yet '
 'prove centrality, individual balancing or bounded first-layer profiles of '
 'all near integer tensors. Full stability, Taylor, extraction, recovery, '
 'tensor asymptotic limit, causal reduction and historical catchup stay open.',
 'modules':list(r['builds']),'audited_declarations':725,'new_audited_declarations':39,
 'allowed_logical_axioms':r['allowed_logical_axioms'],'new_axioms':False,'sorry':False,
 'native_decide':False,'remaining_obligations':r['remaining_obligations'],
 'novelty_established':False,'external_publication':False,
 'verification':str(REPORT.relative_to(REPO)),'verification_sha256':sha(REPORT),
 'source_manifest':r['source_sha256'],'elapsed_seconds':r['elapsed_seconds'],
 'replay_batches':r['replay_batches']}
entry.update({k:v for k,v in r.items() if k.endswith('_formalized')})
registry['formal_verifications'].append(entry)
rel=str(REPORT.relative_to(REPO))
title='Lean : localisation des maximiseurs et offsets des marges — 12 octobre 2026'
batches=' et '.join(f'{b["elapsed_seconds"]:.3f}s' for b in r['replay_batches'])
brief=(
 '**La localisation des maximiseurs et la première étape globale de stabilité sont compilées.** '
 'Pour un tenseur central équilibré à cellules ≥κq et profil borné par R, '
 'tout maximiseur est à distance O(q⁻²) du test scalaire en coordonnées '
 'cubiques, sans intériorité supposée. Une limite centrale strictement '
 'positive fournit la minoration uniforme et place finalement tous les '
 'maximiseurs dans le même domaine 1/64<p_ti≤1. Lean prouve aussi '
 '0≤λ_q−q−5/8≤2/q pour q≥6 et q(λ_q−q−5/8)→2025/16384.\n\n'
 'Pour tout tenseur réel non négatif de masse n>0, chaque mode satisfait '
 'Σ_i(d_i−n/16)²≤32n(ν(A)−n/16), marges nulles comprises. Donc, pour '
 'tout K≥0, tout entier q≥6 et tout A entier avec ν(A)−λ_q≤K/q³, '
 'Σ_i(d_i−q)²≤832(2+K)+25/4. Les tables des offsets de marges totales '
 'appartiennent à une famille finie commune, sans support central ou '
 'équilibre individuel supposés. Cette famille concerne les marges totales ; '
 'les profils de première couche restent à contrôler.\n\n'
 f'Le [rejeu intégral]({rel}) valide **116 modules, 725 déclarations auditées '
 f'dont 39 nouveaux théorèmes**, en deux lots bornés ({batches}). '
 'Chaque module est recompilé ; sources, objets et journaux sont contrôlés '
 'avant reprise et après chaque lot. Aucun avertissement, sorry ou nouvel '
 'axiome. Les155entrées du jalon précédent et les4976fichiers historiques '
 'protégés sont conservés. Treize jalons formels, toujours262affirmations scientifiques.\n\n'
 '**Le point2 complet reste ouvert.** Prochaines obligations : matrices de '
 'lissage finies, exclusion du mélange entre niveaux, centralité et équilibre '
 'de tous les tenseurs proches, bornitude des profils de première couche, '
 'Taylor, extraction et récupération pour la limite complète. Raccord causal, '
 'conséquences et rattrapage historique restent dans le périmètre. Manuscrit/PDF '
 'inchangés, priorité historique non établie ; tout local, sans commit ni publication.\n')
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
 'Manuscrit0.2 et PDF WSL20pages inchangés. Localisation de tous les maximiseurs '
 'sous les hypothèses centrales positives explicites, intériorité finale pour '
 'une limite positive, développement scalaire et bornitude des offsets de '
 'marges totales pour tous les tenseurs entiers proches sont compilés. '
 f'[Rejeu complet](../../{rel}) :116modules,725déclarations auditées,39nouvelles. '
 'La stabilité structurelle globale et la limite complète restent ouvertes ; tout local.\n')
p=REPO/'formal/degree_six/FORMALIZATION_PLAN.md';t=p.read_text()
old='| Stabilité de tous les quasi-minimiseurs et finitude des profils possibles | Ouvert |'
assert old in t
t=t.replace(old,
 '| Localisation de tous les maximiseurs à limite centrale positive | Compilé et audité : TensorMaximizerLocalization, TensorPositiveSequence ; constante κ construite depuis la limite, distance cubique O(q⁻²), intériorité finale uniforme |\n'
 '| Développement de λ_q autour de la moyenne q+5/8 | Compilé et audité : ScalarReferenceExpansion ; erreur≤2/q, limite q(λ_q−q−5/8)=2025/16384 |\n'
 '| Offsets des marges totales de tous les quasi-minimiseurs | Compilé et audité : TensorOneModeTest, MarginPerturbation, TensorMarginVariance, TensorNearMarginOffsets, NearMarginOffsetFamily ; famille finie commune pour tous les q≥6 et K≥0, sans centralité supposée |\n'
 '| Stabilité structurelle de tous les quasi-minimiseurs et finitude des profils de première couche | Partiel ; offsets totaux bornés. Matrices de lissage, séparation des niveaux, centralité, équilibre individuel et profils de première couche restent ouverts |')
t+='\nDernier jalon :'+REPORT.parent.name+' PASS,116modules,725déclarations auditées '+\
 'dont39nouveaux théorèmes. Localisation de tous les maximiseurs pour limite '+\
 'centrale positive et première étape globale de stabilité des marges closes. '+\
 'La structure centrale équilibrée de tous les tenseurs proches et les profils '+\
 'de première couche restent ouverts, avant Taylor, extraction, récupération '+\
 'et limite complète. Objectif intégral actif.\n'
updates[p]=t
for n in ['tensor_limit_obligations.md','stability_direct_next_steps.md']:
 p=SESSION/n;old=p.read_text();first,rest=old.split('\n',1)
 updates[p]=first+'\n\n## Frontière après le rejeu '+REPORT.parent.name+'\n\n'+\
 'La localisation de tous les maximiseurs en O(q⁻²), la minoration uniforme '+\
 'déduite d’une limite centrale positive et l’intériorité finale sont compilées. '+\
 'Le développement scalaire et l’étape des offsets de marges totales sont '+\
 'clos pour tous les tenseurs entiers proches, sans support central supposé. '+\
 'Les étapes restantes sont le lissage fini et la séparation des niveaux, '+\
 'la centralité et l’équilibre individuels, puis les profils de première couche, '+\
 'Taylor, extraction et récupération. Le plan antérieur est conservé ci-dessous.\n\n'+rest.lstrip('\n')
mods={'TensorMaximizerLocalization','ScalarReferenceExpansion','MarginPerturbation','TensorOneModeTest',
 'TensorMarginVariance','TensorNearMarginOffsets','NearMarginOffsetFamily','TensorPositiveSequence',
 'LocalizationStabilityAudit'}
attempts=[json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')
 if p.name.split('_DegreeSix_')[-1].split('.')[0] in mods]
stats={'attempts':len(attempts),'failed_attempts':sum(a['returncode']!=0 for a in attempts),
 'maximum_seconds':max(a['elapsed_seconds'] for a in attempts)}
p=SESSION/'session.md'
updates[p]=p.read_text()+'\n## Jalon : localisation et offsets des marges\n\n'+\
 brief.replace('(experiments/','(../../experiments/')+\
 '\nSources et journaux conservés : '+\
 f'{stats["attempts"]}tentatives dont{stats["failed_attempts"]}échecs ; '+\
 f'maximum{stats["maximum_seconds"]:.3f}s. Dix-huit générateurs et neuf '+\
 'dépendances figées contrôlés. Rejeu en deux commandes bornées : '+\
 '`timeout 590s python3 -B experiments/lean_global_20261012/verify_stability.py`, '+\
 'puis `--resume '+REPORT.parent.name+' '+r['phase1_sha256']+'`. '+\
 'Premier lot60modules, second56modules. Un processus Lean, deux threads. '+\
 'Les262affirmations scientifiques et les douze entrées formelles antérieures '+\
 'restent inchangées. La minoration par variance utilise un test polynomial '+\
 'explicite à un mode, sans importer la convexité différentiable de x^(3/2) '+\
 'au bord. L’identité scalaire divisée requiert explicitement t≥0 ; les '+\
 'tentatives insuffisamment typées et l’énoncé initial sans cette hypothèse '+\
 'ne sont pas validés et leurs journaux restent archivés. Objectif intégral '+\
 'actif, sans réseau, sous-agent, commit ou publication.\n'
baseline=json.loads((SESSION/'baseline_sha256.json').read_text())
allowed={'AGENTS.md','README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md',
 'manuscripts/degree_six/README.md','reports/claims.json'}
protected={p:h for p,h in baseline['files'].items() if p not in allowed}
assert all(sha(REPO/p)==h for p,h in protected.items())
registry_path=REPO/'reports/claims.json'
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
 'full_tensor_norm_asymptotic_formalized':False,'goal_complete':False,'no_commit':True,
 'registry_sha256':sha(registry_path),'replay_batches':r['replay_batches'],
 'source_sha256':{str(p.relative_to(REPO)):sha(p) for p in updates}}
(SESSION/'stability_final_integrity.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':status,'modules':len(r['builds']),'audited_declarations':725,
 'new_theorems':39,'formal_entries':len(actual['formal_verifications']),
 'replay_batches':r['replay_batches'],'elapsed_seconds':r['elapsed_seconds']},ensure_ascii=False))

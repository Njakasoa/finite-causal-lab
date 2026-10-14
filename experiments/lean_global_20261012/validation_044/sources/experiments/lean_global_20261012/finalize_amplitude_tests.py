#!/usr/bin/env python3
"""Record actual amplitude tests, preserving the full asymptotic objective."""
from pathlib import Path
import hashlib,json

SESSION=Path(__file__).resolve().parent
REPO=SESSION.parents[1]
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
STATUS='PASS_LEAN_ACTUAL_AMPLITUDE_TESTS_SINGULAR_CLUSTER_LOWER'
reports=[(p,json.loads(p.read_text())) for p in SESSION.glob('validation_*/verification.json')]
REPORT,r=sorted((p,r) for p,r in reports if r['status']==STATUS)[-1]
assert len(r['builds'])==162 and r['audited_declarations']==959 and r['new_audited_declarations']==48
assert not r['full_tensor_norm_asymptotic_formalized']
assert all(b['elapsed_seconds']<590 for b in r['replay_batches'])
assert all(sha(REPO/p)==h for p,h in r['source_sha256'].items())
registry_path=REPO/'reports/claims.json'
assert sha(registry_path)==r['registry_before_sha256']
original=json.loads(registry_path.read_text())
assert len(original['claims'])==262 and len(original['formal_verifications'])==16
entry_id='LEAN-ACTUAL-AMPLITUDE-TESTS-SINGULAR-CLUSTER-LOWER-20261012'
assert all(e['id']!=entry_id for e in original['formal_verifications'])
scope=(
 'Exact three-mode amplitude polynomial and cubic remainder, including the normalized-domain '
 'constraint. Actual cube mass inverse roots and their scaled corrections follow from cubic '
 'factorization. Three independent mode factors are multiplied exactly. Weighted centering '
 'constructs eventual admissible reference tests. Their scaled evaluations converge to '
 'gamma*objective for every centered potential along every diverging natural sequence or '
 'subsequence, for central balanced layer sequences with convergent scaled merged cells and '
 'first-layer profiles and an explicitly feasible limiting coupling. No positive limiting '
 'cell, inverse, Taylor-test limit or norm domination is assumed. The tests are dominated by '
 'the actual tensor norm; any finite actual norm-gap cluster bounds the full EReal energy. '
 'Compact extraction, limiting feasibility, upper bounds, recovery and the full minimum '
 'asymptotic limit remain open, together with causal reduction and historical catchup.')
entry={'id':entry_id,'status':STATUS,'date':'2026-10-12','base_commit':r['base_commit'],
 'language':'Lean 4','lean':r['lean'],'mathlib_commit':r['dependencies']['mathlib'],
 'scope':scope,'modules':list(r['builds']),'audited_declarations':959,'new_audited_declarations':48,
 'allowed_logical_axioms':r['allowed_logical_axioms'],'new_axioms':False,'sorry':False,
 'native_decide':False,'remaining_obligations':r['remaining_obligations'],
 'novelty_established':False,'external_publication':False,
 'verification':str(REPORT.relative_to(REPO)),'verification_sha256':sha(REPORT),
 'source_manifest':r['source_sha256'],'elapsed_seconds':r['elapsed_seconds'],
 'replay_batches':r['replay_batches'],'amplitude_test_scope':r['amplitude_test_scope']}
entry.update({k:v for k,v in r.items() if k.endswith('_formalized')})
registry=json.loads(registry_path.read_text()); registry['formal_verifications'].append(entry)
rel=str(REPORT.relative_to(REPO))
title='Lean : vrais tests asymptotiques et minoration des clusters — 12 octobre 2026'
batches=' et '.join(f'{b["elapsed_seconds"]:.3f} s' for b in r['replay_batches'])
brief=(
 '**Les vrais tests tensoriels et leur limite variationnelle sont compilés.** '
 'Une expansion exacte en amplitudes donne les termes linéaire, quadratique et le reste '
 'cubique. Le centrage pondéré et trois normalisations indépendantes construisent des '
 'tests finalement admissibles. La correction de chaque normalisateur provient de '
 'N³U=1, sans dérivée supposée. Pour toute suite centrale équilibrée dont les cellules '
 'fusionnées divisées par q et les profils de première couche convergent vers un '
 'couplage explicitement faisable C et un profil δ, et tout potentiel centré p, '
 'les valeurs des tests multipliées par q³ convergent vers γ·objective(C,δ,p), '
 'γ=2025/524288. Les tests sont effectivement dominés par la vraie norme. '
 'Tout cluster fini L de q³(ν(A_q)−λ_q) impose energy(C,δ)≤L/γ dans EReal, '
 'y compris lorsque C est singulier ou comporte des cellules nulles. '
 'Le résultat vaut le long de toute suite naturelle divergente, sous-suites comprises.\n\n'
 f'Le [rejeu intégral]({rel}) valide **162 modules et 959 déclarations auditées, '
 f'dont 48 nouveaux théorèmes**, en deux lots bornés ({batches}). '
 'Aucun avertissement, sorry, admit ou nouvel axiome. Les221entrées du jalon013 '
 'et les4976fichiers historiques protégés sont conservés. Dix-sept jalons formels, '
 'toujours262affirmations scientifiques.\n\n'
 '**Le point2 complet reste ouvert.** La faisabilité du couplage limite est encore '
 'une hypothèse explicite du théorème de cluster ; les suites ne sont pas encore '
 'extraites des vrais minimiseurs. Restent extraction compacte, faisabilité des '
 'couplages et profils limites, majoration asymptotique à limite positive, '
 'correspondance hessienne, récupération entière et limite complète sur q≡7mod45. '
 'Le raccord causal, les conséquences et le rattrapage historique restent dans '
 'le périmètre. Manuscrit/PDF inchangés, priorité historique non établie ; '
 'objectif intégral actif, tout local, sans commit ni publication.\n')
updates={}
def prepend(path,text):
 old=path.read_text(); assert title not in old
 first,rest=old.split('\n',1)
 updates[path]=first+'\n\n## '+title+'\n\n'+text+'\n'+rest.lstrip('\n')
for name in ['README.md','STATE.md','RESEARCH_QUESTION.md']: prepend(REPO/name,brief)
prepend(REPO/'formal/degree_six/README.md',brief.replace('(experiments/','(../../experiments/'))
prepend(REPO/'reports/lab_status_20261012.md',brief.replace('(experiments/','(../experiments/'))
prepend(REPO/'manuscripts/degree_six/README.md',
 'Manuscrit0.2 et PDF WSL20pages inchangés. Les tests tensoriels normalisés '
 'sont construits ; leurs limites γ·objective et leur domination par la vraie '
 'norme sont démontrées, même à couplage limite singulier. '
 f'[Rejeu](../../{rel}) :162modules,959déclarations,48nouveaux théorèmes. '
 'Faisabilité limite, extraction, majoration et récupération restent ouvertes. Tout local.\n')
p=REPO/'formal/degree_six/FORMALIZATION_PLAN.md'; t=p.read_text()
old='| Dérivées et Taylor uniformes pour les tenseurs réels du problème | Polynôme limite compilé ; estimations ouvertes |'
assert old in t
t=t.replace(old,
 '| Expansion exacte des vrais tenseurs en amplitudes et reste cubique | Compilé et audité : TensorAmplitudePolynomial, TensorAmplitudeTestLimit ; identité exacte, contrainte des cubes et reste cubique explicite |\n'
 '| Normalisation indépendante des vrais tests et correction asymptotique | Compilé et audité : CubeNormalizerLimit, TensorAmplitudeCentering, TensorAmplitudeTestNormalization ; admissibilité déduite, correction du produit de trois facteurs démontrée |\n'
 '| Limites scalaires et résidu stationnaire dans les tests | Compilé et audité : ReferenceAmplitudeLimits ; cubes et produits→1/16, q·résidu→−(45/2048)δ, sous-suites divergentes incluses |\n'
 '| Dérivées/hessienne et contrôle supérieur des maximiseurs | Ouvert ; l’expansion polynomiale fournit une voie exacte pour les restes, mais la majoration des vrais maximiseurs reste à raccorder |')
old='| Minoration variationnelle sans hypothèses analytiques importées | Raccord conditionnel compilé ; application ouverte |'
assert old in t
t=t.replace(old,
 '| Minoration variationnelle par les vrais tests | Compilé et audité : AmplitudeEnergyPolynomial, CentralAmplitudeLowerTests ; γ exact, tests et domination démontrés, energy(C,δ)≤L/γ pour tout cluster fini ; faisabilité de C, convergence et équilibre centraux explicites, extraction depuis les minimiseurs ouverte |')
t+='\nDernier jalon : '+REPORT.parent.name+' PASS,162modules,959déclarations dont48nouveaux théorèmes. Tests inférieurs effectifs clos, sans hypothèse de Taylor ou de domination. Faisabilité limite, extraction, majoration et récupération restent ouvertes ; objectif intégral actif.\n'
updates[p]=t
modules={'TensorAmplitudePolynomial','CubeNormalizerLimit','ReferenceAmplitudeLimits','TensorAmplitudeCentering',
 'TensorAmplitudeTestNormalization','TensorAmplitudeTestLimit','AmplitudeEnergyPolynomial','CentralAmplitudeLowerTests','AmplitudeTestsAudit'}
attempts=[json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')
 if p.name.split('_DegreeSix_')[-1].split('.')[0] in modules]
stats={'attempts':len(attempts),'failed_attempts':sum(a['returncode']!=0 for a in attempts),
 'maximum_seconds':max(a['elapsed_seconds'] for a in attempts)}
p=SESSION/'session.md'
updates[p]=p.read_text()+'\n## Jalon : vrais tests inférieurs et clusters singuliers\n\n'+brief.replace('(experiments/','(../../experiments/')+f'\nTentatives archivées : {stats["attempts"]}, dont {stats["failed_attempts"]} échecs ; maximum {stats["maximum_seconds"]:.3f}s. Les erreurs de sommes, fonctions point par point, constantes implicites, nom d’énergie et avertissements intermédiaires sont conservés avec sources et empreintes. Vingt-deux générateurs et neuf dépendances figées contrôlés. Rejeu : `timeout 590s python3 -B experiments/lean_global_20261012/verify_amplitude_tests.py`, puis `--resume '+REPORT.parent.name+' '+r['phase1_sha256']+'`. Chaque lot reste sous590s ; la somme des lots dépasse dix minutes. Un processus Lean au rejeu, au plus deux pendant le développement, deux threads par processus. Revue locale de l’auteur, sans revue indépendante revendiquée. Aucun réseau, sous-agent, commit ou publication. Le tour précédent était un contrôle ciblé d’un bloc déjà acquis ; ce tour ferme les obligations de construction, limite et domination des tests inférieurs.\n'
baseline=json.loads((SESSION/'baseline_sha256.json').read_text())
allowed={'AGENTS.md','README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md',
 'manuscripts/degree_six/README.md','reports/claims.json'}
protected={p:h for p,h in baseline['files'].items() if p not in allowed}
assert all(sha(REPO/p)==h for p,h in protected.items())
registry_path.write_text(json.dumps(registry,ensure_ascii=False,indent=2)+'\n')
for p,t in updates.items(): p.write_text(t)
actual=json.loads(registry_path.read_text())
for f in ['claims','external_source_audits','manuscript_drafts','manuscript_outputs']: assert actual[f]==original[f]
assert actual['formal_verifications'][:-1]==original['formal_verifications']
assert all(sha(REPO/p)==h for p,h in protected.items())
assert all(sha(REPO/p)==h for p,h in r['source_sha256'].items())
integrity={'status':STATUS,'verification':rel,'formal_entry':entry_id,'historical_protected':len(protected),
 'historical_sources_unchanged':True,'previous_milestone_inputs_preserved':r['previous_milestone_inputs_preserved'],
 'registry_prior_entries_preserved':True,'development_attempts':stats,'goal_complete':False,'no_commit':True,
 'full_tensor_norm_asymptotic_formalized':False,'registry_sha256':sha(registry_path),'replay_batches':r['replay_batches'],
 'source_sha256':{str(p.relative_to(REPO)):sha(p) for p in updates}}
(SESSION/'amplitude_tests_final_integrity.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':STATUS,'modules':162,'audited_declarations':959,'new_theorems':48,
 'formal_entries':len(actual['formal_verifications']),'elapsed_seconds':r['elapsed_seconds']},ensure_ascii=False))

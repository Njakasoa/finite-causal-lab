#!/usr/bin/env python3
"""Record the fully replayed tensor-object milestone without closing the goal."""
from pathlib import Path
import hashlib
import json
SESSION = Path('/home/njakasoa/.openclaw/workspace/projects/github/finite-causal-lab/experiments/lean_global_20261012')
REPO = SESSION.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
status = 'PASS_LEAN_TENSOR_DOMAINS_MINIMA_SCALAR_MAXIMIZER'
reports = []
for p in SESSION.glob('validation_*/verification.json'):
    d = json.loads(p.read_text())
    if d['status'] == status:
        reports.append((p, d))
assert reports, 'No completed tensor-object replay'
REPORT, report = sorted(reports)[-1]
assert len(report['builds']) == 71
assert report['audited_declarations'] == 500
assert report['new_audited_declarations'] == 84
assert report['actual_integer_and_relaxed_minima_attained_formalized']
assert report['constructed_scalar_parameter_slope_limit_formalized']
assert not report['actual_relaxation_scalar_formula_formalized']
assert not report['general_cp_iff_formalized']
assert not report['full_tensor_norm_asymptotic_formalized']
assert all(sha(REPO / p) == h for p, h in report['source_sha256'].items())
registry_path = REPO / 'reports/claims.json'
assert sha(registry_path) == report['registry_before_sha256']
original = json.loads(registry_path.read_text())
registry = json.loads(registry_path.read_text())
assert len(registry['claims']) == 262 and len(registry['formal_verifications']) == 6
entry_id = 'LEAN-TENSOR-DOMAINS-MINIMA-SCALAR-MAXIMIZER-20261012'
entry = {
    'id': entry_id, 'status': status, 'date': '2026-10-12',
    'base_commit': report['base_commit'], 'language': 'Lean 4', 'lean': report['lean'],
    'mathlib_commit': report['dependencies']['mathlib'],
    'scope': 'Actual nonnegative multilinear l3 norm on three independent vectors; '
             'compact norm domain and attained maximum; coefficient continuity; '
             'natural tensor mass domain and real relaxation retaining integral margins; '
             'attained integer and relaxed minima, relaxed <= integer; unique constructed '
             'positive scalar maximizer for q>=6 and q(t_q-1)->45/128 without assumed '
             'stationarity; CP integer-plan bridge to actual tensors; norm margin bound; '
             'central reference tensor feasible and actual relaxed minimum <= q+1. '
             'No identification of actual relaxation minimum with the scalar maximum; '
             'general CP, full tensor limit, causal reduction and historical catchup open.',
    'modules': list(report['builds']),
    'audited_declarations': report['audited_declarations'],
    'new_audited_declarations': report['new_audited_declarations'],
    'allowed_logical_axioms': report['allowed_logical_axioms'],
    'new_axioms': False, 'sorry': False, 'native_decide': False,
    'global_pb_formalized': True,
    'actual_tensor_domains_and_extrema_formalized': True,
    'constructed_scalar_parameter_slope_limit_formalized': True,
    'actual_relaxation_scalar_formula_formalized': False,
    'general_cp_iff_formalized': False,
    'full_tensor_norm_asymptotic_formalized': False,
    'remaining_obligations': report['remaining_obligations'],
    'novelty_established': False, 'external_publication': False,
    'verification': str(REPORT.relative_to(REPO)), 'verification_sha256': sha(REPORT),
    'source_manifest': report['source_sha256'], 'elapsed_seconds': report['elapsed_seconds']}
registry['formal_verifications'].append(entry)
report_rel = str(REPORT.relative_to(REPO))
title = 'Lean : véritables minima tensoriels et maximiseur scalaire — 12 octobre 2026'
brief = (
    'La norme multilinéaire ℓ3 porte désormais sur trois vecteurs indépendants ; '
    'son maximum est atteint et continu en les4096coefficients. Les véritables '
    'domaines entiers de masse16q+10 et leur relaxation conservant les marges '
    'entières ont des minima atteints, avec λ_q≤M_q. Les plans CP sont reliés '
    'à ces tenseurs. Le maximiseur scalaire est construit, unique et global '
    'pour q≥6 ; Lean prouve q(t_q−1)→45/128 sans supposer sa stationnarité. '
    'Le tenseur central de référence est admissible et donne λ_q≤q+1.\n\n'
    f'Le [rejeu intégral]({report_rel}) passe en {report["elapsed_seconds"]:.3f}s : '
    '**71modules,500déclarations auditées dont84nouveaux théorèmes**, sans '
    'avertissement,sorry ni nouvel axiome. Les78entrées du jalon PB et les4976 '
    'fichiers historiques protégés restent inchangés. Le registre contient '
    'sept jalons formels et toujours262affirmations scientifiques.\n\n'
    '**La formule identifiant le vrai minimum relaxé au maximum scalaire reste '
    'à démontrer.** CP général, majorant entier en q⁻³, courbure, stabilité, '
    'Taylor, récupération, limite complète, raccord causal et rattrapage '
    'historique restent ouverts. Prochaine étape : contraction lors de '
    'l’équilibrage des marges et réduction de la relaxation aux deux couches. '
    'Manuscrit/PDF inchangés, priorité historique non établie ; objectif actif, '
    'tout local, sans commit ni publication.\n')
updates = {}
def prepend(path, text):
    old = path.read_text()
    assert title not in old
    first, rest = old.split('\n', 1)
    updates[path] = first+'\n\n## '+title+'\n\n'+text+'\n'+rest.lstrip('\n')
for name in ['README.md', 'STATE.md', 'RESEARCH_QUESTION.md']:
    prepend(REPO / name, brief)
prepend(REPO / 'formal/degree_six/README.md', brief.replace('(experiments/', '(../../experiments/'))
prepend(REPO / 'manuscripts/degree_six/README.md',
    'Manuscrit et PDF inchangés. Le compagnon Lean définit les véritables minima '
    'tensoriels, prouve leur atteinte et construit le maximiseur scalaire avec '
    'q(t_q−1)→45/128. Rejeu :71modules,500déclarations auditées. '
    'L’identité entre relaxation et formule scalaire, CP général et la limite '
    f'complète restent ouverts. Voir [validation](../../{report_rel}) et '
    '[plan](../../formal/degree_six/FORMALIZATION_PLAN.md). Tout reste local.\n')
prepend(REPO / 'reports/lab_status_20261012.md', brief.replace('(experiments/', '(../experiments/')+
    '\nCe jalon remplace la frontière des compilations individuelles du bilan '
    'précédent : TensorReference095 est corrigé et tous les nouveaux modules '
    'sont désormais inclus dans le rejeu intégral et l’audit des axiomes. '
    'Les checkpoints antérieurs et leurs échecs sont conservés.\n')
plan = REPO / 'formal/degree_six/FORMALIZATION_PLAN.md'
t = plan.read_text()
old = '| Définir norme ℓ3, domaine entier, relaxation et minima | Ouvert |'
assert old in t
t = t.replace(old, '| Définir norme ℓ3, domaine entier, relaxation et minima | Compilé et audité : TensorNorm, TensorContinuity, TensorDomains, TensorMinima ; maxima et minima atteints, marges entières préservées, λ_q≤M_q |')
old = '| Caractériser le maximiseur scalaire réel et le relier au raccord `45/128` | Raccord sous stationnarité compilé ; caractérisation ouverte |'
assert old in t
t = t.replace(old, '| Caractériser le maximiseur scalaire réel et le relier au raccord `45/128` | Compilé et audité : ScalarMaximum, ScalarParameter ; existence, unicité, maximum global et limite de la suite construite sans stationnarité supposée |\n| Identifier le vrai minimum relaxé au quotient scalaire | Ouvert ; borne λ_q≤q+1 compilée dans TensorReference, aucune égalité supposée |\n| Raccorder les plans entiers CP aux véritables tenseurs et contrôler la norme par les marges | Compilé et audité : TensorPlanBridge, TensorBounds |')
t += ('\nDernier jalon :'+REPORT.parent.name+' PASS,71modules,500déclarations auditées '
      'dont84nouveaux théorèmes. Les objets et extrema du point2 sont définis et '
      'compilés ; le point2 complet reste ouvert. Prochaine étape : contraction '
      'de la norme sous équilibrage et identification du minimum relaxé au '
      'quotient scalaire. Les bornes d’ordre q⁻³, la stabilité, Taylor, la '
      'récupération et le reste du rattrapage demeurent des obligations.\n')
updates[plan] = t
obligations = SESSION / 'tensor_limit_obligations.md'
t = obligations.read_text()
t = t.replace('Plan de travail local, sans nouvelle affirmation scientifique ni preuve compilée.',
    'Plan de travail local ; les obligations closes sont distinguées de celles encore ouvertes.')
t += ('\n## Objets et extrema désormais compilés et audités\n\n'
      'Validation'+REPORT.parent.name.split('_')[1]+' passe :71modules,500déclarations '
      'dont84nouveaux théorèmes. Les étapes1et2 sont compilées et auditées : '
      'norme sur trois vecteurs indépendants, continuité, domaines exacts, '
      'compacité, minima atteints, maximiseur scalaire construit et raccord '
      '45/128. Les plans CP donnent de vrais tenseurs entiers ; le tenseur '
      'central de référence est admissible et donne λ_q≤q+1. L’étape3 '
      '(λ_q=scalarReference) demeure ouverte ; elle ne découle pas de la seule '
      'stationnarité scalaire. Étapes4à9 et rattrapage au-delà de D6 restent '
      'ouverts. Aucun nouveau résultat scientifique historique ajouté.\n')
updates[obligations] = t
attempts = [json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')
            if int(p.name.split('_')[1]) >= 79]
stats = {'attempts': len(attempts), 'failed_attempts': sum(a['returncode'] != 0 for a in attempts),
         'maximum_seconds': max(a['elapsed_seconds'] for a in attempts)}
p = SESSION / 'session.md'
updates[p] = p.read_text()+('\n## Jalon tensoriel : domaines, minima et maximiseur scalaire\n\n'+
    brief.replace('(experiments/', '(../../experiments/')+
    '\nLa correction TensorReference déplie explicitement referenceTensor, '
    'mergedTensor et referenceLayers avant la preuve de positivité de la somme. '
    'L’échec094 est conservé ; essai095 réussi. Depuis079 : '
    f'{stats["attempts"]}tentatives, dont{stats["failed_attempts"]}échecs ; '
    f'maximum{stats["maximum_seconds"]:.3f}s. Les sources, commandes, sorties '
    'et empreintes sont archivées. Douze générateurs, neuf dépendances figées '
    'et les4976fichiers protégés sont vérifiés.\n\n'
    'Commande : `timeout 590s python3 -B experiments/lean_global_20261012/'
    'verify_tensor_objects.py > experiments/lean_global_20261012/'
    'tensor_objects_replay.log 2>&1`. Un processus Lean au rejeu, deux threads, '
    'plafond540s par commande. Les262affirmations et toutes les entrées '
    'préexistantes du registre sont conservées ; septième jalon formel distinct. '
    'Objectif intégral actif, aucun accès réseau, sous-agent, commit ou publication.\n')
baseline = json.loads((SESSION / 'baseline_sha256.json').read_text())
allowed = {'AGENTS.md', 'README.md', 'STATE.md', 'RESEARCH_QUESTION.md',
           'formal/degree_six/README.md', 'manuscripts/degree_six/README.md', 'reports/claims.json'}
protected = {p:h for p,h in baseline['files'].items() if p not in allowed}
assert all(sha(REPO / p) == h for p,h in protected.items())
registry_path.write_text(json.dumps(registry, ensure_ascii=False, indent=2)+'\n')
for p, text in updates.items():
    p.write_text(text)
actual = json.loads(registry_path.read_text())
for field in ['claims','external_source_audits','manuscript_drafts','manuscript_outputs']:
    assert actual[field] == original[field]
assert actual['formal_verifications'][:-1] == original['formal_verifications']
assert all(sha(REPO / p) == h for p,h in protected.items())
assert all(sha(REPO / p) == h for p,h in report['source_sha256'].items())
integrity = {'status':status,'verification':report_rel,'historical_protected':len(protected),
    'previous_milestone_inputs_preserved':report['previous_milestone_inputs_preserved'],
    'registry_prior_entries_preserved':True,'formal_entry':entry_id,'development_attempts':stats,
    'actual_tensor_domains_and_extrema_formalized':True,
    'actual_relaxation_scalar_formula_formalized':False,'general_cp_iff_formalized':False,
    'full_tensor_norm_asymptotic_formalized':False,'goal_complete':False,'no_commit':True,
    'source_sha256':{str(p.relative_to(REPO)):sha(p) for p in updates},
    'registry_sha256':sha(registry_path)}
(SESSION / 'tensor_objects_final_integrity.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':status,'modules':len(report['builds']),
    'audited_declarations':report['audited_declarations'],'new_theorems':report['new_audited_declarations'],
    'formal_entries':len(actual['formal_verifications']),'elapsed_seconds':report['elapsed_seconds']},ensure_ascii=False))

#!/usr/bin/env python3
"""Register compiled independent tester reduction while retaining the full goal."""
from pathlib import Path
import hashlib
import json
import subprocess

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
STATUS = 'PASS_LEAN_INDEPENDENT_TESTER_DETERMINISTIC_REDUCTION'
reports = [(p, json.loads(p.read_text())) for p in SESSION.glob('validation_*/verification.json')]
REPORT, r = sorted((p, v) for p, v in reports if v['status'] == STATUS)[-1]
assert len(r['builds']) == 204 and r['audited_declarations'] == 1125
assert r['new_audited_declarations'] == 34
assert r['independent_seeded_policy_behavioral_reduction_formalized']
assert r['seeded_behavioral_deterministic_worst_case_equality_formalized']
assert not r['causal_operational_spectral_reduction_formalized']
assert not r['operational_success_inverse_cube_limits_formalized']
assert all(b['elapsed_seconds'] < 590 for b in r['replay_batches'])
assert all(sha(REPO / p) == h for p, h in r['source_sha256'].items())
assert subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=REPO, text=True).strip() == r['base_commit']
registry_path = REPO / 'reports/claims.json'
assert sha(registry_path) == r['registry_before_sha256']
original = json.loads(registry_path.read_text())
assert original == json.loads((SESSION / 'policy_mixture_registry_before.json').read_text())
assert len(original['claims']) == 262 and len(original['formal_verifications']) == 21
entry_id = 'LEAN-INDEPENDENT-TESTER-REDUCTION-20261013'
assert all(e['id'] != entry_id for e in original['formal_verifications'])
rel = str(REPORT.relative_to(REPO))
entry = {
    'id': entry_id, 'status': STATUS, 'date': '2026-10-13', 'base_commit': r['base_commit'],
    'language': 'Lean 4', 'lean': r['lean'], 'mathlib_commit': r['dependencies']['mathlib'],
    'scope': r['tester_randomization_scope'], 'modules': list(r['builds']),
    'audited_declarations': 1125, 'new_audited_declarations': 34,
    'allowed_logical_axioms': r['allowed_logical_axioms'],
    'new_axioms': False, 'sorry': False, 'native_decide': False,
    'remaining_obligations': r['remaining_obligations'], 'novelty_established': False,
    'external_publication': False, 'verification': rel, 'verification_sha256': sha(REPORT),
    'source_manifest': r['source_sha256'], 'elapsed_seconds': r['elapsed_seconds'],
    'replay_batches': r['replay_batches'], 'tester_randomization_scope': r['tester_randomization_scope']}
entry.update({k: v for k, v in r.items() if k.endswith('_formalized')})
registry = json.loads(registry_path.read_text())
registry['formal_verifications'].append(entry)
title = 'Lean : graines indépendantes et testeur déterministe maximal — 13 octobre 2026'
batches = ' et '.join(f'{b["elapsed_seconds"]:.3f} s' for b in r['replay_batches'])
brief = (
    '**La réduction exacte des testeurs est compilée.** Pour toute politique comportementale '
    'à trois tours, Lean construit une loi sur les tables déterministes, dépendant seulement '
    'de cette politique. Pour toute machine et tout label, le transcript complet est '
    'exactement le mélange de ses transcripts déterministes selon cette même loi. '
    'Les tables incluent tous les historiques, même ceux de probabilité nulle.\n\n'
    'Une exécution explicite conserve la graine privée finie dans la mémoire du testeur, '
    'avec indépendance vis-à-vis de l’initialisation et des tirages de la machine. '
    'Tout espace probabilisé de graine, même infini, est également couvert pour un '
    'programme vers les tables dont toutes les fibres sont mesurables : la loi projetée '
    'et l’identité intégrale des probabilités de transcript sont démontrées. '
    'La machine reçoit toujours seulement temps, état et action.\n\n'
    'Pour tout q naturel, y compris 0, et toute machine D6 à seize états, '
    '**sup comportemental = maximum déterministe = sup des programmes à graine '
    'indépendante**, pour tout espace probabilisé fixé. Un label et une table '
    'déterministe atteignent la valeur ; une graine constante les réalise. '
    'Il s’agit d’une égalité des erreurs maximales, sans construction revendiquée '
    'd’une politique comportementale équivalente à chaque mélange fixé.\n\n'
    f'Le [rejeu intégral]({rel}) valide **204 modules et 1125 déclarations auditées, '
    f'dont 34 nouveaux théorèmes**, en deux lots bornés ({batches}). '
    'Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. '
    'Les 292 entrées du jalon018 et les 4976 fichiers historiques protégés sont '
    'conservés. Vingt-deux jalons formels ; toujours 262 affirmations scientifiques.\n\n'
    '**La réduction spectrale opérationnelle reste ouverte.** Restent forme normale '
    'causale, optimalité spectrale avec composantes et zéros, transport des actions '
    'et identification ε_q=1−M_q⁻³, dérivées/hessienne explicites, conséquences '
    'arithmétiques/de rigidité et rattrapage exhaustif des affirmations historiques. '
    'Courbure au bord, majorant universel q⁻³, PB global D6 et vraie limite D6 '
    'restent compilés. Objectif intégral actif ; manuscrit/PDF inchangés, '
    'priorité historique non établie. Tout local, sans commit ni publication.\n')
updates = {}
def prepend(path, text):
    old = path.read_text()
    assert title not in old
    first, rest = old.split('\n', 1)
    updates[path] = first + '\n\n## ' + title + '\n\n' + text + '\n' + rest.lstrip('\n')
for name in ['README.md', 'STATE.md', 'RESEARCH_QUESTION.md']:
    prepend(REPO / name, brief)
prepend(REPO / 'formal/degree_six/README.md', brief.replace('(experiments/', '(../../experiments/'))
prepend(REPO / 'reports/lab_status_20261012.md', brief.replace('(experiments/', '(../experiments/'))
prepend(REPO / 'manuscripts/degree_six/README.md',
    'Manuscrit 0.2 et PDF WSL de 20 pages inchangés. La réduction des testeurs '
    'est compilée ; l’interprétation causale des limites inverses cubiques attend '
    'encore la forme normale et la réduction spectrale. Aucune publication.\n\n' +
    brief.replace('(experiments/', '(../../experiments/'))
prepend(SESSION / 'tensor_limit_obligations.md', brief.replace('(experiments/', '(../../experiments/'))
p = REPO / 'formal/degree_six/FORMALIZATION_PLAN.md'
updates[p] = p.read_text() + (
    '\n## ' + title + '\n\n' + brief.replace('(experiments/', '(../../experiments/') +
    '\n| Obligation | État |\n|---|---|\n'
    '| Tables aléatoires et marginales | Compilé : FiniteDistributionCalculus, FiniteTableLaw |\n'
    '| Mélange commun des transcripts comportementaux | Compilé : CausalTableExecution, CausalPolicyMixture ; loi indépendante de la machine et du label |\n'
    '| Exécution à graine persistante finie | Compilé : FiniteSeededTester ; aucune mémoire ajoutée à la machine |\n'
    '| Graine sur espace probabilisé quelconque | Compilé : FiniteMeasureProjection, MeasurableSeededTester ; fibres mesurables explicites, identité intégrale |\n'
    '| Égalité des erreurs maximales et atteinte déterministe D6 | Compilé : CausalDeterministicReduction ; tout q, toute machine, tout espace de graine indépendant |\n'
    '| Représentant comportemental de chaque mélange fixé | Non construit ; non requis pour l’égalité des valeurs maximales démontrée |\n'
    '| Forme normale, formule spectrale et ε_q=1−M_q⁻³ | Ouvert ; prochaine obligation opérationnelle |\n')
modules = {'FiniteDistributionCalculus', 'FiniteTableLaw', 'CausalTableExecution',
           'CausalPolicyMixture', 'FiniteSeededTester', 'FiniteMeasureProjection',
           'MeasurableSeededTester', 'CausalDeterministicReduction', 'PolicyMixtureAudit'}
attempts = [json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')
            if p.name.split('_DegreeSix_')[-1].split('.')[0] in modules]
stats = {'attempts': len(attempts), 'failed_attempts': sum(a['returncode'] != 0 for a in attempts),
         'maximum_seconds': max(a['elapsed_seconds'] for a in attempts)}
p = SESSION / 'session.md'
updates[p] = p.read_text() + '\n## Jalon : réduction exacte des testeurs indépendants\n\n' + brief.replace('(experiments/', '(../../experiments/') + (
    f'\nTentatives archivées : {stats["attempts"]}, dont {stats["failed_attempts"]} échecs ; '
    f'maximum {stats["maximum_seconds"]:.3f}s. Sources et journaux des erreurs conservés : '
    'orientation des égalités de Dirac, inférence des produits finis, instances '
    'DecidableEq incompatibles, buts alpha équivalents, réécritures dépendantes et '
    'ancienne notation dépréciée de somme d’intégrales. La tentative357 a été '
    'interrompue après147,706s pour diagnostiquer une inférence de sous-type ; '
    'le profil358 a permis d’ajouter l’annotation explicite requise. Les placeholders d’élaboration '
    'dans les journaux échoués ne sont pas des preuves acceptées. '
    'Une compilation dépendante a été lancée prématurément : tentative342 de '
    'CausalTableExecution, échouée sur un objet absent. L’incident et ses empreintes '
    'sont conservés dans policy_mixture_dependency_order_issue.json. Les dépendances '
    'ont ensuite été compilées proprement avant le rejeu intégral séquentiel. '
    'Vingt-sept générateurs et neuf dépendances figées contrôlés. Commandes : '
    '`timeout 590s python3 -B experiments/lean_global_20261012/verify_policy_mixture.py`, '
    'puis `--resume ' + REPORT.parent.name + ' ' + r['phase1_sha256'] + '`. '
    'Chaque lot reste sous 590s ; leur somme peut dépasser dix minutes. Un processus '
    'Lean à la fois, deux threads, timeout540s par compilation. Revue de l’auteur ; '
    'aucune revue indépendante revendiquée. Aucun réseau, sous-agent, commit ou publication.\n')
baseline = json.loads((SESSION / 'baseline_sha256.json').read_text())
allowed = {'AGENTS.md', 'README.md', 'STATE.md', 'RESEARCH_QUESTION.md',
           'formal/degree_six/README.md', 'manuscripts/degree_six/README.md', 'reports/claims.json'}
protected = {p: h for p, h in baseline['files'].items() if p not in allowed}
assert all(sha(REPO / p) == h for p, h in protected.items())
registry_path.write_text(json.dumps(registry, ensure_ascii=False, indent=2) + '\n')
for p, t in updates.items():
    p.write_text(t)
actual = json.loads(registry_path.read_text())
for f in original:
    if f != 'formal_verifications':
        assert actual[f] == original[f]
assert actual['formal_verifications'][:-1] == original['formal_verifications']
assert all(sha(REPO / p) == h for p, h in protected.items())
assert all(sha(REPO / p) == h for p, h in r['source_sha256'].items())
tracked = list(updates) + [SESSION / 'policy_mixture_construction_review.md', SESSION / 'policy_mixture_next_steps.md']
integrity = {
    'status': STATUS, 'verification': rel, 'formal_entry': entry_id,
    'historical_protected': len(protected), 'historical_sources_unchanged': True,
    'previous_milestone_inputs_preserved': r['previous_milestone_inputs_preserved'],
    'registry_prior_entries_preserved': True, 'development_attempts': stats,
    'goal_complete': False, 'no_commit': True,
    'independent_tester_worst_case_reduction_formalized': True,
    'operational_success_inverse_cube_limits_formalized': False,
    'registry_sha256': sha(registry_path), 'replay_batches': r['replay_batches'],
    'source_sha256': {str(p.relative_to(REPO)): sha(p) for p in tracked}}
(SESSION / 'policy_mixture_final_integrity.json').write_text(json.dumps(integrity, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'status': STATUS, 'modules': 204, 'audited_declarations': 1125,
                  'new_theorems': 34, 'formal_entries': len(actual['formal_verifications']),
                  'elapsed_seconds': r['elapsed_seconds']}, ensure_ascii=False))

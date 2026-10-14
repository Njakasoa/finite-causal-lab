#!/usr/bin/env python3
"""Register tensor inverse-cube limits and causal foundations; retain full scope."""
from pathlib import Path
import hashlib
import json
import subprocess

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
STATUS = 'PASS_LEAN_INVERSE_CUBE_LIMITS_CAUSAL_CONTRACT'
reports = [(p, json.loads(p.read_text())) for p in SESSION.glob('validation_*/verification.json')]
REPORT, r = sorted((p, r) for p, r in reports if r['status'] == STATUS)[-1]
assert len(r['builds']) == 195 and r['audited_declarations'] == 1091 and r['new_audited_declarations'] == 35
assert r['full_tensor_norm_asymptotic_formalized'] and r['actual_inverse_cube_full_class_limits_formalized']
assert r['sixteen_state_operational_minimax_defined_formalized']
assert not r['causal_operational_spectral_reduction_formalized']
assert not r['operational_success_inverse_cube_limits_formalized']
assert not r['independent_seeded_policy_behavioral_reduction_formalized']
assert all(b['elapsed_seconds'] < 590 for b in r['replay_batches'])
assert all(sha(REPO / p) == h for p, h in r['source_sha256'].items())
assert subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=REPO, text=True).strip() == r['base_commit']
registry_path = REPO / 'reports/claims.json'
assert sha(registry_path) == r['registry_before_sha256']
original = json.loads(registry_path.read_text())
assert len(original['claims']) == 262 and len(original['formal_verifications']) == 20
entry_id = 'LEAN-INVERSE-CUBE-LIMITS-CAUSAL-CONTRACT-20261013'
assert all(e['id'] != entry_id for e in original['formal_verifications'])
rel = str(REPORT.relative_to(REPO))
entry = {
    'id': entry_id, 'status': STATUS, 'date': '2026-10-13', 'base_commit': r['base_commit'],
    'language': 'Lean 4', 'lean': r['lean'], 'mathlib_commit': r['dependencies']['mathlib'],
    'scope': r['inverse_cube_scope'] + ' ' + r['causal_contract_scope'], 'modules': list(r['builds']),
    'audited_declarations': 1091, 'new_audited_declarations': 35,
    'allowed_logical_axioms': r['allowed_logical_axioms'],
    'new_axioms': False, 'sorry': False, 'native_decide': False,
    'remaining_obligations': r['remaining_obligations'], 'novelty_established': False,
    'external_publication': False, 'verification': rel, 'verification_sha256': sha(REPORT),
    'source_manifest': r['source_sha256'], 'elapsed_seconds': r['elapsed_seconds'],
    'replay_batches': r['replay_batches'], 'inverse_cube_scope': r['inverse_cube_scope'],
    'causal_contract_scope': r['causal_contract_scope']}
entry.update({k: v for k, v in r.items() if k.endswith('_formalized')})
registry = json.loads(registry_path.read_text())
registry['formal_verifications'].append(entry)
title = 'Lean : limites inverses cubiques et contrat causal — 13 octobre 2026'
batches = ' et '.join(f'{b["elapsed_seconds"]:.3f} s' for b in r['replay_batches'])
brief = (
    '**Les conséquences tensorielles inverses cubiques et les fondations du contrat causal sont compilées.** '
    'Les vrais minima M_q et λ_q sont strictement positifs pour tout q naturel, y compris0, '
    'et M_q/q→1 sur tous les q. Avec C=γ·pencilEnergy(θ), γ=2025/524288, '
    'Lean prouve **q⁴(1−M_q⁻³/λ_q⁻³)→3C** et **q⁷(λ_q⁻³−M_q⁻³)→3C** '
    'sur toute la classe q≡7mod45, pour θ dans l’intervalle isolant et thetaPoly(θ)=0. '
    'Un seuil ε commun contrôle les deux expressions ; toute suite naturelle divergente '
    'finalement dans la classe est couverte. Les factorisations et non-annulations sont démontrées.\n\n'
    'Le modèle causal définit de vraies lois finies normalisées du transcript complet : '
    'trois tours, action avant observation, encodeur lisant le label une seule fois, '
    'noyaux recevant seulement temps externe, état et action, seize états comptant toute '
    'mémoire persistante, tirages privés frais et politiques comportementales adaptatives indépendantes. '
    'Le minimax est défini par infimum sur une machine commune puis supremum sur labels '
    'et politiques. Ses bornes0≤ε≤1, l’identité TV=1−probabilité du transcript idéal '
    'sous politique déterministe et la borne pour tout mélange de préparations sont prouvées.\n\n'
    f'Le [rejeu intégral]({rel}) valide **195 modules et1091déclarations auditées, '
    f'dont35nouveaux théorèmes**, en deux lots bornés ({batches}). '
    'Aucun avertissement, sorry, admit ou nouvel axiome. Les278entrées du jalon017 '
    'et les4976fichiers historiques protégés sont conservés. '
    'Vingt et un jalons formels ; toujours262affirmations scientifiques.\n\n'
    '**Le raccord opérationnel reste ouvert.** Les deux limites précédentes sont des '
    'expressions tensorielles ; aucune égalité du succès causal avec M_q⁻³ n’est supposée '
    'ou conclue. Restent réduction des testeurs à graine indépendante persistante aux '
    'politiques comportementales, forme normale causale, formule spectrale et transport '
    'des actions, dérivées/hessienne explicites et autres conséquences arithmétiques/de '
    'rigidité, ainsi que le rattrapage exhaustif des affirmations historiques. '
    'Objectif intégral actif ; manuscrit/PDF inchangés, priorité historique non établie. '
    'Tout local, sans commit ni publication.\n')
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
    'Manuscrit0.2 et PDF WSL20pages inchangés. Les deux limites tensorielles en puissances '
    'inverses sont compilées ; leur interprétation comme pertes de succès causal attend '
    'la réduction opérationnelle. La définition du minimax est indépendante de la formule '
    'tensorielle. Aucune publication ni priorité historique établie.\n\n' +
    brief.replace('(experiments/', '(../../experiments/'))
p = REPO / 'formal/degree_six/FORMALIZATION_PLAN.md'
t = p.read_text()
old = '| Réduction opérationnelle causale et conséquences arithmétiques | Ouvert |'
assert old in t
t = t.replace(old,
    '| Positivité des vrais minima et premier ordre entier | Compilé et audité : TensorMinimumFirstOrder ; positivité pour tout q, M_q/q→1 sur tous les paramètres |\n'
    '| Factorisations et deux limites tensorielles inverses cubiques | Compilé et audité : InverseCubeAlgebra, TensorInverseCubeLimits ; limites3C sur toute la classe D6, seuil ε commun ; aucune interprétation causale supposée |\n'
    '| Lois finies et sémantique causale à trois tours | Compilé et audité : CausalFiniteProbability, CausalThreeRoundModel ; lois normalisées, action puis observation, état unique, transcript complet, TV et mélanges de préparations |\n'
    '| Définition indépendante du minimax causal D6 | Compilé et audité : CausalD6Contract ; inf machine commune puis sup labels/politiques comportementales, seize états, bornes0/1 ; réduction des graines persistantes encore ouverte |\n'
    '| Réduction opérationnelle, formule spectrale et identification du succès à M_q⁻³ | Ouvert ; non déduite de la seule définition du modèle causal |\n'
    '| Autres conséquences arithmétiques et de rigidité, rattrapage historique intégral | Ouvert ; les deux limites inverses cubiques seules ne ferment pas ce périmètre |')
t += '\nDernier jalon : ' + REPORT.parent.name + ' PASS,195modules et1091déclarations dont35nouveaux théorèmes. Limites inverses cubiques tensorielles et fondations causales closes ; raccord spectral causal, graines persistantes, hessienne explicite et rattrapage historique restent ouverts. Objectif intégral actif.\n'
updates[p] = t
prepend(SESSION / 'tensor_limit_obligations.md', brief.replace('(experiments/', '(../../experiments/'))
modules = {'TensorMinimumFirstOrder', 'InverseCubeAlgebra', 'TensorInverseCubeLimits',
           'CausalFiniteProbability', 'CausalThreeRoundModel', 'CausalD6Contract', 'InverseCubeCausalAudit'}
attempts = [json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')
            if p.name.split('_DegreeSix_')[-1].split('.')[0] in modules]
stats = {'attempts': len(attempts), 'failed_attempts': sum(a['returncode'] != 0 for a in attempts),
         'maximum_seconds': max(a['elapsed_seconds'] for a in attempts)}
p = SESSION / 'session.md'
updates[p] = p.read_text() + '\n## Jalon : limites inverses cubiques et fondations causales\n\n' + brief.replace('(experiments/', '(../../experiments/') + (
    f'\nTentatives archivées :{stats["attempts"]}, dont{stats["failed_attempts"]}échecs ; '
    f'maximum{stats["maximum_seconds"]:.3f}s. Sources et journaux des erreurs conservés : '
    'tactique après fermeture du but, simplification de1+1+1, identification de fonctions '
    'quotients, triangle pour valeurs absolues, nom de champ réservé initialize et '
    'instances de section inutilisées. Les placeholders d’élaboration mentionnés dans '
    'un journal de compilation échouée ne sont pas des preuves acceptées ; le rejeu final '
    'est sans sorry ni avertissement. Vingt-six générateurs et neuf dépendances figées '
    'contrôlés. Commandes : `timeout 590s python3 -B '
    'experiments/lean_global_20261012/verify_inverse_cube_causal.py`, puis `--resume ' +
    REPORT.parent.name + ' ' + r['phase1_sha256'] + '`. Chaque lot reste sous590s ; '
    'la somme dépasse dix minutes. Un processus Lean à la fois, deux threads, timeout540s '
    'par compilation. Aucune compilation dépendante lancée avant validation de sa '
    'dépendance dans ce jalon. Revue de l’auteur ; aucune revue indépendante revendiquée. '
    'Aucun réseau, sous-agent, commit ou publication.\n')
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
tracked = list(updates) + [SESSION / 'inverse_cube_causal_construction_review.md', SESSION / 'inverse_cube_causal_next_steps.md']
integrity = {
    'status': STATUS, 'verification': rel, 'formal_entry': entry_id,
    'historical_protected': len(protected), 'historical_sources_unchanged': True,
    'previous_milestone_inputs_preserved': r['previous_milestone_inputs_preserved'],
    'registry_prior_entries_preserved': True, 'development_attempts': stats,
    'goal_complete': False, 'no_commit': True, 'full_tensor_norm_asymptotic_formalized': True,
    'operational_success_inverse_cube_limits_formalized': False,
    'registry_sha256': sha(registry_path), 'replay_batches': r['replay_batches'],
    'source_sha256': {str(p.relative_to(REPO)): sha(p) for p in tracked}}
(SESSION / 'inverse_cube_causal_final_integrity.json').write_text(json.dumps(integrity, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'status': STATUS, 'modules': 195, 'audited_declarations': 1091,
                  'new_theorems': 35, 'formal_entries': len(actual['formal_verifications']),
                  'elapsed_seconds': r['elapsed_seconds']}, ensure_ascii=False))

#!/usr/bin/env python3
"""Register compiled causal constant-action normal form and calendar realization."""
from pathlib import Path
import hashlib
import json
import subprocess

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
STATUS = 'PASS_LEAN_CAUSAL_NORMAL_FORM_CALENDAR_REALIZATION'
reports = [(p, json.loads(p.read_text())) for p in SESSION.glob('validation_*/verification.json')]
REPORT, r = sorted((p, v) for p, v in reports if v['status'] == STATUS)[-1]
assert len(r['builds']) == 213 and r['audited_declarations'] == 1157
assert r['new_audited_declarations'] == 32
assert r['independent_seeded_policy_behavioral_reduction_formalized']
assert r['causal_constant_action_normal_form_formalized']
assert r['every_d6_integer_tensor_calendar_realization_formalized']
assert not r['causal_operational_spectral_reduction_formalized']
assert not r['operational_success_inverse_cube_limits_formalized']
assert all(b['elapsed_seconds'] < 590 for b in r['replay_batches'])
assert all(sha(REPO / p) == h for p, h in r['source_sha256'].items())
assert subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=REPO, text=True).strip() == r['base_commit']
registry_path = REPO / 'reports/claims.json'
assert sha(registry_path) == r['registry_before_sha256']
original = json.loads(registry_path.read_text())
assert original == json.loads((SESSION / 'causal_normal_form_registry_before.json').read_text())
assert len(original['claims']) == 262 and len(original['formal_verifications']) == 22
entry_id = 'LEAN-CAUSAL-NORMAL-FORM-CALENDAR-20261013'
assert all(e['id'] != entry_id for e in original['formal_verifications'])
rel = str(REPORT.relative_to(REPO))
entry = {
    'id': entry_id, 'status': STATUS, 'date': '2026-10-13', 'base_commit': r['base_commit'],
    'language': 'Lean 4', 'lean': r['lean'], 'mathlib_commit': r['dependencies']['mathlib'],
    'scope': r['normal_form_scope'], 'modules': list(r['builds']),
    'audited_declarations': 1157, 'new_audited_declarations': 32,
    'allowed_logical_axioms': r['allowed_logical_axioms'],
    'new_axioms': False, 'sorry': False, 'native_decide': False,
    'remaining_obligations': r['remaining_obligations'], 'novelty_established': False,
    'external_publication': False, 'verification': rel, 'verification_sha256': sha(REPORT),
    'source_manifest': r['source_sha256'], 'elapsed_seconds': r['elapsed_seconds'],
    'replay_batches': r['replay_batches'], 'normal_form_scope': r['normal_form_scope']}
entry.update({k: v for k, v in r.items() if k.endswith('_formalized')})
registry = json.loads(registry_path.read_text())
registry['formal_verifications'].append(entry)
title = 'Lean : forme normale causale et réalisation des calendriers — 13 octobre 2026'
batches = ' et '.join(f'{b["elapsed_seconds"]:.3f} s' for b in r['replay_batches'])
brief = '**La forme normale causale aux actions constantes est compilée.** Lean relie d’abord la probabilité du transcript original à la somme exacte des chemins d’états cachés. Pour toute machine sur des alphabets finis et un type d’état fini non vide, un encodeur déterministe et des redirections après émission donnent une même machine calendaire qui améliore simultanément les succès de tous les labels. Le succès calendaire est le produit exact de trois poids d’incidence.\n\nL’élagage déplace les émissions hors bloc vers un représentant du bloc occupé, sans division. Il conserve la normalisation, augmente tous les poids utiles et couvre les blocs de masse initiale nulle. Les blocs vides gardent une ligne arbitraire normalisée. Aucune mémoire ni lecture du label n’est ajoutée aux transitions.\n\nPour tout q naturel, y compris 0, toute machine D6 admet un calendrier supporté dont les erreurs aux actions nulles sont label par label inférieures ou égales aux siennes. Tous les succès calendaires sont au moins 1−son erreur maximale originale. Le calendrier donne un vrai tenseur naturel de masse16q+10 ; réciproquement tout tenseur de ce domaine est réalisé par une bijection entre labels et cellules avec leurs multiplicités.\n\nLe [rejeu intégral]({verification}) valide **213 modules et 1157 déclarations auditées, dont 32 nouveaux théorèmes**, en deux lots bornés ({batches}). Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. Les 307 entrées du jalon019 et les 4976 fichiers historiques protégés sont conservés. Vingt-trois jalons formels ; toujours 262 affirmations scientifiques.\n\n**La formule spectrale et le transport contrôlé restent ouverts.** La domination prouvée ici concerne les actions constantes, en particulier nulles ; elle n’affirme pas encore une domination pour toutes les politiques. Restent atteinte spectrale sur supports singuliers, transport causal des actions et identification ε_q=1−M_q⁻³, dérivées/hessienne explicites, conséquences arithmétiques/de rigidité et rattrapage exhaustif des affirmations historiques. PB global D6, courbure au bord, majorant universel q⁻³ et vraie limite D6 restent compilés. Objectif intégral actif ; manuscrit/PDF inchangés, priorité historique non établie. Tout local, sans commit ni publication.\n'
brief = brief.replace('{verification}', rel).replace('{batches}', batches)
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
    'Manuscrit 0.2 et PDF WSL de 20 pages inchangés. La forme normale aux actions nulles et la réalisation des tenseurs par calendriers sont compilées ; formule spectrale et transport des actions restent ouverts. Aucune publication.\n\n' +
    brief.replace('(experiments/', '(../../experiments/'))
prepend(SESSION / 'tensor_limit_obligations.md', brief.replace('(experiments/', '(../../experiments/'))
p = REPO / 'formal/degree_six/FORMALIZATION_PLAN.md'
updates[p] = p.read_text() + '\n## ' + title + '\n\n' + brief.replace('(experiments/', '(../../experiments/') + '\n| Obligation | État |\n|---|---|\n| Expansion exacte et maxima des émissions | Compilé : CausalConstantExecution, CausalEmissionBounds |\n| Machine calendaire et élagage fermé | Compilé : CausalCalendarMachine, CausalBlockPruning, CausalNormalForm ; tous labels simultanément, blocs nuls/vides inclus |\n| Garantie D6 depuis l’erreur maximale originale | Compilé : CausalD6NormalForm ; tout q, actions nulles, seize états conservés |\n| Calendrier et tenseur naturel dans les deux sens | Compilé : CausalCalendarTensor, CausalCalendarRealization ; masse exacte, multiplicités et bijection des labels |\n| Formule spectrale, supports singuliers, transport des actions et ε_q=1−M_q⁻³ | Ouvert |\n'
modules = {'CausalCalendarMachine', 'CausalNormalForm', 'CausalD6NormalForm', 'CausalNormalFormAudit', 'CausalConstantExecution', 'CausalEmissionBounds', 'CausalCalendarTensor', 'CausalCalendarRealization', 'CausalBlockPruning'}
attempts = [json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')
            if p.name.split('_DegreeSix_')[-1].split('.')[0] in modules]
stats = {'attempts': len(attempts), 'failed_attempts': sum(a['returncode'] != 0 for a in attempts),
         'maximum_seconds': max(a['elapsed_seconds'] for a in attempts)}
p = SESSION / 'session.md'
updates[p] = p.read_text() + '\n## Jalon : forme normale causale et réalisation des calendriers\n\n' + brief.replace('(experiments/', '(../../experiments/')
updates[p] += f'\nTentatives archivées : {stats["attempts"]}, dont {stats["failed_attempts"]} échecs ; maximum {stats["maximum_seconds"]:.3f}s. '
updates[p] += 'Sources et journaux des échecs conservés : orientation des égalités de transcript, ordre de sommation des observations et états, instances de section inutilisées, tactique après fermeture du but et lemme conditionnel déprécié. Aucun lancement dépendant avant validation propre de sa dépendance dans ce jalon. Les placeholders éventuels d’un journal échoué ne sont pas des preuves acceptées. Vingt-huit générateurs et neuf dépendances figées contrôlés. Un processus Lean à la fois, deux threads, timeout540s par compilation ; chaque lot sous590s, durée cumulée supérieure possible à dix minutes. Revue de l’auteur, aucune revue indépendante revendiquée. Aucun réseau, sous-agent, commit ou publication.\n'
updates[p] += '\nCommandes : `timeout 590s python3 -B experiments/lean_global_20261012/verify_causal_normal_form.py`, puis `--resume ' + REPORT.parent.name + ' ' + r['phase1_sha256'] + '`.\n'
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
tracked = list(updates) + [SESSION / 'causal_normal_form_construction_review.md', SESSION / 'causal_normal_form_next_steps.md']
integrity = {
    'status': STATUS, 'verification': rel, 'formal_entry': entry_id,
    'historical_protected': len(protected), 'historical_sources_unchanged': True,
    'previous_milestone_inputs_preserved': r['previous_milestone_inputs_preserved'],
    'registry_prior_entries_preserved': True, 'development_attempts': stats,
    'goal_complete': False, 'no_commit': True,
    'causal_constant_action_normal_form_formalized': True,
    'every_d6_integer_tensor_calendar_realization_formalized': True,
    'operational_success_inverse_cube_limits_formalized': False,
    'registry_sha256': sha(registry_path), 'replay_batches': r['replay_batches'],
    'source_sha256': {str(p.relative_to(REPO)): sha(p) for p in tracked}}
(SESSION / 'causal_normal_form_final_integrity.json').write_text(json.dumps(integrity, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'status': STATUS, 'modules': 213, 'audited_declarations': 1157,
                  'new_theorems': 32, 'formal_entries': len(actual['formal_verifications']),
                  'elapsed_seconds': r['elapsed_seconds']}, ensure_ascii=False))

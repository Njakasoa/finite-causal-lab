#!/usr/bin/env python3
"""Record the proved actual D6 minimum limit; preserve the integral goal."""
from pathlib import Path
import hashlib
import json
import subprocess

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
STATUS = 'PASS_LEAN_ACTUAL_MINIMUM_DEGREE_SIX_LIMIT'
reports = [(p, json.loads(p.read_text())) for p in SESSION.glob('validation_*/verification.json')]
REPORT, r = sorted((p, r) for p, r in reports if r['status'] == STATUS)[-1]
assert len(r['builds']) == 188 and r['audited_declarations'] == 1056 and r['new_audited_declarations'] == 42
assert r['full_tensor_norm_asymptotic_formalized'] and r['actual_minimum_limit_degree_six_certificate_formalized']
assert all(b['elapsed_seconds'] < 590 for b in r['replay_batches'])
assert all(sha(REPO / p) == h for p, h in r['source_sha256'].items())
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=REPO,text=True).strip() == r['base_commit']
registry_path = REPO / 'reports/claims.json'
assert sha(registry_path) == r['registry_before_sha256']
original = json.loads(registry_path.read_text())
assert len(original['claims']) == 262 and len(original['formal_verifications']) == 19
entry_id = 'LEAN-ACTUAL-MINIMUM-DEGREE-SIX-LIMIT-20261013'
assert all(e['id'] != entry_id for e in original['formal_verifications'])
rel = str(REPORT.relative_to(REPO))
entry = {
    'id': entry_id, 'status': STATUS, 'date': '2026-10-13', 'base_commit': r['base_commit'],
    'language': 'Lean 4', 'lean': r['lean'], 'mathlib_commit': r['dependencies']['mathlib'],
    'scope': r['actual_minimum_limit_scope'], 'modules': list(r['builds']),
    'audited_declarations': 1056, 'new_audited_declarations': 42,
    'allowed_logical_axioms': r['allowed_logical_axioms'],
    'new_axioms': False, 'sorry': False, 'native_decide': False,
    'remaining_obligations': r['remaining_obligations'], 'novelty_established': False,
    'external_publication': False, 'verification': rel, 'verification_sha256': sha(REPORT),
    'source_manifest': r['source_sha256'], 'elapsed_seconds': r['elapsed_seconds'],
    'replay_batches': r['replay_batches'], 'actual_minimum_limit_scope': r['actual_minimum_limit_scope']}
entry.update({k: v for k, v in r.items() if k.endswith('_formalized')})
registry = json.loads(registry_path.read_text())
registry['formal_verifications'].append(entry)
title = 'Lean : vraie limite des minima et degré six — 13 octobre 2026'
batches = ' et '.join(f'{b["elapsed_seconds"]:.3f} s' for b in r['replay_batches'])
brief = (
    '**La vraie limite des minima tensoriels sur toute la classe q≡7mod45 est compilée.** '
    'Pour θ dans l’intervalle isolant et thetaPoly(θ)=0, Lean prouve '
    '**q³(M_q−λ_q)→(2025/524288)·pencilEnergy(θ)**, et le polynôme minimal '
    'de cette limite sur ℚ a exactement le degré six. Pour tout ε>0, un seuil '
    'commun couvre tous les q naturels de cette classe ; toute suite naturelle '
    'divergente finalement dans la classe a la même limite. L’énoncé final ne '
    'suppose ni choix de minimiseurs, ni profil, ni couplage, ni positivité des '
    'cellules, ni cluster ou limite de Taylor.\n\n'
    'La majoration utilise des paramètres rationnels dans l’intervalle isolant '
    'et une régularisation rationnelle positive dont la borne énergétique '
    'approche celle du candidat. Un entier D=45m>0 efface tous les dénominateurs. '
    'La graine canonique d’indice k%m, augmentée de (k/m) incréments naturels, '
    'donne un vrai tenseur entier au paramètre97+45k avec masse16q+10, support '
    'central, marges totales q/q+1 et profil exactement charge. Un numérateur '
    'dépendant d’un résidu fini divisé par q tend vers zéro : les cellules '
    'convergent sur toute la suite. La majoration positive et la minoration '
    'globale PB ferment ensuite la limite effective.\n\n'
    f'Le [rejeu intégral]({rel}) valide **188 modules et 1056 déclarations auditées, '
    f'dont 42 nouveaux théorèmes**, en deux lots bornés ({batches}). '
    'Aucun avertissement, sorry, admit ou nouvel axiome. Les265entrées du '
    'jalon016 et les4976fichiers historiques protégés sont conservés. '
    'Vingt jalons formels ; toujours262affirmations scientifiques.\n\n'
    '**L’objectif intégral reste actif.** PB global et la limite des vrais '
    'minima D6 sont clos ; restent la correspondance explicite des '
    'dérivées/hessienne dans les coordonnées cubiques, le raccord opérationnel '
    'causal, les conséquences arithmétiques et de rigidité, et le rattrapage '
    'exhaustif des affirmations historiques. La preuve de limite suit une '
    'voie polynomiale exacte, sans revendiquer la formalisation de dérivées '
    'non encore énoncées. Manuscrit/PDF inchangés, priorité historique '
    'non établie ; tout local, sans commit ni publication.\n')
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
    'Manuscrit0.2 et PDF WSL20pages inchangés. La limite des vrais minima '
    'tensoriels est maintenant compilée sur toute la classe q≡7mod45, avec '
    'constante de degré exactement six. Cette validation locale ne publie '
    'rien et n’établit pas la priorité historique. Le raccord causal, les '
    'conséquences, la hessienne explicite et le rattrapage historique '
    'restent ouverts.\n\n' + brief.replace('(experiments/', '(../../experiments/'))
p = REPO / 'formal/degree_six/FORMALIZATION_PLAN.md'
t = p.read_text()
old = '| Récupération entière par régularisation et arrondi | Régularisation et réalisation canonique compilées ; raccord ouvert |'
assert old in t
t = t.replace(old,
    '| Approximation positive rationnelle du candidat | Compilé et audité : RationalCouplingData, RationalPositiveApproximation ; paramètres rationnels dans l’intervalle, régularisation rationnelle, borne énergétique arbitrairement proche |\n'
    '| Effacement des dénominateurs et récupération entière au profil exact | Compilé et audité : RationalCouplingIncrement, ExactProfileRecovery ; D=45m, graine de résidu et incréments naturels, masse/support/marges et profil exact pour tous les indices |\n'
    '| Convergence de toute la récupération et majoration des vrais minima | Compilé et audité : ExactProfileRecoveryLimits, IntegerGapGlobalUpper ; numérateur fini divisé par q, pas de restriction à un seul résidu, tous les grands q≡7mod45 |')
old = '| Limite globale sur toute la classe de congruence | Minoration globale compilée ; majoration/récupération et limite complète ouvertes, union finie disponible |'
assert old in t
t = t.replace(old,
    '| Limite globale sur toute la classe de congruence | Compilé et audité : IntegerMinimumLimit ; q³(M_q−λ_q)→γE_θ pour les vrais minima, seuil ε commun et toute suite divergente dans la classe, degré minimal exactement six |')
t += '\nDernier jalon : ' + REPORT.parent.name + ' PASS, 188 modules et1056déclarations dont42nouveaux théorèmes. La vraie limite tensorielle complète D6 est close ; raccord causal, conséquences, hessienne explicite et rattrapage historique restent ouverts. Objectif intégral actif.\n'
updates[p] = t
prepend(SESSION / 'tensor_limit_obligations.md', brief.replace('(experiments/', '(../../experiments/'))
modules = {'RationalCouplingData', 'RationalPositiveApproximation', 'RationalCouplingIncrement',
           'ExactProfileRecovery', 'ExactProfileRecoveryLimits', 'IntegerGapGlobalUpper',
           'IntegerMinimumLimit', 'IntegerMinimumLimitAudit'}
attempts = [json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')
            if p.name.split('_DegreeSix_')[-1].split('.')[0] in modules]
stats = {'attempts': len(attempts), 'failed_attempts': sum(a['returncode'] != 0 for a in attempts),
         'maximum_seconds': max(a['elapsed_seconds'] for a in attempts)}
p = SESSION / 'session.md'
updates[p] = p.read_text() + '\n## Jalon : récupération entière et vraie limite de degré six\n\n' + brief.replace('(experiments/', '(../../experiments/') + (
    f'\nTentatives archivées : {stats["attempts"]}, dont{stats["failed_attempts"]}échecs ; '
    f'maximum{stats["maximum_seconds"]:.3f}s. Les sources, journaux, paramètres, '
    'empreintes et erreurs intermédiaires sont conservés, y compris la distinction '
    'corrigée entre quotient/reste naturels et division réelle, et un avertissement '
    'de tactique supprimé. Vingt-cinq générateurs et neuf dépendances figées '
    'contrôlés. Commandes : `timeout 590s python3 -B '
    'experiments/lean_global_20261012/verify_integer_minimum_limit.py`, puis '
    '`--resume ' + REPORT.parent.name + ' ' + r['phase1_sha256'] + '`. '
    'Chaque lot reste sous590s ; la somme dépasse dix minutes. Un processus Lean '
    'au rejeu, deux threads. Le premier processus de rejeu a été arrêté '
    'explicitement (code143) après une erreur de syntaxe du finaliseur documentaire ; '
    'avant la création du dossier de validation ; le rapport integer_minimum_limit_replay_interruption.json conserve la commande et les erreurs. Aucun '
    'résultat PASS n’a été attribué à ce lancement. Aucune compilation dépendante '
    'lancée avant validation '
    'de sa dépendance. Revue de l’auteur, sans revue indépendante revendiquée. '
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
tracked = list(updates) + [SESSION / 'integer_minimum_limit_construction_review.md', SESSION / 'integer_minimum_limit_next_steps.md']
integrity = {
    'status': STATUS, 'verification': rel, 'formal_entry': entry_id,
    'historical_protected': len(protected), 'historical_sources_unchanged': True,
    'previous_milestone_inputs_preserved': r['previous_milestone_inputs_preserved'],
    'registry_prior_entries_preserved': True, 'development_attempts': stats,
    'goal_complete': False, 'no_commit': True, 'full_tensor_norm_asymptotic_formalized': True,
    'registry_sha256': sha(registry_path), 'replay_batches': r['replay_batches'],
    'source_sha256': {str(p.relative_to(REPO)): sha(p) for p in tracked}}
(SESSION / 'integer_minimum_limit_final_integrity.json').write_text(json.dumps(integrity, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'status': STATUS, 'modules': 188, 'audited_declarations': 1056,
                  'new_theorems': 42, 'formal_entries': len(actual['formal_verifications']),
                  'elapsed_seconds': r['elapsed_seconds']}, ensure_ascii=False))

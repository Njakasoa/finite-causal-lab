#!/usr/bin/env python3
"""Record the actual positive central norm-gap limit; keep recovery open."""
from pathlib import Path
import hashlib
import json

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
STATUS = 'PASS_LEAN_POSITIVE_CENTRAL_NORM_GAP_LIMIT'
reports = [(p, json.loads(p.read_text())) for p in SESSION.glob('validation_*/verification.json')]
REPORT, r = sorted((p, r) for p, r in reports if r['status'] == STATUS)[-1]
assert len(r['builds']) == 180 and r['audited_declarations'] == 1014 and r['new_audited_declarations'] == 31
assert not r['full_tensor_norm_asymptotic_formalized']
assert r['positive_central_actual_norm_gap_limit_formalized']
assert all(b['elapsed_seconds'] < 590 for b in r['replay_batches'])
assert all(sha(REPO / p) == h for p, h in r['source_sha256'].items())
registry_path = REPO / 'reports/claims.json'
assert sha(registry_path) == r['registry_before_sha256']
original = json.loads(registry_path.read_text())
assert len(original['claims']) == 262 and len(original['formal_verifications']) == 18
entry_id = 'LEAN-POSITIVE-CENTRAL-NORM-GAP-LIMIT-20261013'
assert all(e['id'] != entry_id for e in original['formal_verifications'])
scope = (
    'Exact rescaling of already normalized three-mode amplitude perturbations, including '
    'their mean constraint and cubic remainder. Global cubic localization bounds every '
    'actual maximizer amplitude q^2*(p/y-1), including boundary competitors. For every '
    'diverging natural parameter sequence, strictly positive merged central cell limits '
    'and convergent first-layer errors derive a common positive cell floor and profile '
    'bound. Actual maximizer amplitudes have a compact subsequence; their centered limit '
    'follows from the three exact cube constraints. Their actual value converges to the '
    'same variational polynomial as the lower tests. Applying this extraction to every '
    'hypothetical bad subsequence gives the full eventual upper bound against any finite '
    'EnergyBound. The full variation supplies eventual lower tests for every threshold '
    'below a finite energy. Positive central graph coercivity proves the energy finite '
    'for every real profile, without an inverse or assumed finite value. Hence the actual '
    'q^3*(norm-lambda) converges to gamma*energy for every real or integer central balanced '
    'sequence with convergent scaled layers and first-layer errors and strictly positive '
    'merged central limiting cells. Feasibility, centering, amplitude compactness and energy '
    'finiteness are derived. Explicit derivative/Hessian correspondence, exact-profile '
    'integer recovery, the full minimum asymptotic, causal reduction and historical catchup remain open.')
entry = {
    'id': entry_id, 'status': STATUS, 'date': '2026-10-13', 'base_commit': r['base_commit'],
    'language': 'Lean 4', 'lean': r['lean'], 'mathlib_commit': r['dependencies']['mathlib'],
    'scope': scope, 'modules': list(r['builds']), 'audited_declarations': 1014,
    'new_audited_declarations': 31, 'allowed_logical_axioms': r['allowed_logical_axioms'],
    'new_axioms': False, 'sorry': False, 'native_decide': False,
    'remaining_obligations': r['remaining_obligations'], 'novelty_established': False,
    'external_publication': False, 'verification': str(REPORT.relative_to(REPO)),
    'verification_sha256': sha(REPORT), 'source_manifest': r['source_sha256'],
    'elapsed_seconds': r['elapsed_seconds'], 'replay_batches': r['replay_batches'],
    'positive_central_limit_scope': r['positive_central_limit_scope']}
entry.update({k: v for k, v in r.items() if k.endswith('_formalized')})
registry = json.loads(registry_path.read_text())
registry['formal_verifications'].append(entry)
rel = str(REPORT.relative_to(REPO))
title = 'Lean : limite effective des normes à couplage central positif — 13 octobre 2026'
batches = ' et '.join(f'{b["elapsed_seconds"]:.3f} s' for b in r['replay_batches'])
brief = (
    '**La majoration et l’égalité de limite pour les vrais tenseurs à limite centrale positive sont compilées.** '
    'Pour toute suite naturelle q_n→∞ et toute suite de couches réelles ou entières '
    'finalement non négatives, centrales et de marges totales q_n+highIndicator, '
    'si leurs cellules divisées par q_n convergent vers C et leurs erreurs de '
    'première couche vers δ, et si chaque cellule centrale fusionnée de C est '
    'strictement positive, alors **q_n³(ν(A_n)−λ_qn)→γ·energy(C,δ)**, '
    'avec γ=2025/524288. La faisabilité de C, la minoration commune des cellules, '
    'la borne des profils, la compacité des amplitudes des vrais maximiseurs, '
    'leur centrage limite et la finitude de l’énergie sont démontrées. '
    'L’identité exacte des amplitudes et des trois contraintes de cubes contrôle '
    'le reste cubique ; aucune limite de Taylor, intériorité initiale, inversion '
    'ou symétrie des maximiseurs n’est supposée. Une extraction appliquée à '
    'chaque sous-suite qui violerait la borne ferme la majoration de toute la suite. '
    'La borne inférieure reste valable sur les faces singulières ; l’égalité '
    'de limite de ce jalon requiert explicitement la positivité centrale de C.\n\n'
    f'Le [rejeu intégral]({rel}) valide **180 modules et 1014 déclarations auditées, '
    f'dont 31 nouveaux théorèmes**, en deux lots bornés ({batches}). '
    'Aucun avertissement, sorry, admit ou nouvel axiome. Les 250 entrées du jalon 015 '
    'et les 4976 fichiers historiques protégés sont conservés. Dix-neuf jalons formels, '
    'toujours 262 affirmations scientifiques.\n\n'
    '**Le point 2 complet reste ouvert.** La minoration asymptotique globale des '
    'vrais minima est compilée, mais leur majoration vers la constante précise '
    'requiert encore l’approximation positive rationnelle du candidat et une '
    'récupération entière au profil exact. L’identité explicite de dérivées/hessienne '
    'dans les coordonnées cubiques reste distincte de la voie polynomiale exacte '
    'utilisée ici. Limite complète des minima, raccord causal, conséquences et '
    'rattrapage historique restent dans le périmètre. Manuscrit/PDF inchangés, '
    'priorité historique non établie ; objectif intégral actif, tout local, sans '
    'commit ni publication.\n')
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
    'Manuscrit 0.2 et PDF WSL 20 pages inchangés. La vraie limite de norme '
    'γ·energy(C,δ) est compilée pour toute suite centrale équilibrée à limite '
    'centrale positive ; extraction des maximiseurs et finitude énergétique déduites. '
    f'[Rejeu](../../{rel}) : 180 modules, 1014 déclarations, 31 nouveaux théorèmes. '
    'La récupération entière et la limite complète des minima restent ouvertes. Tout local.\n')
p = REPO / 'formal/degree_six/FORMALIZATION_PLAN.md'
t = p.read_text()
old = '| Dérivées/hessienne et contrôle supérieur des maximiseurs | Ouvert ; l’expansion polynomiale fournit une voie exacte pour les restes, mais la majoration des vrais maximiseurs reste à raccorder |'
assert old in t
t = t.replace(old,
    '| Amplitudes des vrais maximiseurs, compacité et centrage limite | Compilé et audité : MaximizerAmplitudes, PositiveMaximizerCompactness ; q²(p/y−1) borné, κ et borne de profil déduits, centrage imposé par les trois contraintes de cubes |\n'
    '| Identité exacte normalisée et valeur limite des vrais maximiseurs | Compilé et audité : UnitAmplitudeRescaling, UnitAmplitudeLimits, CentralMaximizerValueLimit ; reste cubique explicite et tendant vers zéro, aucune limite de Taylor supposée |\n'
    '| Majoration et vraie limite de norme à limite centrale positive | Compilé et audité : PositiveCentralGapUpper, CentralFiniteEnergyLimit, PositiveCentralEnergy ; borne de toute la suite, finitude énergétique déduite, q³(ν(A_q)−λ_q)→γ·energy(C,δ) |\n'
    '| Dérivées/hessienne explicites dans les coordonnées cubiques | Ouvert ; le raccord de limite précédent utilise une identité polynomiale exacte et ne revendique pas une formalisation de ces dérivées |')
t += '\nDernier jalon : ' + REPORT.parent.name + ' PASS, 180 modules et 1014 déclarations dont 31 nouveaux théorèmes. Majoration et vraie limite de norme à couplage central positif closes, avec finitude énergétique déduite. Récupération entière et limite complète des minima restent ouvertes ; objectif intégral actif.\n'
updates[p] = t
p = SESSION / 'tensor_limit_obligations.md'
old = p.read_text()
first, rest = old.split('\n', 1)
updates[p] = first + '\n\n## Frontière après le rejeu ' + REPORT.parent.name + ' — 13 octobre 2026\n\n' + brief.replace('(experiments/', '(../../experiments/') + '\n' + rest.lstrip('\n')
modules = {'UnitAmplitudeRescaling', 'MaximizerAmplitudes', 'UnitAmplitudeLimits',
           'PositiveMaximizerCompactness', 'CentralMaximizerValueLimit', 'PositiveCentralGapUpper',
           'CentralFiniteEnergyLimit', 'PositiveCentralEnergy', 'PositiveCentralLimitAudit'}
attempts = [json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')
            if p.name.split('_DegreeSix_')[-1].split('.')[0] in modules]
stats = {'attempts': len(attempts), 'failed_attempts': sum(a['returncode'] != 0 for a in attempts),
         'maximum_seconds': max(a['elapsed_seconds'] for a in attempts)}
p = SESSION / 'session.md'
updates[p] = p.read_text() + '\n## Jalon : vraie limite de norme centrale positive\n\n' + brief.replace('(experiments/', '(../../experiments/') + (
    f'\nTentatives archivées : {stats["attempts"]}, dont {stats["failed_attempts"]} échecs ; '
    f'maximum {stats["maximum_seconds"]:.3f}s. Tous les échecs et avertissements intermédiaires '
    'sont conservés avec sources et empreintes, y compris deux compilations lancées avant '
    'validation de leur dépendance. Vingt-quatre générateurs et neuf dépendances figées '
    'contrôlés. Rejeu : `timeout 590s python3 -B experiments/lean_global_20261012/verify_positive_limit.py`, '
    'puis `--resume ' + REPORT.parent.name + ' ' + r['phase1_sha256'] + '`. '
    'Chaque lot reste sous 590s ; la somme dépasse dix minutes. Un processus Lean au '
    'rejeu et deux threads par processus. Revue locale de l’auteur, sans revue indépendante '
    'revendiquée. Aucun réseau, sous-agent, commit ou publication.\n')
baseline = json.loads((SESSION / 'baseline_sha256.json').read_text())
allowed = {'AGENTS.md', 'README.md', 'STATE.md', 'RESEARCH_QUESTION.md',
           'formal/degree_six/README.md', 'manuscripts/degree_six/README.md', 'reports/claims.json'}
protected = {p: h for p, h in baseline['files'].items() if p not in allowed}
assert all(sha(REPO / p) == h for p, h in protected.items())
registry_path.write_text(json.dumps(registry, ensure_ascii=False, indent=2) + '\n')
for p, t in updates.items():
    p.write_text(t)
actual = json.loads(registry_path.read_text())
for f in ['claims', 'external_source_audits', 'manuscript_drafts', 'manuscript_outputs']:
    assert actual[f] == original[f]
assert actual['formal_verifications'][:-1] == original['formal_verifications']
assert all(sha(REPO / p) == h for p, h in protected.items())
assert all(sha(REPO / p) == h for p, h in r['source_sha256'].items())
tracked = list(updates) + [SESSION / 'positive_limit_construction_review.md', SESSION / 'positive_limit_next_steps.md']
integrity = {
    'status': STATUS, 'verification': rel, 'formal_entry': entry_id,
    'historical_protected': len(protected), 'historical_sources_unchanged': True,
    'previous_milestone_inputs_preserved': r['previous_milestone_inputs_preserved'],
    'registry_prior_entries_preserved': True, 'development_attempts': stats,
    'goal_complete': False, 'no_commit': True, 'full_tensor_norm_asymptotic_formalized': False,
    'registry_sha256': sha(registry_path), 'replay_batches': r['replay_batches'],
    'source_sha256': {str(p.relative_to(REPO)): sha(p) for p in tracked}}
(SESSION / 'positive_limit_final_integrity.json').write_text(json.dumps(integrity, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'status': STATUS, 'modules': 180, 'audited_declarations': 1014,
                  'new_theorems': 31, 'formal_entries': len(actual['formal_verifications']),
                  'elapsed_seconds': r['elapsed_seconds']}, ensure_ascii=False))

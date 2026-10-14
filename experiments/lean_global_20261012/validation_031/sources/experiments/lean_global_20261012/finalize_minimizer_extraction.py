#!/usr/bin/env python3
"""Record actual minimizer extraction; preserve all remaining obligations."""
from pathlib import Path
import hashlib
import json

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
STATUS = 'PASS_LEAN_MINIMIZER_EXTRACTION_GLOBAL_ASYMPTOTIC_LOWER'
reports = [(p, json.loads(p.read_text())) for p in SESSION.glob('validation_*/verification.json')]
REPORT, r = sorted((p, r) for p, r in reports if r['status'] == STATUS)[-1]
assert len(r['builds']) == 171 and r['audited_declarations'] == 983 and r['new_audited_declarations'] == 24
assert not r['full_tensor_norm_asymptotic_formalized']
assert r['entire_congruence_class_asymptotic_lower_formalized']
assert all(b['elapsed_seconds'] < 590 for b in r['replay_batches'])
assert all(sha(REPO / p) == h for p, h in r['source_sha256'].items())
registry_path = REPO / 'reports/claims.json'
assert sha(registry_path) == r['registry_before_sha256']
original = json.loads(registry_path.read_text())
assert len(original['claims']) == 262 and len(original['formal_verifications']) == 17
entry_id = 'LEAN-MINIMIZER-EXTRACTION-GLOBAL-ASYMPTOTIC-LOWER-20261012'
assert all(e['id'] != entry_id for e in original['formal_verifications'])
scope = (
    'Actual integer minimizers are chosen along every diverging natural parameter sequence, '
    'then canonically relabeled using uniform structural stability. A finite family yields '
    'an exactly constant first-layer profile. Normalized actual central layers and actual '
    'scaled minimum gaps have a joint compact subsequence. Limiting nonnegativity, support '
    'and both layers of margins are derived, including zero limiting cells. All CP degree, '
    'mode-centering and high-centering conditions of actual canonical integer profiles are '
    'proved and linked to RealizesProfile. Actual tests bound the full EReal energy of the '
    'extracted feasible coupling by L/gamma. Global PB then gives gamma*E_theta<=L for '
    'eventual q%45=7 and theta the isolated root. Applying extraction to every hypothetical '
    'bad subsequence proves: for every epsilon>0, eventually on the entire congruence class, '
    'q^3*(M_q-lambda_q)>gamma*E_theta-epsilon. No structural, CP, feasible-limit or cluster '
    'assumption is present in this final theorem. Upper bounds at positive central limits, '
    'exact-profile recovery, the full limit, causal reduction and historical catchup remain open.')
entry = {
    'id': entry_id, 'status': STATUS, 'date': '2026-10-12', 'base_commit': r['base_commit'],
    'language': 'Lean 4', 'lean': r['lean'], 'mathlib_commit': r['dependencies']['mathlib'],
    'scope': scope, 'modules': list(r['builds']), 'audited_declarations': 983,
    'new_audited_declarations': 24, 'allowed_logical_axioms': r['allowed_logical_axioms'],
    'new_axioms': False, 'sorry': False, 'native_decide': False,
    'remaining_obligations': r['remaining_obligations'], 'novelty_established': False,
    'external_publication': False, 'verification': str(REPORT.relative_to(REPO)),
    'verification_sha256': sha(REPORT), 'source_manifest': r['source_sha256'],
    'elapsed_seconds': r['elapsed_seconds'], 'replay_batches': r['replay_batches'],
    'minimizer_extraction_scope': r['minimizer_extraction_scope']}
entry.update({k: v for k, v in r.items() if k.endswith('_formalized')})
registry = json.loads(registry_path.read_text())
registry['formal_verifications'].append(entry)
rel = str(REPORT.relative_to(REPO))
title = 'Lean : extraction des minimiseurs et minoration asymptotique globale — 12 octobre 2026'
batches = ' et '.join(f'{b["elapsed_seconds"]:.3f} s' for b in r['replay_batches'])
brief = (
    '**L’extraction depuis les vrais minimiseurs et la minoration asymptotique globale sont compilées.** '
    'Pour toute suite naturelle q_n→∞, des minimiseurs effectifs sont choisis et alignés '
    'sur les labels canoniques. Une sous-suite conserve exactement un profil δ de la '
    'famille finie ; les deux couches divisées par q_n et le vrai écart q_n³(M_qn−λ_qn) '
    'convergent simultanément. La faisabilité du couplage limite C est déduite des '
    'cellules et des marges, cellules limites nulles incluses. Toutes les conditions '
    'CP du profil entier sont démontrées, puis reliées à un plan réalisant δ. '
    'Les vrais tests donnent energy(C,δ)≤L/γ, et PB impose γE_*≤L pour '
    'q_n≡7mod45 finalement, avec γ=2025/524288 et E_*=pencilEnergy(θ), '
    'θ la racine isolée du certificat. En appliquant cette extraction à toute '
    'sous-suite qui violerait la borne, Lean prouve : **pour tout ε>0, il existe Q '
    'tel que pour tout q≥Q avec q≡7mod45, q³(M_q−λ_q)>γE_*−ε**. '
    'Ce dernier énoncé ne suppose ni profil, ni centralité, ni couplage faisable, '
    'ni convergence de minimiseurs.\n\n'
    f'Le [rejeu intégral]({rel}) valide **171 modules et 983 déclarations auditées, '
    f'dont 24 nouveaux théorèmes**, en deux lots bornés ({batches}). '
    'Aucun avertissement, sorry, admit ou nouvel axiome. Les 236 entrées du jalon 014 '
    'et les 4976 fichiers historiques protégés sont conservés. Dix-huit jalons formels, '
    'toujours 262 affirmations scientifiques.\n\n'
    '**Le point 2 complet reste ouvert.** Restent la majoration asymptotique à limite '
    'centrale positive, le contrôle supérieur des amplitudes des maximiseurs et la '
    'correspondance hessienne, la récupération entière au profil exact et la limite '
    'complète. Le raccord causal, les conséquences et le rattrapage historique restent '
    'dans le périmètre. Courbure globale au bord et majorant C0/q³ restent validés. '
    'Manuscrit/PDF inchangés, priorité historique non établie ; objectif intégral actif, '
    'tout local, sans commit ni publication.\n')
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
    'Manuscrit 0.2 et PDF WSL 20 pages inchangés. L’extraction des vrais minimiseurs, '
    'la faisabilité limite, les conditions CP des profils entiers et la minoration '
    'asymptotique sur toute la classe q≡7mod45 sont compilées. '
    f'[Rejeu](../../{rel}) : 171 modules, 983 déclarations, 24 nouveaux théorèmes. '
    'La majoration vers la constante précise, la récupération et la limite complète '
    'restent ouvertes. Tout local.\n')
p = REPO / 'formal/degree_six/FORMALIZATION_PLAN.md'
t = p.read_text()
old = '| Minoration variationnelle par les vrais tests | Compilé et audité : AmplitudeEnergyPolynomial, CentralAmplitudeLowerTests ; γ exact, tests et domination démontrés, energy(C,δ)≤L/γ pour tout cluster fini ; faisabilité de C, convergence et équilibre centraux explicites, extraction depuis les minimiseurs ouverte |'
assert old in t
t = t.replace(old,
    '| Minoration variationnelle par les vrais tests | Compilé et audité : CentralAmplitudeLowerTests, LayerLimitFeasibility ; energy(C,δ)≤L/γ, faisabilité limite déduite, cellules limites nulles incluses |\n'
    '| Extraction des vrais minimiseurs et profil constant | Compilé et audité : CanonicalMinimizerSequence, FiniteProfileSubsequence, CentralLayerCompactness, IntegerMinimizerExtraction ; choix des minimiseurs, sous-suite strictement croissante, profil exactement constant, compacité conjointe des couches et du vrai gap |\n'
    '| Conditions CP des vrais profils entiers | Compilé et audité : CanonicalProfileFeasibility ; bornes de degrés, centrages de mode et haut déduits, RealizesProfile et PB raccordés |\n'
    '| Minoration asymptotique sur toute la classe q≡7mod45 | Compilé et audité : IntegerGapClusterLower, IntegerGapGlobalLower ; pour tout ε>0, finalement q³(M_q−λ_q)>γE_*−ε ; aucune hypothèse structurelle ou de convergence dans l’énoncé final |')
t += '\nDernier jalon : ' + REPORT.parent.name + ' PASS, 171 modules et 983 déclarations dont 24 nouveaux théorèmes. Extraction réelle, faisabilité et CP limites, minoration globale closes. Majoration à limite positive, récupération et limite complète restent ouvertes ; objectif intégral actif.\n'
updates[p] = t
modules = {'LayerLimitFeasibility', 'CanonicalProfileFeasibility', 'FiniteProfileSubsequence',
           'CentralLayerCompactness', 'CanonicalMinimizerSequence', 'IntegerMinimizerExtraction',
           'IntegerGapClusterLower', 'IntegerGapGlobalLower', 'MinimizerExtractionAudit'}
attempts = [json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')
            if p.name.split('_DegreeSix_')[-1].split('.')[0] in modules]
stats = {'attempts': len(attempts), 'failed_attempts': sum(a['returncode'] != 0 for a in attempts),
         'maximum_seconds': max(a['elapsed_seconds'] for a in attempts)}
p = SESSION / 'session.md'
updates[p] = p.read_text() + '\n## Jalon : extraction réelle et minoration globale\n\n' + brief.replace('(experiments/', '(../../experiments/') + (
    f'\nTentatives archivées : {stats["attempts"]}, dont {stats["failed_attempts"]} échecs ; '
    f'maximum {stats["maximum_seconds"]:.3f}s. Les échecs sont conservés avec sources et empreintes. '
    'Vingt-trois générateurs et neuf dépendances figées contrôlés. Rejeu : '
    '`timeout 590s python3 -B experiments/lean_global_20261012/verify_minimizer_extraction.py`, '
    'puis `--resume ' + REPORT.parent.name + ' ' + r['phase1_sha256'] + '`. '
    'Chaque lot reste sous 590s ; la somme dépasse dix minutes. Un processus Lean au rejeu '
    'et deux threads par processus. Revue locale de l’auteur, sans revue indépendante '
    'revendiquée. Aucun réseau, sous-agent, commit ou publication. Les 24 nouveaux théorèmes '
    'ferment extraction, faisabilité limite, CP des profils réels et minoration globale ; '
    'ils ne ferment pas la majoration ni la récupération.\n')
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
integrity = {
    'status': STATUS, 'verification': rel, 'formal_entry': entry_id,
    'historical_protected': len(protected), 'historical_sources_unchanged': True,
    'previous_milestone_inputs_preserved': r['previous_milestone_inputs_preserved'],
    'registry_prior_entries_preserved': True, 'development_attempts': stats,
    'goal_complete': False, 'no_commit': True, 'full_tensor_norm_asymptotic_formalized': False,
    'registry_sha256': sha(registry_path), 'replay_batches': r['replay_batches'],
    'source_sha256': {str(p.relative_to(REPO)): sha(p) for p in updates}}
(SESSION / 'minimizer_extraction_final_integrity.json').write_text(json.dumps(integrity, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'status': STATUS, 'modules': 171, 'audited_declarations': 983,
                  'new_theorems': 24, 'formal_entries': len(actual['formal_verifications']),
                  'elapsed_seconds': r['elapsed_seconds']}, ensure_ascii=False))

#!/usr/bin/env python3
"""Record the reviewed extension and synchronized manuscript; retain every prior milestone."""
from pathlib import Path
import copy
import importlib.util
import json
import os
import sys

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
FOLLOW = REPO / 'experiments/lean_general_followthrough_20261013'
spec = importlib.util.spec_from_file_location('followthrough_verifier', FOLLOW / 'verify.py')
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
TITLE = 'Lean : corps des optima, noyau spectral général et contre-exemples — 13 octobre 2026'
INTEGRITY = SESSION / 'final_integrity.json'
PDF_REPORT = SESSION / 'verification.json'
CHANGED = {'FCL-083', 'FCL-135', 'FCL-220'}


def finalize(folder):
    v.check(folder)
    r = v.read(folder / 'verification.json')
    registry_path = REPO / 'reports/claims.json'
    assert v.read(registry_path) == v.BEFORE
    pdf = v.read(PDF_REPORT)
    assert pdf['status'] == 'PASS_WSL_MANUSCRIPT_V0_5_FOLLOWTHROUGH_SYNC'
    assert pdf['lean_validation_sha256'] == v.sha(folder / 'verification.json')
    assert all(v.sha(REPO / p) == h for p, h in pdf['artifacts_sha256'].items())
    rel = str((folder / 'verification.json').relative_to(REPO))
    scope = r['followthrough_scope']
    brief = f'''**Les corps des couplages optimaux D6 sont désormais raccordés dans Lean à leur énergie de degré six.** Pour tout profil éventuellement CP sur une classe résiduelle non vide et tout couplage physiquement faisable dont la vraie énergie est E*, Lean extrait une graine CP assez grande, dérive la rationalité et le centrage des charges, puis une solution stationnaire même si le Laplacien est singulier. Le corps des 4096 cellules spatiales contient ℚ(E*), au moins une cellule est irrationnelle et, si toutes sont algébriques, son degré est divisible par 6. L’égalité énergétique optimale est explicite ; ni appartenance au corps, ni inversibilité ou symétrie ne sont supposées. Le dernier wrapper utilise l’algébricité des cellules spatiales, exactement comme le manuscrit. Le degré minimal du corps du témoin particulier reste ouvert.

Le vrai supremum tensoriel à m états et T modes indépendants, ses faces et le changement probabilités/amplitudes sont compilés. Un candidat réel GH est construit à partir de tenseurs naturels CP et sa norme est identifiée sous stationnarité positive explicite. Existence de cette racine, réduction du minimum général, FCL-071/072 et raccord opérationnel général restent ouverts. PB général reste clos dans la portée précise de G028 : même canonique éventuellement CP, minimum sur toute classe admissible non vide, sans classification à petit q.

Deux contre-exemples historiques sont compilés : FCL-083, variance globalement minimale 4/25 mais équation propre perdue et vraie énergie EReal strictement supérieure au test de Rayleigh ; FCL-135, témoin équilibré éventuellement CP sur q≡29mod42 dont l’orbitope complet exclut tout profil CP de norme N0. Pour 083, la comparaison avant/après échange demeure distincte du noyau compilé. Des lemmes de rigidité déduisent une orientation fixe depuis un vrai rayon affine proche ; une séparation uniforme de E* en den(x)^−6 est prouvée. Le liminf strict des incréments fixes, la borne de hauteur des vraies énergies, la constante explicite et Presburger restent ouverts : FCL-220 n’est que partiellement formalisé, FCL-221 reste ouvert.

Le [certificat]({rel}) couvre **{len(r['builds'])}modules et{r['audited_declarations']}déclarations publiques auditées, dont{r['new_audited_declarations']}nouveaux théorèmes**. Les 310 objets et 466 entrées de G028 sont conservés ; les{r['freshly_recompiled_modules']}nouveaux modules sont fraîchement recompilés en{r['replay_batches'][0]['elapsed_seconds']:.3f}s, avec 36 générateurs et 9 dépendances épinglées. Aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les versions 0.2/0.3/0.4 sont préservés ; 109 tentatives de développement, échecs inclus, ont sources, journaux et métadonnées exacts. Le générateur dynamique historique est vérifié sur son instantané G028. Quatre contre-revues, sous-agents Sol Max sans Ultra.

Le manuscrit **0.5-local** et son PDF WSL de {pdf['pages']} pages synchronisent cette frontière. Le registre garde 262 affirmations scientifiques et atteint 31 jalons formels. Aucune nouvelle source primaire extérieure n’a été auditée ; antériorité non établie. Objectif intégral encore inachevé ; tout local, sans commit ni publication.
'''
    updates = {}
    def local_brief(path):
        return brief.replace('](' + rel + ')', '](' + os.path.relpath(folder / 'verification.json', path.parent) + ')')
    for name in ('README.md', 'STATE.md', 'RESEARCH_QUESTION.md', 'formal/degree_six/README.md',
                 'manuscripts/degree_six/README.md', 'reports/lab_status_20261012.md',
                 'experiments/lean_global_20261012/tensor_limit_obligations.md'):
        path = REPO / name
        first, rest = path.read_text().split('\n', 1)
        assert TITLE not in rest
        updates[path] = first + '\n\n## ' + TITLE + '\n\n' + local_brief(path) + '\n' + rest.lstrip('\n')
    for name in ('formal/degree_six/FORMALIZATION_PLAN.md', 'experiments/lean_global_20261012/session.md',
                 'experiments/lean_general_followthrough_20261013/session.md'):
        path = REPO / name
        assert TITLE not in path.read_text()
        updates[path] = path.read_text() + '\n## ' + TITLE + '\n\n' + local_brief(path)
    registry = copy.deepcopy(v.BEFORE)
    before_claims = {}
    for claim in registry['claims']:
        cid = claim['id']
        if cid not in CHANGED:
            continue
        before_claims[cid] = copy.deepcopy(claim)
        claim['evidence'].extend([rel, 'experiments/lean_general_followthrough_20261013/scope.json'])
        if cid == 'FCL-083':
            claim['status'] = [x for x in claim['status'] if x != 'aucune formalisation compilée']
            claim['status'].append('noyau du contre-exemple formalisé et compilé :18cellules, variance universellement minimale, Rayleigh, défaut propre et vraie énergie EReal ; comparaison avant/après échange non emballée')
            claim['formal_correspondence'] = scope['historical_counterexamples'][cid]
        elif cid == 'FCL-135':
            claim['status'].append('contre-exemple formalisé et compilé sur toute la classe q≡29mod42 ; vraie CP éventuelle et exclusion de tous les profils CP minimaux dans l’orbitope complet')
            claim['novelty'] = claim['novelty'].replace('aucune formalisation compilée',
                'formalisation compilée du contre-exemple sous ses paramètres explicites ; priorité toujours non établie')
            claim['formal_correspondence'] = scope['historical_counterexamples'][cid]
        else:
            claim['status'].append('formalisation Lean PARTIELLE : NP53.1 pour tous couplages optimaux D6 à profil éventuellement CP ; rigidité affine et séparation den^-6 compilées ; NP53.2–4 complètes restent ouvertes')
            claim['formal_correspondence'] = {
                'NP53.1': scope['np53_1'],
                'affine_ray_ingredient': scope['affine_ray_structure'],
                'separation_ingredient': scope['uniform_rational_separation'],
                'full_claim_closed': False}
            claim['novelty'] = claim['novelty'].replace(
                'Aucune priorité, indécidabilité, borne de mémoire ou formalisation compilée revendiquée.',
                'NP53.1 et des ingrédients de rigidité/séparation sont compilés ; NP53.2–4 complètes restent ouvertes. Aucune priorité, indécidabilité ou borne de mémoire revendiquée.')
    registry['formal_verifications'].append({
        'id': 'LEAN-GENERAL-SPECTRAL-ARITHMETIC-COUNTEREXAMPLES-20261013', 'date': '2026-10-13',
        'status': r['status'], 'language': 'Lean 4', 'lean': r['lean'],
        'mathlib_commit': r['dependencies']['mathlib'], 'base_commit': r['base_commit'],
        'modules': list(r['builds']), 'audited_declarations': r['audited_declarations'],
        'new_audited_declarations': r['new_audited_declarations'], 'preserved_compiled_modules': 310,
        'freshly_recompiled_modules': r['freshly_recompiled_modules'],
        'verification': rel, 'verification_sha256': v.sha(folder / 'verification.json'),
        'source_manifest': r['source_sha256'], 'scope': scope, 'scientific_claims_before': before_claims,
        'new_axioms': False, 'sorry': False, 'native_decide': False,
        'full_historical_arithmetic_claims_closed': False, 'goal_complete': False,
        'novelty_established': False, 'external_publication': False})
    registry['manuscript_drafts'].append(pdf['registry_draft'])
    registry['manuscript_outputs'].append(pdf['registry_output'])
    v.write(registry_path, registry)
    for path, text in updates.items():
        path.write_text(text)
    tracked = list(updates) + [registry_path, PDF_REPORT, Path(__file__), FOLLOW / 'progress_and_remaining.md', SESSION / 'verification_independent_review.md']
    tracked += [REPO / p for p in pdf['artifacts_sha256']]
    tracked += [p for attempt in sorted(SESSION.glob('attempt[0-9][0-9][0-9]'))
                for p in sorted(attempt.iterdir()) if p.is_file()]
    tracked.append(FOLLOW / 'next_general_gh_root_plan.md')
    v.write(INTEGRITY, {'status': 'PASS_GENERAL_FOLLOWTHROUGH_FINALIZATION',
        'verification': rel, 'verification_sha256': v.sha(folder / 'verification.json'),
        'goal_complete': False, 'no_commit': True,
        'source_sha256': {str(p.relative_to(REPO)): v.sha(p) for p in tracked}})
    check(folder)


def check(folder):
    v.check(folder)
    registry = v.read(REPO / 'reports/claims.json')
    assert len(registry['claims']) == 262 and len(registry['formal_verifications']) == 31
    assert registry['formal_verifications'][:-1] == v.BEFORE['formal_verifications']
    assert registry['manuscript_drafts'][:-1] == v.BEFORE['manuscript_drafts']
    assert registry['manuscript_outputs'][:-1] == v.BEFORE['manuscript_outputs']
    for old, current in zip(v.BEFORE['claims'], registry['claims']):
        if old['id'] not in CHANGED:
            assert old == current
    assert all(registry[k] == value for k, value in v.BEFORE.items()
               if k not in {'claims', 'formal_verifications', 'manuscript_drafts', 'manuscript_outputs'})
    assert registry['formal_verifications'][-1]['verification_sha256'] == v.sha(folder / 'verification.json')
    integrity = v.read(INTEGRITY)
    assert all(v.sha(REPO / p) == h for p, h in integrity['source_sha256'].items())
    result = {'status': 'PASS_GENERAL_FOLLOWTHROUGH_COMPLETION_CHECKS',
              'verification_sha256': v.sha(folder / 'verification.json'),
              'modules': len(v.MODULES), 'audited_declarations': 1864 + len(v.NAMES),
              'formal_entries': 31, 'general_pb_fcl140_closed_in_previous_scope': True,
              'np53_1_compiled': True, 'full_objective_complete': False, 'no_commit': True}
    v.write(SESSION / 'completion_checks.json', result)
    print(json.dumps(result))


if __name__ == '__main__':
    assert len(sys.argv) == 3 and sys.argv[1] in {'--finalize', '--check'}
    folder = v.GLOBAL / sys.argv[2]
    (finalize if sys.argv[1] == '--finalize' else check)(folder)

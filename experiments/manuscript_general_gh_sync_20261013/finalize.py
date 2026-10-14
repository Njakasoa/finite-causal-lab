#!/usr/bin/env python3
"""Synchronize a verified GH value milestone without closing open classification."""
from pathlib import Path
import copy
import importlib.util
import json
import os
import sys

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
GH = REPO / 'experiments/lean_general_gh_20261013'
spec = importlib.util.spec_from_file_location('gh_verifier', GH / 'verify.py')
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
PDF_REPORT = SESSION / 'verification.json'
INTEGRITY = SESSION / 'final_integrity.json'
TITLE = 'Lean : valeur exacte du minimum GH général à tout q positif — 13 octobre 2026'


def finalize(folder):
    v.check(folder)
    report_path = folder / 'verification.json'
    r = v.read(report_path); scope = r['general_gh_scope']
    registry_path = REPO / 'reports/claims.json'
    assert v.read(registry_path) == v.BEFORE
    pdf = v.read(PDF_REPORT)
    assert pdf['status'] == 'PASS_WSL_MANUSCRIPT_V0_6_GENERAL_GH_SYNC'
    assert pdf['lean_validation_sha256'] == v.sha(report_path)
    assert all(v.sha(REPO / p) == h for p, h in pdf['artifacts_sha256'].items())
    rel = str(report_path.relative_to(REPO))
    brief = f'''**La valeur du vrai minimum relaxé GH est maintenant compilée pour tous m,T≥2, q≥1 et 0<r<m.** Le domaine contient tous les tenseurs réels non négatifs de masse n=mq+r dont les marges à un indice sont naturelles. Le minimum de la vraie norme multilinéaire sur T profils indépendants non négatifs de norme lT unitaire, bords inclus, est égal au supremum sur z>0 du quotient (a z^k+b z^(k+1))/((m−r)+r z^T). Les paramètres sont exacts : H=r(q+1), k=⌊TH/n⌋, b=TH modulo n, a=n−b. Le cas b=0 et les indices k=0,T−1 sont inclus. La racine z>1 est construite à partir de F(1)=T(m−r)r>0 ; son existence n’est pas une prémisse du théorème final. L’unicité du maximiseur scalaire est aussi compilée, après dérivation réelle de la condition stationnaire.

Un vrai candidat est produit par réalisation CP naturelle puis division par une échelle positive. Ses marges sont exactement q/q+1 et sa norme égale le quotient. La borne inférieure compare tous les concurrents réels à marges entières, sans supposer équilibre, support, symétrie ou connexité : elle choisit r marges de somme≥r(q+1) séparément dans chaque mode puis applique la sécante entière. La compacité du domaine, la continuité de la vraie norme, l’atteinte du vrai infimum, les permutations indépendantes, les mélanges contractants et une descente finie vers un minimiseur équilibré sont aussi compilés.

**FCL-061 reste partiellement formalisé** : la valeur exacte et l’atteinte sont établies ; la nécessité de toutes les conditions de couche pour TOUS les minimiseurs reste ouverte. Existence d’un minimiseur équilibré ne signifie pas équilibre de chaque minimiseur. GH.5 entier, FCL-071/072, limites IG et raccord causal généraux, exigences pondérées et anciennes normalisations restent dans l’objectif. PB général conserve sa portée G028 ; NP53.1 et les contre-exemples du jalon G029 sont préservés. Incréments fixes, hauteur et Presburger complets restent ouverts.

Le [certificat]({rel}) couvre **{len(r['builds'])} modules et {r['audited_declarations']} déclarations publiques auditées**, dont {r['new_audited_declarations']} nouveaux théorèmes. Les 322 objets et 496 entrées G029 sont conservés ; {r['freshly_recompiled_modules']} nouveaux modules sont fraîchement recompilés. Neuf dépendances épinglées, 37 contrôles de génération, aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les manuscrits0.2–0.5 sont préservés ; les sources, journaux et paramètres de chaque essai, y compris les échecs, sont archivés. Les sous-agents utilisent Sol, effort Max, jamais Ultra.

Le manuscrit **0.6-local**, PDF WSL de {pdf['pages']} pages, actualise la carte de couverture sans modifier les 14 énoncés, 13 preuves et 15 références antérieurs. Le registre reste à 262 affirmations et atteint 32 jalons formels. Aucun nouvel audit primaire extérieur ; antériorité non établie. Objectif intégral inachevé, tout local, sans commit ni publication.
'''
    updates = {}
    def local(path):
        return brief.replace('](' + rel + ')', '](' + os.path.relpath(report_path, path.parent) + ')')
    for name in ('README.md', 'STATE.md', 'RESEARCH_QUESTION.md', 'formal/degree_six/README.md',
                 'manuscripts/degree_six/README.md', 'reports/lab_status_20261012.md',
                 'experiments/lean_global_20261012/tensor_limit_obligations.md'):
        path = REPO / name
        first, rest = path.read_text().split('\n', 1)
        assert TITLE not in rest
        updates[path] = first + '\n\n## ' + TITLE + '\n\n' + local(path) + '\n' + rest.lstrip('\n')
    for name in ('formal/degree_six/FORMALIZATION_PLAN.md', 'experiments/lean_global_20261012/session.md',
                 'experiments/lean_general_gh_20261013/session.md'):
        path = REPO / name
        assert TITLE not in path.read_text()
        updates[path] = path.read_text() + '\n## ' + TITLE + '\n\n' + local(path)
    registry = copy.deepcopy(v.BEFORE)
    claim = next(c for c in registry['claims'] if c['id'] == 'FCL-061')
    before_claim = copy.deepcopy(claim)
    claim['status'] = [x for x in claim['status'] if x != 'aucune formalisation compilée']
    claim['status'].append('formalisation Lean PARTIELLE : valeur du vrai minimum relaxé, témoin CP et supremum scalaire pour tous q≥1 ; classification de TOUS les minimiseurs encore ouverte')
    claim['evidence'].extend([rel, 'experiments/lean_general_gh_20261013/scope.json'])
    claim['formal_correspondence'] = scope['fcl061_correspondence']
    registry['formal_verifications'].append({
        'id': 'LEAN-GENERAL-GH-RELAXED-MINIMUM-20261013', 'date': '2026-10-13',
        'status': r['status'], 'language': 'Lean 4', 'lean': r['lean'],
        'mathlib_commit': r['dependencies']['mathlib'], 'base_commit': r['base_commit'],
        'modules': list(r['builds']), 'audited_declarations': r['audited_declarations'],
        'new_audited_declarations': r['new_audited_declarations'], 'preserved_compiled_modules': 322,
        'freshly_recompiled_modules': r['freshly_recompiled_modules'],
        'verification': rel, 'verification_sha256': v.sha(report_path),
        'source_manifest': r['source_sha256'], 'scope': scope, 'scientific_claim_before': before_claim,
        'full_fcl061_claim_closed': False, 'goal_complete': False,
        'new_axioms': False, 'sorry': False, 'native_decide': False,
        'novelty_established': False, 'external_publication': False})
    registry['manuscript_drafts'].append(pdf['registry_draft'])
    registry['manuscript_outputs'].append(pdf['registry_output'])
    v.write(registry_path, registry)
    for path, text in updates.items(): path.write_text(text)
    tracked = list(updates) + [registry_path, PDF_REPORT, Path(__file__)]
    tracked += [REPO / p for p in pdf['artifacts_sha256']]
    tracked += [p for attempt in SESSION.glob('attempt[0-9][0-9][0-9]')
                for p in sorted(attempt.iterdir()) if p.is_file()]
    for name in ('verification_independent_review.md', 'progress_and_remaining.md'):
        tracked.append(SESSION / name)
    v.write(INTEGRITY, {'status': 'PASS_GENERAL_GH_FINALIZATION',
        'verification': rel, 'verification_sha256': v.sha(report_path),
        'goal_complete': False, 'no_commit': True,
        'source_sha256': {str(p.relative_to(REPO)): v.sha(p) for p in tracked}})
    check(folder)


def check(folder):
    v.check(folder)
    registry = v.read(REPO / 'reports/claims.json')
    assert len(registry['claims']) == 262 and len(registry['formal_verifications']) == 32
    assert registry['formal_verifications'][:-1] == v.BEFORE['formal_verifications']
    assert registry['manuscript_drafts'][:-1] == v.BEFORE['manuscript_drafts']
    assert registry['manuscript_outputs'][:-1] == v.BEFORE['manuscript_outputs']
    for old, current in zip(v.BEFORE['claims'], registry['claims']):
        if old['id'] != 'FCL-061': assert old == current
    assert all(registry[k] == value for k, value in v.BEFORE.items()
               if k not in {'claims', 'formal_verifications', 'manuscript_drafts', 'manuscript_outputs'})
    assert registry['formal_verifications'][-1]['verification_sha256'] == v.sha(folder / 'verification.json')
    integrity = v.read(INTEGRITY)
    assert all(v.sha(REPO / p) == h for p, h in integrity['source_sha256'].items())
    result = {'status': 'PASS_GENERAL_GH_COMPLETION_CHECKS',
              'verification_sha256': v.sha(folder / 'verification.json'),
              'modules': len(v.MODULES), 'audited_declarations': 2020 + len(v.NAMES),
              'formal_entries': 32, 'fcl061_value_all_q_compiled': True,
              'full_fcl061_classification_closed': False, 'full_objective_complete': False,
              'no_commit': True}
    v.write(SESSION / 'completion_checks.json', result)
    print(json.dumps(result))


if __name__ == '__main__':
    assert len(sys.argv) == 3 and sys.argv[1] in {'--finalize', '--check'}
    folder = v.GLOBAL / sys.argv[2]
    (finalize if sys.argv[1] == '--finalize' else check)(folder)

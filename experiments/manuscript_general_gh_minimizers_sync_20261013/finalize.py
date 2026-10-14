#!/usr/bin/env python3
"""Synchronize G031 and manuscript0.7 while preserving all previous milestones."""
from pathlib import Path
import copy
import importlib.util
import json
import os
import sys

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
GH = REPO / 'experiments/lean_general_gh_minimizers_20261013'
spec = importlib.util.spec_from_file_location('gh_minimizers_verifier', GH / 'verify.py')
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
PDF_REPORT = SESSION / 'verification.json'
INTEGRITY = SESSION / 'final_integrity.json'
TITLE = 'Lean : classification de tous les minimiseurs GH généraux — 13 octobre 2026'


def finalize(folder):
    v.check(folder)
    report_path = folder / 'verification.json'
    r = v.read(report_path); scope = r['general_gh_minimizers_scope']
    registry_path = REPO / 'reports/claims.json'
    assert v.read(registry_path) == v.BEFORE
    assert scope['fcl061_correspondence']['full_claim_closed'] is True
    pdf = v.read(PDF_REPORT)
    assert pdf['status'] == 'PASS_WSL_MANUSCRIPT_V0_7_GENERAL_GH_MINIMIZERS_SYNC'
    assert pdf['lean_validation_sha256'] == v.sha(report_path)
    assert all(v.sha(REPO / p) == h for p, h in pdf['artifacts_sha256'].items())
    required_notes = [SESSION / n for n in ('verification_independent_review.md',
        'progress_and_remaining.md', 'finalization_independent_review.md', 'visual_review.md')]
    required_notes.append(GH / 'validation_independent_review.md')
    assert all(p.exists() for p in required_notes)
    rel = str(report_path.relative_to(REPO))
    brief = f'''**Tous les minimiseurs de la relaxation GH générale sont maintenant caractérisés dans Lean.** Pour m,T≥2, q≥1 et 0<r<m, un tenseur réel non négatif de masse n=mq+r à marges naturelles minimise la vraie norme multilinéaire si et seulement s'il possède le profil GH à deux couches. Les groupes hauts, de cardinal r, sont indépendants dans chaque mode. Toutes les marges individuelles valent q/q+1 ; le support est dans les couches k et k+1, de masses a et b ; leurs quatre degrés sont constants et égaux à (T−k)a/(T(m−r)), (T−k−1)b/(T(m−r)), ka/(Tr) et (k+1)b/(Tr). Ici H=r(q+1), k=⌊TH/n⌋, b=TH modulo n et a=n−b. Les cas b=0, k=0 et k=T−1 sont inclus.

La nécessité part d'un minimiseur arbitraire du vrai domaine. La sélection des groupes hauts et l'égalité de la sécante entière imposent leurs sommes exactes et le support ; un test strictement positif atteint alors la vraie norme. La stationnarité des mT coordonnées indépendantes, démontrée par variation normalisée, les bornes q<λ<q+1 et l'intégralité des marges imposent l'équilibre individuel. Le double comptage ferme les quatre formules de degrés. La réciproque donne une vraie minimalité globale. Aucun équilibre, support, symétrie, connexité ou stationnarité n'est supposé au départ ; des cellules nulles sont admises. Aucune stationnarité d'un maximiseur arbitraire situé au bord n'est revendiquée.

**FCL-061 est formalisé dans son domaine tensoriel précis**, avec valeur et unique maximum scalaire G030 puis classification complète G031. Le domaine des cellules entières est distinct : FCL-062/GH.5, FCL-071/072, les limites IG et le raccord causal généraux restent ouverts. PB/FCL-140 demeure clos dans la portée G028, profil canonique éventuellement CP sur toute classe admissible non vide, horizon physique T, sans classification à petit q ni unicité générale. NP53.1 et les contre-exemples G029 sont préservés ; rayons entiers complets, hauteur, Presburger, corps minimal du témoin et correspondance historique exhaustive restent dans l'objectif.

Le [certificat]({rel}) couvre **{len(r['builds'])} modules et {r['audited_declarations']} déclarations publiques auditées**, dont {r['new_audited_declarations']} nouvelles. Les 331 objets et 526 entrées G030 sont conservés ; {r['freshly_recompiled_modules']} nouveaux modules sont fraîchement recompilés. Neuf dépendances épinglées, 38 contrôles de génération, aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les manuscrits0.2–0.6 sont préservés ; les 33 essais de développement ont sources, journaux et paramètres exacts, échecs inclus. Rejeu local hors ligne : {r['elapsed_seconds']:.3f}s. Sous-agents Sol, effort Max, jamais Ultra.

Le manuscrit **0.7-local**, PDF WSL de {pdf['pages']} pages, synchronise cette frontière sans modifier les 14 énoncés, 13 preuves et 15 références antérieurs. Le registre conserve 262 affirmations et atteint 33 jalons formels. Aucun nouvel audit primaire extérieur ; antériorité non établie. Objectif intégral inachevé, tout local, sans commit ni publication.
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
                 'experiments/lean_general_gh_minimizers_20261013/session.md'):
        path = REPO / name
        assert TITLE not in path.read_text()
        updates[path] = path.read_text() + '\n## ' + TITLE + '\n\n' + local(path)
    registry = copy.deepcopy(v.BEFORE)
    claim = next(c for c in registry['claims'] if c['id'] == 'FCL-061')
    before_claim = copy.deepcopy(claim)
    claim['status'] = [x for x in claim['status'] if not x.startswith('formalisation Lean PARTIELLE')
                       and x != 'aucune formalisation compilée']
    claim['status'].append('formalisation Lean compilée complète dans la portée tensorielle m,T≥2,q≥1,0<r<m : valeur, maximum scalaire unique, q<λ<q+1 et équivalence caractérisant TOUS les minimiseurs réels à marges naturelles')
    claim['evidence'].extend([rel, 'experiments/lean_general_gh_minimizers_20261013/scope.json'])
    claim['formal_correspondence'] = scope['fcl061_correspondence']
    registry['formal_verifications'].append({
        'id': 'LEAN-GENERAL-GH-ALL-MINIMIZERS-20261013', 'date': '2026-10-13',
        'status': r['status'], 'language': 'Lean 4', 'lean': r['lean'],
        'mathlib_commit': r['dependencies']['mathlib'], 'base_commit': r['base_commit'],
        'modules': list(r['builds']), 'audited_declarations': r['audited_declarations'],
        'new_audited_declarations': r['new_audited_declarations'], 'preserved_compiled_modules': 331,
        'freshly_recompiled_modules': r['freshly_recompiled_modules'],
        'verification': rel, 'verification_sha256': v.sha(report_path),
        'source_manifest': r['source_sha256'], 'scope': scope, 'scientific_claim_before': before_claim,
        'full_fcl061_claim_closed': True, 'tensorial_scope_only': True, 'goal_complete': False,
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
    tracked += required_notes
    assert all(p.exists() for p in tracked)
    v.write(INTEGRITY, {'status': 'PASS_GENERAL_GH_MINIMIZERS_FINALIZATION',
        'verification': rel, 'verification_sha256': v.sha(report_path),
        'goal_complete': False, 'no_commit': True,
        'source_sha256': {str(p.relative_to(REPO)): v.sha(p) for p in tracked}})
    check(folder)


def check(folder):
    v.check(folder)
    registry = v.read(REPO / 'reports/claims.json')
    assert len(registry['claims']) == 262 and len(registry['formal_verifications']) == 33
    assert registry['formal_verifications'][:-1] == v.BEFORE['formal_verifications']
    assert registry['manuscript_drafts'][:-1] == v.BEFORE['manuscript_drafts']
    assert registry['manuscript_outputs'][:-1] == v.BEFORE['manuscript_outputs']
    for old, current in zip(v.BEFORE['claims'], registry['claims']):
        if old['id'] != 'FCL-061': assert old == current
    claim = next(c for c in registry['claims'] if c['id'] == 'FCL-061')
    assert claim['formal_correspondence']['full_claim_closed'] is True
    report_path = folder / 'verification.json'
    report = v.read(report_path)
    assert claim['formal_correspondence'] == report['general_gh_minimizers_scope']['fcl061_correspondence']
    assert claim['statement'] == next(c for c in v.BEFORE['claims'] if c['id'] == 'FCL-061')['statement']
    assert all(registry[k] == value for k, value in v.BEFORE.items()
               if k not in {'claims', 'formal_verifications', 'manuscript_drafts', 'manuscript_outputs'})
    assert registry['formal_verifications'][-1]['verification_sha256'] == v.sha(folder / 'verification.json')
    assert registry['formal_verifications'][-1]['full_fcl061_claim_closed'] is True
    integrity = v.read(INTEGRITY)
    assert integrity['status'] == 'PASS_GENERAL_GH_MINIMIZERS_FINALIZATION'
    assert integrity['verification'] == str(report_path.relative_to(REPO))
    assert integrity['verification_sha256'] == v.sha(report_path)
    assert integrity['goal_complete'] is False and integrity['no_commit'] is True
    pdf = v.read(PDF_REPORT)
    assert pdf['status'] == 'PASS_WSL_MANUSCRIPT_V0_7_GENERAL_GH_MINIMIZERS_SYNC'
    assert pdf['lean_validation_sha256'] == v.sha(report_path)
    assert all(v.sha(REPO / p) == h for p, h in pdf['artifacts_sha256'].items())
    expected = [REPO / p for p in ('README.md', 'STATE.md', 'RESEARCH_QUESTION.md',
        'formal/degree_six/README.md', 'manuscripts/degree_six/README.md',
        'reports/lab_status_20261012.md', 'experiments/lean_global_20261012/tensor_limit_obligations.md',
        'formal/degree_six/FORMALIZATION_PLAN.md', 'experiments/lean_global_20261012/session.md',
        'experiments/lean_general_gh_minimizers_20261013/session.md', 'reports/claims.json')]
    expected += [PDF_REPORT, Path(__file__)] + [REPO / p for p in pdf['artifacts_sha256']]
    expected += [p for attempt in SESSION.glob('attempt[0-9][0-9][0-9]')
                 for p in sorted(attempt.iterdir()) if p.is_file()]
    expected += [SESSION / n for n in ('verification_independent_review.md',
        'progress_and_remaining.md', 'finalization_independent_review.md', 'visual_review.md')]
    expected.append(GH / 'validation_independent_review.md')
    assert set(integrity['source_sha256']) == {str(p.relative_to(REPO)) for p in expected}
    assert all(v.sha(REPO / p) == h for p, h in integrity['source_sha256'].items())
    result = {'status': 'PASS_GENERAL_GH_MINIMIZERS_COMPLETION_CHECKS',
              'verification_sha256': v.sha(folder / 'verification.json'),
              'modules': len(v.MODULES), 'audited_declarations': 2105 + len(v.NAMES),
              'formal_entries': 33, 'fcl061_value_all_q_compiled': True,
              'full_fcl061_classification_closed': True, 'tensorial_scope_only': True,
              'full_objective_complete': False, 'no_commit': True}
    v.write(SESSION / 'completion_checks.json', result)
    print(json.dumps(result))


if __name__ == '__main__':
    assert len(sys.argv) == 3 and sys.argv[1] in {'--finalize', '--check'}
    folder = v.GLOBAL / sys.argv[2]
    (finalize if sys.argv[1] == '--finalize' else check)(folder)

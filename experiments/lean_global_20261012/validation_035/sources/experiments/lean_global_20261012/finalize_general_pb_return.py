#!/usr/bin/env python3
"""Record a reviewed/replayed PB milestone without modifying previous certificates."""
from pathlib import Path
import copy
import importlib.util
import json
import os
import sys

SESSION = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('return_verifier', SESSION / 'verify_general_pb_return.py')
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
REPO = v.REPO
PDF_REPORT = REPO / 'experiments/manuscript_pb_return_sync_20261013/verification.json'
INTEGRITY = SESSION / 'general_pb_return_final_integrity.json'
TITLE = 'Lean : minimum PB général et réalisabilité CP — 13 octobre 2026'


def finalize(folder):
    v.check(folder)
    report = folder / 'verification.json'; r = v.read(report); scope = r['general_pb_return_scope']
    assert scope['general_pb_claim_fcl140_closed']
    registry_path = REPO / 'reports/claims.json'
    assert v.read(registry_path) == v.BEFORE
    pdf = v.read(PDF_REPORT)
    assert pdf['status'] == 'PASS_WSL_MANUSCRIPT_V0_4_PB_SYNC'
    assert pdf['lean_validation_sha256'] == v.sha(report)
    assert all(v.sha(REPO / p) == h for p, h in pdf['artifacts_sha256'].items())
    rel = str(report.relative_to(REPO))
    brief = f'''**Le minimum PB général sur chaque classe CP admissible non vide est maintenant formalisé et compilé.** Pour m,T≥2 et 0<r<m, tout profil éventuellement CP est réalisé à un indice assez grand, q≥2mT. Le retour construit une population rationnelle équilibrée, efface ses dénominateurs, équilibre les blocs du même clone et revient exactement aux m labels. Le quotient est identifié au même profil canonique dans toute la classe ; sa réalisabilité CP éventuelle, son minimum global et la somme quadratique historique N0 sont déduits. Les périodes sont positives, les résidus valides et les produits pente×période entiers ; une vraie graine CP assez grande témoigne de la non-vacuité de la classe. Aucun classement des optima à petit q n'est affirmé.

Le support IG, ses marges et leur invariance par permutation sont explicites. Les charges centrées et la normalisation sont démontrées pour les profils concernés ; le raccord au dual physique utilise horizon=T. Un vrai couplage faisable et minimisant est construit. Les comparaisons concernent les vrais infima/suprema EReal, y compris +∞ ; aucune unicité ni finitude générale du minimum n'est ajoutée. La dilation est uniquement une comparaison mathématique, sans mémoire opérationnelle supplémentaire. FCL-140 reçoit cette correspondance compilée ; les résultats spectraux/opérationnels généraux hors D6, les conséquences NP53 complètes et le rattrapage historique restent ouverts.

Le [certificat]({rel}) couvre **{len(r['builds'])} modules et {r['audited_declarations']} déclarations auditées, dont {r['new_audited_declarations']} nouveaux théorèmes**. Les 289 modules de026 et ses 433 entrées sont conservés ; {r['freshly_recompiled_modules']} nouveaux modules sont fraîchement recompilés, avec 35 générateurs, 9 dépendances épinglées et {len(r['source_sha256'])} entrées gelées. Aucun avertissement, sorry, admit, native_decide ou nouvel axiome. Les 4976 fichiers historiques protégés et les manuscrits0.2/0.3 sont conservés. Rejeu local hors ligne : {r['elapsed_seconds']:.3f}s. Sous-agents Sol, effort Max.

Le manuscrit **0.4-local**, PDF WSL de {pdf['pages']} pages, synchronise la nouvelle carte des preuves. Les tentatives CP initiales sans snapshot source sont signalées explicitement ; leurs journaux sont conservés, sans empreinte source reconstituée. Les versions finales sont archivées et fraîchement rejouées. Antériorité non établie ; objectif intégral actif, tout local, sans commit ni publication.
'''
    updates = {}
    def prepend(path):
        first, rest = path.read_text().split('\n', 1)
        assert TITLE not in rest
        local = brief.replace('](' + rel + ')', '](' + os.path.relpath(report, path.parent) + ')')
        updates[path] = first + '\n\n## ' + TITLE + '\n\n' + local + '\n' + rest.lstrip('\n')
    for name in ('README.md', 'STATE.md', 'RESEARCH_QUESTION.md', 'formal/degree_six/README.md',
                 'manuscripts/degree_six/README.md', 'reports/lab_status_20261012.md',
                 'experiments/lean_global_20261012/tensor_limit_obligations.md'):
        prepend(REPO / name)
    for name in ('formal/degree_six/FORMALIZATION_PLAN.md', 'experiments/lean_global_20261012/session.md'):
        path = REPO / name
        local = brief.replace('](' + rel + ')', '](' + os.path.relpath(report, path.parent) + ')')
        updates[path] = path.read_text() + '\n## ' + TITLE + '\n\n' + local
    registry = copy.deepcopy(v.BEFORE)
    old_claim = next(c for c in registry['claims'] if c['id'] == 'FCL-140')
    prior_claim = copy.deepcopy(old_claim)
    old_claim['status'].append('formalisation Lean compilée de PB.1 asymptotique sur toute classe CP éventuelle admissible non vide ; aucun classement des optima à petit q')
    old_claim['evidence'].extend([rel, str(v.SCOPE_PATH.relative_to(REPO)),
                                 'experiments/lean_global_20261012/general_pb_general_final_review_20261013.md'])
    old_claim['formal_correspondence'] = scope['fcl140_correspondence']
    old_claim['novelty'] = old_claim['novelty'].replace('aucune formalisation compilée',
        'PB général formalisé et compilé sous les hypothèses explicites du nouveau certificat ; antériorité toujours non établie')
    registry['formal_verifications'].append({
        'id': 'LEAN-GENERAL-PB-CANONICAL-RETURN-CP-20261013', 'date': '2026-10-13',
        'status': r['status'], 'language': 'Lean 4', 'lean': r['lean'],
        'mathlib_commit': r['dependencies']['mathlib'], 'base_commit': r['base_commit'],
        'modules': list(r['builds']), 'audited_declarations': r['audited_declarations'],
        'new_audited_declarations': r['new_audited_declarations'],
        'preserved_compiled_modules': 289, 'freshly_recompiled_modules': r['freshly_recompiled_modules'],
        'verification': rel, 'verification_sha256': v.sha(report), 'source_manifest': r['source_sha256'],
        'scope': scope, 'scientific_claim_before': prior_claim,
        'general_pb_claim_fcl140_closed': True, 'goal_complete': False,
        'new_axioms': False, 'sorry': False, 'native_decide': False,
        'novelty_established': False, 'external_publication': False})
    registry['manuscript_drafts'].append(pdf['registry_draft'])
    registry['manuscript_outputs'].append(pdf['registry_output'])
    v.write(registry_path, registry)
    for path, text in updates.items():
        path.write_text(text)
    tracked = list(updates) + [PDF_REPORT, registry_path]
    tracked += [REPO / p for p in pdf['artifacts_sha256']]
    v.write(INTEGRITY, {'status': 'PASS_GENERAL_PB_RETURN_FINALIZATION',
        'verification': rel, 'verification_sha256': v.sha(report), 'goal_complete': False,
        'no_commit': True, 'source_sha256': {str(p.relative_to(REPO)): v.sha(p) for p in tracked}})
    check(folder)


def check(folder):
    v.check(folder)
    r = v.read(folder / 'verification.json'); registry = v.read(REPO / 'reports/claims.json')
    assert len(registry['claims']) == 262 and len(registry['formal_verifications']) == 30
    assert registry['formal_verifications'][:-1] == v.BEFORE['formal_verifications']
    assert registry['manuscript_drafts'][:-1] == v.BEFORE['manuscript_drafts']
    assert registry['manuscript_outputs'][:-1] == v.BEFORE['manuscript_outputs']
    for old, current in zip(v.BEFORE['claims'], registry['claims']):
        if old['id'] != 'FCL-140':
            assert old == current
    assert all(registry[k] == val for k, val in v.BEFORE.items()
               if k not in {'claims', 'formal_verifications', 'manuscript_drafts', 'manuscript_outputs'})
    assert registry['formal_verifications'][-1]['verification_sha256'] == v.sha(folder / 'verification.json')
    integrity = v.read(INTEGRITY)
    assert all(v.sha(REPO / p) == h for p, h in integrity['source_sha256'].items())
    out = {'status': 'PASS_GENERAL_PB_RETURN_COMPLETION', 'modules': len(r['builds']),
           'audited_declarations': r['audited_declarations'], 'new_theorems': r['new_audited_declarations'],
           'formal_entries': 30, 'fcl140_closed': True, 'goal_complete': False, 'no_commit': True,
           'verification_sha256': v.sha(folder / 'verification.json')}
    v.write(SESSION / 'general_pb_return_completion_checks.json', out)
    print(json.dumps(out))


if __name__ == '__main__':
    assert len(sys.argv) == 3 and sys.argv[1] in {'--finalize', '--check'}
    folder = SESSION / sys.argv[2]
    (finalize if sys.argv[1] == '--finalize' else check)(folder)

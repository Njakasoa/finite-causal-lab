#!/usr/bin/env python3
"""Record a completed replay, preserving all historical registry entries."""
from pathlib import Path
import hashlib
import json

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
REPORT = SESSION / 'validation_001/verification.json'
report = json.loads(REPORT.read_text())
assert report['status'] == 'PASS_LEAN_POPULATION_AGGREGATION_LIFT_REPLICATION'
assert not report['global_pb_formalized'] and not report['full_tensor_norm_asymptotic_formalized']
assert report['new_audited_declarations'] == 47
assert report['audited_declarations'] == 261
assert len(report['builds']) == 36
elapsed = report['elapsed_seconds']
entry_id = 'LEAN-D6-POPULATION-LIFT-REPLICATION-20261012'
registry_path = REPO / 'reports/claims.json'
registry = json.loads(registry_path.read_text())
assert len(registry['claims']) == 262
assert entry_id not in {e['id'] for e in registry['formal_verifications']}
entry = {
    'id': entry_id, 'status': report['status'], 'date': '2026-10-12',
    'base_commit': report['base_commit'], 'language': 'Lean 4', 'lean': report['lean'],
    'mathlib_commit': report['dependencies']['mathlib'],
    'scope': 'Exact finite population aggregation and uniform lift, equality of extended energies, '
             'constructive replication of all finite upper certificates, and canonical D6 connection. '
             'Global PB and the tensor-norm limit remain unproved in Lean.',
    'modules': list(report['builds']), 'audited_declarations': report['audited_declarations'],
    'new_audited_declarations': report['new_audited_declarations'],
    'allowed_logical_axioms': report['allowed_logical_axioms'],
    'new_axioms': False, 'sorry': False, 'native_decide': False,
    'population_aggregation_and_uniform_lift_formalized': True,
    'extended_energy_equality_formalized': True,
    'replication_finite_certificates_formalized': True,
    'canonical_d6_population_connection_formalized': True,
    'global_profile_balancing_formalized': False, 'general_cp_iff_formalized': False,
    'full_tensor_norm_asymptotic_formalized': False,
    'remaining_obligations': report['remaining_obligations'],
    'novelty_established': False, 'external_publication': False,
    'verification': str(REPORT.relative_to(REPO)),
    'verification_sha256': hashlib.sha256(REPORT.read_bytes()).hexdigest(),
    'source_manifest': report['source_sha256'], 'elapsed_seconds': elapsed}
registry['formal_verifications'].append(entry)
registry_path.write_text(json.dumps(registry, ensure_ascii=False, indent=2)+'\n')

title = 'Rattrapage Lean : agrégation, levage et réplication — 12 octobre 2026'
brief = (
    'La nouvelle consigne est enregistrée dans AGENTS.md : achever le rattrapage formel avant '
    'de reprendre les recherches, puis formaliser en Lean avant chaque commit de recherche. '
    'Le [plan complet](formal/degree_six/FORMALIZATION_PLAN.md) conserve PB global, la limite '
    'tensorielle et les autres obligations historiques ; aucun jalon partiel ne clôt cet objectif.\n\n'
    'Le levage uniforme et l’agrégation sont maintenant compilés pour des partitions finies '
    'quelconques, avec catégories absentes, support et marges de chaque couche. Une identité '
    'de variance donne l’égalité des énergies EReal et l’équivalence constructive des certificats. '
    'La réplication est réversible aux seuils R/sR pour tout entier s>0. Le raccord au certificat '
    'canonique D6 est compilé.\n\n'
    f'Le [rejeu intégral](experiments/lean_global_20261012/validation_001/verification.json) '
    f'passe en {elapsed:.3f}s :36modules,261déclarations auditées dont47nouvelles, '
    'sans avertissement,sorry ni nouvel axiome. Les sources Lean préexistantes, le manuscrit et '
    'le PDF sont conservés. **PB global et la limite q³(Mq−λq)→C restent ouverts dans Lean.** '
    'Prochaines obligations : dual physique général non restreint, symétrie des modes et '
    'équilibrage rationnel terminant, puis fermeture PB et estimations asymptotiques. '
    'Tout reste local ; objectif actif, aucun nouveau résultat de recherche ni commit. '
    'Détails : [session](experiments/lean_global_20261012/session.md).\n')


def insert_after_title(path, text):
    old = path.read_text()
    first, rest = old.split('\n', 1)
    assert title not in old
    path.write_text(first+'\n\n## '+title+'\n\n'+text+'\n'+rest.lstrip('\n'))


for name in ['README.md', 'STATE.md', 'RESEARCH_QUESTION.md']:
    insert_after_title(REPO / name, brief)
formal_brief = brief.replace('(formal/degree_six/FORMALIZATION_PLAN.md)', '(FORMALIZATION_PLAN.md)')
formal_brief = formal_brief.replace('(experiments/', '(../../experiments/')
insert_after_title(REPO / 'formal/degree_six/README.md', formal_brief)
manuscript_brief = (
    'Le manuscrit et le PDF restent inchangés. La formalisation ajoute maintenant agrégation/levage '
    'avec catégories absentes, égalité des énergies étendues et réplication constructive des '
    'certificats, raccordés au profil D6. Rejeu complet :36modules,261déclarations auditées. '
    '**La comparaison PB globale et le théorème asymptotique entier ne sont pas encore '
    'formalisés.** Le rattrapage intégral reste actif avant toute nouvelle recherche. '
    'Voir [le plan](../../formal/degree_six/FORMALIZATION_PLAN.md) et '
    '[la validation](../../experiments/lean_global_20261012/validation_001/verification.json). '
    'Priorité historique non établie ; tout reste local.\n')
insert_after_title(REPO / 'manuscripts/degree_six/README.md', manuscript_brief)
session_path = SESSION / 'session.md'
session = session_path.read_text()
session += (
    f'\nRejeu effectivement terminé : **{report["status"]}**, {elapsed:.3f}s. '
    '36modules,261déclarations auditées dont47nouvelles, neuf générateurs vérifiés, '
    'neuf dépendances contrôlées. Aucun avertissement,sorry,admit,native_decide ou nouvel axiome ; '
    'seuls propext,Classical.choice,Quot.sound. '
    f'{report["historical_files_preserved"]}fichiers historiques protégés identiques. '
    'Les262affirmations et les trois entrées formelles historiques sont préservées. '
    '25tentatives de développement dont11échecs, maximum48,029s. '
    'Objectif global non achevé ; travail local non commité.\n')
session_path.write_text(session)
baseline = json.loads((SESSION / 'baseline_sha256.json').read_text())
allowed = {'AGENTS.md','README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md',
           'manuscripts/degree_six/README.md','reports/claims.json'}
protected = {p:h for p,h in baseline['files'].items() if p not in allowed}
assert all(hashlib.sha256((REPO/p).read_bytes()).hexdigest()==h for p,h in protected.items())
integrity = {'base_commit': baseline['base_commit'], 'historical_protected': len(protected),
             'historical_sources_unchanged': True, 'allowed_changed_files': sorted(allowed),
             'goal_complete': False, 'no_commit': True,
             'manuscript_sha256': hashlib.sha256((REPO/'manuscripts/degree_six/main.tex').read_bytes()).hexdigest(),
             'pdf_sha256': hashlib.sha256((REPO/'manuscripts/degree_six/main.pdf').read_bytes()).hexdigest()}
(SESSION/'final_integrity.json').write_text(json.dumps(integrity,indent=2)+'\n')
print(json.dumps({'status': report['status'],'formal_entry':entry_id,
                  'historical_protected':len(protected),'goal_complete':False}))

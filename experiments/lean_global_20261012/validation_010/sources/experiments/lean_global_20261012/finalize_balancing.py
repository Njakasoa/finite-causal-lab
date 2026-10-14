#!/usr/bin/env python3
"""Record the full PB-component replay; never claim global PB or the tensor limit."""
from pathlib import Path
import hashlib
import json

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
reports = []
for path in SESSION.glob('validation_*/verification.json'):
    data = json.loads(path.read_text())
    if data['status'] == 'PASS_LEAN_TERMINATING_POPULATION_AND_CLONE_BLOCK_BALANCING':
        reports.append((path, data))
assert reports, 'No completed PB replay'
REPORT, report = sorted(reports)[-1]
assert len(report['builds']) == 49
assert report['audited_declarations'] == 348
assert report['new_audited_declarations'] == 87
assert not report['global_pb_formalized']
assert not report['general_cp_iff_formalized']
assert not report['full_tensor_norm_asymptotic_formalized']
for path, digest in report['source_sha256'].items():
    assert hashlib.sha256((REPO / path).read_bytes()).hexdigest() == digest, path

registry_path = REPO / 'reports/claims.json'
assert hashlib.sha256(registry_path.read_bytes()).hexdigest() == report['registry_before_sha256']
registry = json.loads(registry_path.read_text())
assert len(registry['claims']) == 262 and len(registry['formal_verifications']) == 4
entry_id = 'LEAN-D6-TERMINATING-POPULATION-CLONE-BALANCING-20261012'
entry = {
    'id': entry_id, 'status': report['status'], 'date': '2026-10-12',
    'base_commit': report['base_commit'], 'language': 'Lean 4', 'lean': report['lean'],
    'mathlib_commit': report['dependencies']['mathlib'],
    'scope': 'Centered/unrestricted dual equivalence; constructed terminating rational mode '
             'balancing with all linear population invariants; clearing all denominators and '
             'finite label realization; terminating integer block balancing with energy '
             'certificates, block sums and bounds; composite balanced clone construction; '
             'two-level degree and marked-count divisibility lemmas. D6 arithmetic '
             'specialization, canonical quotient, global PB, general CP and tensor limit remain open.',
    'modules': list(report['builds']),
    'audited_declarations': report['audited_declarations'],
    'new_audited_declarations': report['new_audited_declarations'],
    'allowed_logical_axioms': report['allowed_logical_axioms'],
    'new_axioms': False, 'sorry': False, 'native_decide': False,
    'centered_unrestricted_energy_equality_formalized': True,
    'terminating_rational_population_balancing_formalized': True,
    'denominator_clearing_and_finite_label_realization_formalized': True,
    'terminating_integer_block_energy_balancing_formalized': True,
    'balanced_clone_composite_certificate_formalized': True,
    'two_level_block_count_and_divisibility_formalized': True,
    'global_profile_balancing_formalized': False,
    'general_cp_iff_formalized': False,
    'full_tensor_norm_asymptotic_formalized': False,
    'remaining_obligations': report['remaining_obligations'],
    'novelty_established': False, 'external_publication': False,
    'verification': str(REPORT.relative_to(REPO)),
    'verification_sha256': hashlib.sha256(REPORT.read_bytes()).hexdigest(),
    'source_manifest': report['source_sha256'],
    'elapsed_seconds': report['elapsed_seconds']}
registry['formal_verifications'].append(entry)
registry_path.write_text(json.dumps(registry, ensure_ascii=False, indent=2)+'\n')

title = 'Lean : équilibrages terminants et clones entiers — 12 octobre 2026'
report_rel = str(REPORT.relative_to(REPO))
brief = (
    'Le dual centré est relié au dual non restreint pour les charges centrées et '
    'marges normalisées. Les transferts entre modes terminent sans borne de recherche '
    'et conservent rationalité, non-négativité, effectifs et contraintes linéaires. '
    'Un facteur entier positif efface tous les dénominateurs ; des partitions finies '
    'réalisent les populations. Sur ces clones, les degrés de chaque bloc sont '
    'équilibrés par une chaîne terminante conservant bornes, sommes de degrés et '
    'certificat énergétique. La construction composée et les lemmes de comptes '
    'à deux niveaux sont compilés.\n\n'
    f'Le [rejeu intégral]({report_rel}) passe en {report["elapsed_seconds"]:.3f}s : '
    '49 modules et 348 déclarations auditées, dont 87 nouvelles '
    '(83 théorèmes et quatre constructeurs), sans avertissement, sorry ou nouvel axiome. '
    'Les sources des jalons précédents, le manuscrit et le PDF sont conservés. '
    '**PB global et la limite tensorielle restent ouverts dans Lean** : il faut '
    'spécialiser les comptes à D6, identifier le quotient canonique et raccorder '
    'tous les profils CP, puis prouver les estimations asymptotiques. '
    'Objectif intégral actif ; tout local, sans commit ni publication. '
    'Voir [le plan](formal/degree_six/FORMALIZATION_PLAN.md).\n')


def prepend(path, text):
    old = path.read_text()
    assert title not in old
    first, rest = old.split('\n', 1)
    path.write_text(first+'\n\n## '+title+'\n\n'+text+'\n'+rest.lstrip('\n'))


for name in ['README.md', 'STATE.md', 'RESEARCH_QUESTION.md']:
    prepend(REPO / name, brief)
prepend(REPO / 'formal/degree_six/README.md',
        brief.replace('(experiments/', '(../../experiments/').replace(
            '(formal/degree_six/FORMALIZATION_PLAN.md)', '(FORMALIZATION_PLAN.md)'))
prepend(REPO / 'manuscripts/degree_six/README.md',
        'Manuscrit et PDF inchangés. Le compagnon Lean vérifie désormais les '
        'deux phases terminantes de l’équilibrage, les clones entiers et leurs '
        'certificats énergétiques. Rejeu : 49 modules, 348 déclarations auditées. '
        'Le quotient canonique D6, PB global et la limite complète restent à '
        'formaliser. Voir [le plan](../../formal/degree_six/FORMALIZATION_PLAN.md) '
        f'et [la validation](../../{report_rel}). Tout reste local.\n')
session_path = SESSION / 'session.md'
session_path.write_text(session_path.read_text()+
    '\n## Jalon suivant : équilibrages terminants et clones\n\n'+brief+
    '\nLe registre reçoit une cinquième entrée formelle séparée, sans modifier '
    'les262affirmations ni les quatre entrées formelles antérieures. '
    'Les échecs de développement, dont la tentative030, restent archivés. '
    'Leur correction est vérifiée par le nouveau rejeu ; le checkpoint '
    'précédent conserve son statut historique.\n')
baseline = json.loads((SESSION / 'baseline_sha256.json').read_text())
allowed = {'AGENTS.md', 'README.md', 'STATE.md', 'RESEARCH_QUESTION.md',
           'formal/degree_six/README.md', 'manuscripts/degree_six/README.md', 'reports/claims.json'}
protected = {p: h for p, h in baseline['files'].items() if p not in allowed}
assert all(hashlib.sha256((REPO / p).read_bytes()).hexdigest() == h for p, h in protected.items())
integrity = {'status': report['status'], 'verification': report_rel,
             'historical_protected': len(protected), 'historical_sources_unchanged': True,
             'goal_complete': False, 'no_commit': True,
             'manuscript_sha256': hashlib.sha256((REPO / 'manuscripts/degree_six/main.tex').read_bytes()).hexdigest(),
             'pdf_sha256': hashlib.sha256((REPO / 'manuscripts/degree_six/main.pdf').read_bytes()).hexdigest()}
(SESSION / 'balancing_final_integrity.json').write_text(json.dumps(integrity, indent=2)+'\n')
print(json.dumps({'status': report['status'], 'formal_entry': entry_id,
                  'historical_protected': len(protected), 'goal_complete': False}))

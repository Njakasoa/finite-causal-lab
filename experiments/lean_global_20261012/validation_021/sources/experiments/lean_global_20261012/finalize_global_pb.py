#!/usr/bin/env python3
"""Record the audited D6 global PB milestone; retain all unfinished scope."""
from pathlib import Path
import hashlib
import json

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
sha = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
reports = []
for path in SESSION.glob('validation_*/verification.json'):
    data = json.loads(path.read_text())
    if data['status'] == 'PASS_LEAN_D6_GLOBAL_PB_ALL_REALIZED_PROFILES':
        reports.append((path, data))
assert reports, 'No completed global PB replay'
REPORT, report = sorted(reports)[-1]
assert len(report['builds']) == 61
assert report['audited_declarations'] == 416
assert report['new_audited_declarations'] == 68
assert report['global_pb_formalized']
assert report['canonical_global_minimum_attained_formalized']
assert report['realized_profile_conditions_derived_formalized']
assert not report['general_cp_iff_formalized']
assert not report['full_tensor_norm_asymptotic_formalized']
assert all(sha(REPO / path) == digest for path, digest in report['source_sha256'].items())
registry_path = REPO / 'reports/claims.json'
assert sha(registry_path) == report['registry_before_sha256']
registry = json.loads(registry_path.read_text())
original_registry = json.loads(registry_path.read_text())
assert len(registry['claims']) == 262 and len(registry['formal_verifications']) == 5
entry_id = 'LEAN-D6-GLOBAL-PB-ALL-REALIZED-PROFILES-20261012'
entry = {
    'id': entry_id, 'status': report['status'], 'date': '2026-10-12',
    'base_commit': report['base_commit'], 'language': 'Lean 4', 'lean': report['lean'],
    'mathlib_commit': report['dependencies']['mathlib'],
    'scope': 'D6 q%45=7: arithmetic specialization, exact marked counts and canonical '
             'quotient; global PB for every finite labeled integer-degree profile '
             'satisfying explicit CP degree conditions and every physical feasible '
             'coupling, including singular and infinite-energy competitors. '
             'The conditions are derived from actual RealizesProfile integer plans. '
             'Canonical global minimum attained over explicit profiles for every '
             'q=45k+7 and over genuinely realized profiles for every q>=97 in the class. '
             'Root existence and exact degree six of energy and scaled constant included. '
             'General CP sufficiency, the full tensor limit, causal bridge and historical '
             'formal catchup remain open.',
    'modules': list(report['builds']),
    'audited_declarations': report['audited_declarations'],
    'new_audited_declarations': report['new_audited_declarations'],
    'allowed_logical_axioms': report['allowed_logical_axioms'],
    'new_axioms': False, 'sorry': False, 'native_decide': False,
    'global_profile_balancing_formalized': True,
    'global_pb_scope': report['global_pb_scope'],
    'canonical_global_minimum_attained_formalized': True,
    'realized_profile_conditions_derived_formalized': True,
    'singular_and_infinite_energy_competitors_included': True,
    'general_cp_iff_formalized': False,
    'full_tensor_norm_asymptotic_formalized': False,
    'remaining_obligations': report['remaining_obligations'],
    'novelty_established': False, 'external_publication': False,
    'verification': str(REPORT.relative_to(REPO)),
    'verification_sha256': sha(REPORT), 'source_manifest': report['source_sha256'],
    'elapsed_seconds': report['elapsed_seconds']}
registry['formal_verifications'].append(entry)
title = 'Lean : PB D6 global et minimum atteint — 12 octobre 2026'
report_rel = str(REPORT.relative_to(REPO))
brief = (
    'PB D6 compare désormais tous les profils satisfaisant les conditions CP de degrés '
    'explicites, contre tous les couplages admissibles, y compris singuliers et '
    'd’énergie infinie. Les conditions sont aussi déduites des véritables plans '
    'entiers `RealizesProfile`, sans centrage ajouté comme hypothèse. Le profil '
    'canonique atteint le minimum global sur les profils réalisés pour tout '
    '**q≥97, q≡7 mod45**. Les transferts et clones sont construits ; aucune '
    'accessibilité `ProfileMoves` ni recherche bornée de profils n’est supposée.\n\n'
    f'Le [rejeu intégral]({report_rel}) passe en {report["elapsed_seconds"]:.3f} s : '
    '**61 modules, 416 déclarations auditées dont 68 nouveaux théorèmes**, sans '
    'avertissement, sorry ou nouvel axiome. Les 62 entrées du jalon précédent et '
    'les 4 976 fichiers historiques protégés sont conservés. Manuscrit et PDF '
    'restent inchangés ; priorité historique non établie.\n\n'
    '**CP général, la limite tensorielle complète et le rattrapage intégral '
    'restent ouverts.** Prochaine étape : définir les véritables domaines '
    'tensoriels, leurs maxima et minima, puis démontrer les estimations '
    'analytiques du raccord. La construction CP générale, la réduction causale '
    'et les conséquences restent dans le périmètre. Voir [le plan]'
    '(formal/degree_six/FORMALIZATION_PLAN.md). Objectif actif ; tout local, '
    'sans commit ni publication.\n')
updates = {}


def prepend(path, text):
    old = path.read_text()
    assert title not in old
    first, rest = old.split('\n', 1)
    updates[path] = first+'\n\n## '+title+'\n\n'+text+'\n'+rest.lstrip('\n')


for name in ['README.md', 'STATE.md', 'RESEARCH_QUESTION.md']:
    prepend(REPO / name, brief)
prepend(REPO / 'formal/degree_six/README.md',
        brief.replace('(experiments/', '(../../experiments/').replace(
            '(formal/degree_six/FORMALIZATION_PLAN.md)', '(FORMALIZATION_PLAN.md)'))
prepend(REPO / 'manuscripts/degree_six/README.md',
        'Manuscrit et PDF inchangés. Le compagnon Lean démontre maintenant PB global '
        'dans la classe D6, pour tous les profils réalisés et tous les couplages '
        'admissibles, avec minimum atteint au profil canonique pour q≥97. '
        'Rejeu :61modules et416déclarations auditées. CP général et la limite '
        'tensorielle complète restent ouverts. Voir [le plan]'
        '(../../formal/degree_six/FORMALIZATION_PLAN.md) '
        f'et [la validation](../../{report_rel}). Tout reste local.\n')
prepend(REPO / 'reports/lab_status_20261012.md',
        brief.replace('(experiments/', '(../experiments/').replace(
            '(formal/', '(../formal/')+
        '\nCe jalon remplace les frontières PB des checkpoints conservés ci-dessous. '
        'Le registre contient six jalons formels et toujours262affirmations '
        'scientifiques. Le compteur Lean ne mesure pas une proportion de ces '
        'affirmations entièrement formalisées.\n')
plan = REPO / 'formal/degree_six/FORMALIZATION_PLAN.md'
text = plan.read_text()
old = '| Justifier deux niveaux consécutifs et la divisibilité des comptes marqués | Compilé et audité : `BalancedBlockCounts` ; spécialisation D6 compilée individuellement dans `D6BlockArithmetic` et `D6PartitionCounts`, non encore auditée intégralement |'
assert old in text
text = text.replace(old, '| Justifier deux niveaux consécutifs et la divisibilité des comptes marqués | Compilé et audité : `BalancedBlockCounts`, `D6BlockArithmetic`, `D6PartitionCounts` |')
old = '| Identifier le quotient équilibré au profil canonique et conclure PB pour tous les profils CP | Quotient sous hypothèses de blocs équilibrés compilé individuellement : `D6Reencoding`, `D6CanonicalQuotient` ; PB global reste ouvert, raccord `BlockMoments` en échec065 et `PopulationGlobalPB` non compilé |'
assert old in text
text = text.replace(old, '| Identifier le quotient équilibré au profil canonique et conclure PB pour tous les profils CP | Compilé et audité : quotient, `PopulationGlobalPB`, `LabelGlobalPB`, `PhysicalGlobalPB`, `GlobalPBMain` ; tous profils sous conditions CP explicites, sans accessibilité supposée |\n| Déduire les conditions CP des vrais plans et atteindre le minimum global réalisé | Compilé et audité : `LayerMoments`, `PlanProfileConditions.realized_global_profile_minimum`, pour tout q≥97, q%45=7 |\n| Construire CP pour tout profil satisfaisant les conditions | Ouvert ; la nécessité est compilée, la réalisation canonique est compilée, la suffisance générale reste à formaliser |')
marker = 'Le rejeu intégral validation_002 passe :'
assert text.count(marker) == 1
text = text.split(marker)[0]+(
    f'Le rejeu intégral {REPORT.parent.name} passe :61modules,416déclarations auditées '
    'dont68nouveaux théorèmes, sans avertissement,sorry ni nouvel axiome. '
    'Les62entrées du jalon précédent restent inchangées. PB D6 est désormais '
    'compilé pour tous les profils sous conditions explicites et tous les profils '
    'réellement réalisés, y compris contre les couplages singuliers et infinis.\n\n'
    'Prochaine étape concrète : définir la norme multilinéaire ℓ3, le domaine entier '
    'et la relaxation conservant les marges entières ; démontrer leurs extrema. '
    'Puis stationnarité scalaire effective, courbure, stabilité, Taylor, compacité '
    'et récupération pour les suites tensorielles du manuscrit. La construction '
    'CP générale et le rattrapage historique restent dans le périmètre. Détails : '
    'experiments/lean_global_20261012/tensor_limit_obligations.md.\n')
updates[plan] = text
session_path = SESSION / 'session.md'
attempts = [json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')
            if int(p.name.split('_')[1]) >= 57]
stats = {'attempts': len(attempts), 'failed_attempts': sum(a['returncode'] != 0 for a in attempts),
         'maximum_seconds': max(a['elapsed_seconds'] for a in attempts)}
updates[session_path] = session_path.read_text()+(
    '\n## Jalon PB global D6 terminé et audité\n\n'+
    brief.replace('(experiments/', '(../../experiments/').replace('(formal/', '(../../formal/')+
    '\nLe registre reçoit une sixième entrée formelle distincte ; les262affirmations, '
    'huit audits historiques, deux versions manuscrites, sortie PDF et cinq entrées '
    'formelles précédentes sont conservés. Les erreurs de développement sont '
    'archivées avec sources, commandes, sorties et empreintes. Depuis l’essai057 : '
    f'{stats["attempts"]}tentatives, dont{stats["failed_attempts"]}échecs, maximum '
    f'{stats["maximum_seconds"]:.3f}s. Les essais échoués comportant des avertissements '
    'ou des placeholders du compilateur ne sont pas des preuves validées ; '
    'le rejeu final exige des sources sans trou et des journaux sans avertissement.\n\n'
    'Commande du rejeu : `timeout 590s python3 -B experiments/lean_global_20261012/'
    'verify_global_pb.py > experiments/lean_global_20261012/global_pb_replay.log 2>&1`. '
    'Un processus Lean au rejeu, deux threads ; chaque commande de compilation '
    'est bornée à540s. Aucun accès réseau, sous-agent, commit ou publication. '
    'Le but intégral reste actif : PB D6 est achevé, le point2 et le rattrapage '
    'historique ne le sont pas.\n')
baseline = json.loads((SESSION / 'baseline_sha256.json').read_text())
allowed = {'AGENTS.md', 'README.md', 'STATE.md', 'RESEARCH_QUESTION.md',
           'formal/degree_six/README.md', 'manuscripts/degree_six/README.md', 'reports/claims.json'}
protected = {p: h for p, h in baseline['files'].items() if p not in allowed}
assert all(sha(REPO / p) == h for p, h in protected.items())
registry_path.write_text(json.dumps(registry, ensure_ascii=False, indent=2)+'\n')
for path, text in updates.items():
    path.write_text(text)
actual = json.loads(registry_path.read_text())
for field in ['claims', 'external_source_audits', 'manuscript_drafts', 'manuscript_outputs']:
    assert actual[field] == original_registry[field]
assert actual['formal_verifications'][:-1] == original_registry['formal_verifications']
assert all(sha(REPO / p) == h for p, h in protected.items())
integrity = {'status': report['status'], 'verification': report_rel,
             'historical_protected': len(protected), 'historical_sources_unchanged': True,
             'previous_milestone_inputs_preserved': report['previous_milestone_inputs_preserved'],
             'registry_prior_entries_preserved': True, 'formal_entry': entry_id,
             'development_attempts': stats, 'global_pb_d6_formalized': True,
             'general_cp_iff_formalized': False, 'full_tensor_norm_asymptotic_formalized': False,
             'goal_complete': False, 'no_commit': True,
             'manuscript_sha256': sha(REPO / 'manuscripts/degree_six/main.tex'),
             'pdf_sha256': sha(REPO / 'manuscripts/degree_six/main.pdf')}
(SESSION / 'global_pb_final_integrity.json').write_text(json.dumps(integrity, indent=2)+'\n')
print(json.dumps({'status': report['status'], 'formal_entry': entry_id,
                  'historical_protected': len(protected), 'goal_complete': False}))

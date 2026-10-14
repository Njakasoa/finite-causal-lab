#!/usr/bin/env python3
"""Record the fully replayed actual tensor margin balancing milestone without closing the goal."""
from pathlib import Path
import hashlib
import json
SESSION = Path('/home/njakasoa/.openclaw/workspace/projects/github/finite-causal-lab/experiments/lean_global_20261012')
REPO = SESSION.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
status = 'PASS_LEAN_ACTUAL_TENSOR_MARGIN_BALANCING'
reports = []
for p in SESSION.glob('validation_*/verification.json'):
    d = json.loads(p.read_text())
    if d['status'] == status:
        reports.append((p, d))
assert reports, 'No completed tensor margin balancing replay'
REPORT, report = sorted(reports)[-1]
assert len(report['builds']) == 75
assert report['audited_declarations'] == 524
assert report['new_audited_declarations'] == 24
assert report['actual_integer_and_relaxed_minima_attained_formalized']
assert report['constructed_scalar_parameter_slope_limit_formalized']
assert not report['actual_relaxation_scalar_formula_formalized']
assert not report['general_cp_iff_formalized']
assert not report['full_tensor_norm_asymptotic_formalized']
assert all(sha(REPO / p) == h for p, h in report['source_sha256'].items())
registry_path = REPO / 'reports/claims.json'
assert sha(registry_path) == report['registry_before_sha256']
original = json.loads(registry_path.read_text())
registry = json.loads(registry_path.read_text())
assert len(registry['claims']) == 262 and len(registry['formal_verifications']) == 7
entry_id = 'LEAN-ACTUAL-TENSOR-MARGIN-BALANCING-20261012'
entry = {
    'id': entry_id, 'status': status, 'date': '2026-10-12',
    'base_commit': report['base_commit'], 'language': 'Lean 4', 'lean': report['lean'],
    'mathlib_commit': report['dependencies']['mathlib'],
    'scope': 'Actual tensor multilinear norm invariant under independent label permutations; '
             'convex mixture contraction; every natural unit margin transfer realized '
             'by a nonnegative real tensor preserving total mass and integral margins; '
             'termination by natural square-sum descent without a search bound; '
             'exact levels q/q+1 with six low and ten high margins in every mode, '
             'derived from the tensor degrees without prescribed category alignment. '
             'The actual relaxed minimum is attained by such a balanced tensor. '
             'No scalar formula equality assumed or proved; CP general, full tensor '
             'limit, causal bridge and historical catchup remain open.',
    'modules': list(report['builds']),
    'audited_declarations': report['audited_declarations'],
    'new_audited_declarations': report['new_audited_declarations'],
    'allowed_logical_axioms': report['allowed_logical_axioms'],
    'new_axioms': False, 'sorry': False, 'native_decide': False,
    'global_pb_formalized': True,
    'actual_tensor_domains_and_extrema_formalized': True,
    'actual_relaxed_minimum_attained_at_balanced_tensor_formalized': True,
    'constructed_scalar_parameter_slope_limit_formalized': True,
    'actual_relaxation_scalar_formula_formalized': False,
    'general_cp_iff_formalized': False,
    'full_tensor_norm_asymptotic_formalized': False,
    'remaining_obligations': report['remaining_obligations'],
    'novelty_established': False, 'external_publication': False,
    'verification': str(REPORT.relative_to(REPO)), 'verification_sha256': sha(REPORT),
    'source_manifest': report['source_sha256'], 'elapsed_seconds': report['elapsed_seconds']}
registry['formal_verifications'].append(entry)
report_rel = str(REPORT.relative_to(REPO))
title = 'Lean : relaxation tensorielle à marges équilibrées — 12 octobre 2026'
brief = (
    'Les permutations indépendantes des étiquettes préservent la véritable norme '
    'multilinéaire ; leurs mélanges convexes la contractent. Chaque transfert '
    'entier d’une unité de marge est réalisé par un tenseur réel non négatif '
    'conservant la masse et les marges entières. La décroissance stricte des '
    'carrés naturels donne une chaîne terminante sans borne de recherche. '
    'Les niveaux q/q+1 et les comptes six bas/dix hauts sont déduits des degrés, '
    'sans alignement de catégories supposé. **Le vrai minimum relaxé λ_q est '
    'atteint par un tel tenseur équilibré pour tout q naturel.**\n\n'
    f'Le [rejeu intégral]({report_rel}) passe en {report["elapsed_seconds"]:.3f}s : '
    '**75modules,524déclarations auditées dont24nouveaux théorèmes**, sans '
    'avertissement,sorry ni nouvel axiome. Les93entrées du jalon précédent '
    'et les4976fichiers historiques protégés restent inchangés. Le registre '
    'contient huit jalons formels et toujours262affirmations scientifiques.\n\n'
    '**L’identification de λ_q au maximum scalaire reste ouverte** : il faut '
    'encore prouver la minoration par les couches et la norme exacte du tenseur '
    'de référence. CP général, majorant entier en q⁻³, courbure, stabilité, '
    'Taylor, récupération, limite complète, raccord causal et rattrapage '
    'historique restent ouverts. Manuscrit/PDF inchangés, priorité historique '
    'non établie ; objectif actif, tout local, sans commit ni publication.\n')
updates = {}
def prepend(path, text):
    old = path.read_text()
    assert title not in old
    first, rest = old.split('\n', 1)
    updates[path] = first+'\n\n## '+title+'\n\n'+text+'\n'+rest.lstrip('\n')
for name in ['README.md', 'STATE.md', 'RESEARCH_QUESTION.md']:
    prepend(REPO / name, brief)
prepend(REPO / 'formal/degree_six/README.md', brief.replace('(experiments/', '(../../experiments/'))
prepend(REPO / 'manuscripts/degree_six/README.md',
    'Manuscrit et PDF inchangés. Le compagnon Lean réalise les transferts de '
    'marges par de vrais tenseurs et démontre que le minimum relaxé est atteint '
    'avec six marges q et dix marges q+1 dans chaque mode. '
    'Rejeu :75modules,524déclarations auditées. La formule scalaire de la '
    f'relaxation et la limite complète restent ouvertes. Voir [validation](../../{report_rel}) '
    'et [plan](../../formal/degree_six/FORMALIZATION_PLAN.md). Tout reste local.\n')
prepend(REPO / 'reports/lab_status_20261012.md', brief.replace('(experiments/', '(../experiments/')+
    '\nCe jalon étend le précédent rejeu des71modules ; les sources de celui-ci '
    'sont conservées. La réduction à marges équilibrées porte sur la véritable '
    'relaxation, pas sur un substitut aux minima du manuscrit.\n')
plan = REPO / 'formal/degree_six/FORMALIZATION_PLAN.md'
t = plan.read_text()
old = '| Identifier le vrai minimum relaxé au quotient scalaire | Ouvert ; borne λ_q≤q+1 compilée dans TensorReference, aucune égalité supposée |'
assert old in t
t = t.replace(old, '| Équilibrer les véritables marges sans augmenter la norme | Compilé et audité : TensorPermutation, TensorMarginBalancing, TensorBalancedDegrees ; terminaison, six marges q et dix q+1 par mode, minimum relaxé atteint dans ce sous-domaine |\n| Identifier le vrai minimum relaxé au quotient scalaire | Ouvert ; équilibrage compilé, minoration par les couches et norme exacte de référence restent à démontrer |')
t += ('\nDernier jalon :'+REPORT.parent.name+' PASS,75modules,524déclarations auditées '
      'dont24nouveaux théorèmes. L’équilibrage des marges est réalisé par de '
      'véritables tenseurs avec contraction de norme et termine sans borne '
      'de recherche. Le minimum relaxé est atteint à marges q/q+1, avec six '
      'bas/dix hauts dans chaque mode. L’égalité avec le quotient scalaire '
      'reste ouverte : prochaine étape, test à deux niveaux et norme exacte '
      'du tenseur central. Le point2 complet et le rattrapage historique '
      'restent ouverts.\n')
updates[plan] = t
obligations = SESSION / 'tensor_limit_obligations.md'
t = obligations.read_text()
t += ('\n## Équilibrage de la véritable relaxation compilé\n\n'
      'Validation'+REPORT.parent.name.split('_')[1]+' passe :75modules,524déclarations '
      'dont24nouveaux théorèmes. La première partie de l’étape3 est close : '
      'permutations indépendantes, mélanges convexes, transferts de marges '
      'naturelles, terminaison et comptes exacts q/q+1. Le minimum relaxé '
      'est atteint dans ce sous-domaine équilibré. Restent la minoration '
      'scalaire via les masses de couches et la norme exacte du tenseur '
      'central de référence ; aucune égalité λ_q=scalarReference n’est '
      'importée. Étapes4à9 et rattrapage au-delà de D6 restent ouverts.\n')
updates[obligations] = t
attempts = [json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')
            if int(p.name.split('_')[1]) >= 97]
stats = {'attempts': len(attempts), 'failed_attempts': sum(a['returncode'] != 0 for a in attempts),
         'maximum_seconds': max(a['elapsed_seconds'] for a in attempts)}
p = SESSION / 'session.md'
updates[p] = p.read_text()+('\n## Jalon tensoriel : équilibrage effectif de la relaxation\n\n'+
    brief.replace('(experiments/', '(../../experiments/')+
    '\nLes erreurs de développement sont archivées. La preuve des marges '
    'permutées reconstruit explicitement les indices et leurs décisions '
    'dans les sommes ; aucun linter n’est désactivé. Depuis097 : '
    f'{stats["attempts"]}tentatives, dont{stats["failed_attempts"]}échecs ; '
    f'maximum{stats["maximum_seconds"]:.3f}s. Treize générateurs, neuf '
    'dépendances figées et les4976fichiers protégés sont vérifiés.\n\n'
    'Commande : `timeout 590s python3 -B experiments/lean_global_20261012/'
    'verify_tensor_balancing.py > experiments/lean_global_20261012/'
    'tensor_balancing_replay.log 2>&1`. Un processus Lean au rejeu, deux '
    'threads, plafond540s par commande. Les262affirmations et toutes les '
    'entrées préexistantes du registre sont conservées ; huitième jalon '
    'formel distinct. Objectif intégral actif, aucun accès réseau, sous-agent, '
    'commit ou publication.\n')
next_steps = SESSION / 'scalar_relaxation_next_steps.md'
next_text = next_steps.read_text()
next_text = next_text.replace(
    'La réduction par équilibrage est compilée en développement dans\nTensorPermutation, TensorMarginBalancing et TensorBalancedDegrees ; son\nrejeu intégral est en cours lors de la rédaction de cette note.',
    'La réduction par équilibrage dans TensorPermutation, TensorMarginBalancing\net TensorBalancedDegrees est compilée et auditée intégralement par '+REPORT.parent.name+'.\nLes deux preuves de valeur décrites ci-dessous restent à formaliser.')
updates[next_steps] = next_text
baseline = json.loads((SESSION / 'baseline_sha256.json').read_text())
allowed = {'AGENTS.md', 'README.md', 'STATE.md', 'RESEARCH_QUESTION.md',
           'formal/degree_six/README.md', 'manuscripts/degree_six/README.md', 'reports/claims.json'}
protected = {p:h for p,h in baseline['files'].items() if p not in allowed}
assert all(sha(REPO / p) == h for p,h in protected.items())
registry_path.write_text(json.dumps(registry, ensure_ascii=False, indent=2)+'\n')
for p, text in updates.items():
    p.write_text(text)
actual = json.loads(registry_path.read_text())
for field in ['claims','external_source_audits','manuscript_drafts','manuscript_outputs']:
    assert actual[field] == original[field]
assert actual['formal_verifications'][:-1] == original['formal_verifications']
assert all(sha(REPO / p) == h for p,h in protected.items())
assert all(sha(REPO / p) == h for p,h in report['source_sha256'].items())
integrity = {'status':status,'verification':report_rel,'historical_protected':len(protected),
    'previous_milestone_inputs_preserved':report['previous_milestone_inputs_preserved'],
    'registry_prior_entries_preserved':True,'formal_entry':entry_id,'development_attempts':stats,
    'actual_tensor_domains_and_extrema_formalized':True,
    'actual_relaxation_scalar_formula_formalized':False,'general_cp_iff_formalized':False,
    'full_tensor_norm_asymptotic_formalized':False,'goal_complete':False,'no_commit':True,
    'source_sha256':{str(p.relative_to(REPO)):sha(p) for p in updates},
    'registry_sha256':sha(registry_path)}
(SESSION / 'tensor_balancing_final_integrity.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':status,'modules':len(report['builds']),
    'audited_declarations':report['audited_declarations'],'new_theorems':report['new_audited_declarations'],
    'formal_entries':len(actual['formal_verifications']),'elapsed_seconds':report['elapsed_seconds']},ensure_ascii=False))

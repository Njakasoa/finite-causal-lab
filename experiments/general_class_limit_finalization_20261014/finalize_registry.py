#!/usr/bin/env python3
"""Register the checked G039 class limit, keeping the full research claims open."""
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
LOT = REPO / 'experiments/lean_general_rational_density_20261014'
CERT = REPO / 'experiments/lean_global_20261012/validation_039/verification.json'
REGISTRY = REPO / 'reports/claims.json'
read = lambda p: json.loads(p.read_text())
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')

before = read(LOT / 'registry_before.json')
assert REGISTRY.read_bytes() == (LOT / 'registry_before.json').read_bytes()
data = read(REGISTRY)
r = read(CERT)
review = read(HERE / 'independent_global_review.json')
assert review['verification_sha256'] == sha(CERT) and review['returncode'] == 0
assert r['status'] == 'PASS_LEAN_GENERAL_RATIONAL_DENSITY_AND_CLASS_LIMIT'
assert len(r['builds']) == 434 and r['audited_declarations'] == 2761
assert r['new_audited_declarations'] == 80 and r['freshly_recompiled_modules'] == 13
assert r['preserved_compiled_modules'] == 421 and r['previous_milestone_inputs_preserved'] == 1117
scope = r['general_rational_density_class_limit_scope']
assert scope['claims']['general_true_integer_minimum_limit_proved'] is True
for key in ('goal_complete', 'fcl073_full_claim_closed', 'fcl075_full_claim_closed', 'novelty_established'):
    assert scope['claims'][key] is False, key
assert len(before['claims']) == 262 and len(before['formal_verifications']) == 40
for rel, digest in r['source_sha256'].items():
    assert sha(REPO / rel) == digest, rel
claim = next(c for c in data['claims'] if c['id'] == 'FCL-075')
old = ('restent ouverts : densité affine rationnelle exacte et récupération des cibles irrationnelles, '
       'majoration de la vraie norme pour récupérer le minimum variationnel fini de classe, limsup et égalité de limite, '
       'critère complet du noyau et formule pseudo-inverse, positivité dans les classes obstructives '
       'et correspondances D6/générales/opérationnelles ; FCL-075 intégral non clos')
assert old in claim['status']
claim['status'].remove(old)
claim['status'] += [
    'G039 : densité rationnelle dans toute fibre IG exacte, avec conservation des équations, des zéros et de la positivité sur le support effectif ; suite rationnelle dont les cellules et l’énergie EReal convergent vers la cible, y compris énergie +∞',
    'G039 : référence canonique positive sur le support dominant construite et transportée ; toute cible d’énergie majorée par L admet une cible rationnelle positive-dominante d’énergie ≤L+τ pour chaque τ>0, sans finitude de l’énergie de la référence supposée',
    'G039 : défaut AM–GM, localisation q⁻² de tous vrais maximiseurs bords inclus, représentation inverse exactement normalisée et majoration du vrai gap de norme GH dérivés depuis le profil constant et l’offset borné ; aucune convergence de maximiseur ni de gap postulée',
    'G039 : limite normique entière générale par classe compilée. D≥0 et une famille finie uniforme, puis P>0, sont choisis avant toutes classes s<P ; leur minimum variationnel effectivement ensemencé est fini et atteint, et q_n³(M_qn−λ_qn) converge vers lui pour toute suite q_n→∞ finalement dans la classe. L’exception T=2 à reste nul utilise l’égalité exacte M=λ et une constante de classe nulle',
    'restent ouverts : classification et positivité des classes obstructives, critère complet du noyau et formule pseudo-inverse, constantes des déficits inverse-puissance et correspondances complètes D6/générales/opérationnelles, récupération directe des cibles irrationnelles si requise séparément ; FCL-075 intégral non clos. La limite normique par classe est désormais compilée, sans égalité entre constantes de classes distinctes ni minimalité de période affirmée',
]
evidence = [f'formal/degree_six/DegreeSix/{module}.lean' for module in scope['proof_modules']]
evidence += [str(CERT.relative_to(REPO)), str((LOT / 'scope.json').relative_to(REPO)),
             str((LOT / 'class_limit_independent_review.md').relative_to(REPO)),
             str((LOT / 'final_research_review.md').relative_to(REPO))]
assert not set(evidence) & set(claim['evidence'])
claim['evidence'] += evidence
entry_id = 'LEAN-GENERAL-RATIONAL-DENSITY-AND-CLASS-LIMIT-20261014'
assert not any(v['id'] == entry_id for v in data['formal_verifications'])
data['formal_verifications'].append({
    'id': entry_id, 'date': '2026-10-14', 'status': r['status'], 'language': 'Lean 4',
    'lean': r['lean'], 'mathlib_commit': r['dependencies']['mathlib'], 'base_commit': r['base_commit'],
    'verification': str(CERT.relative_to(REPO)), 'verification_sha256': sha(CERT),
    'compiled_modules': 434, 'audited_declarations': 2761, 'new_audited_declarations': 80,
    'freshly_recompiled_modules': 13, 'preserved_compiled_modules': 421,
    'previous_milestone_inputs_preserved': 1117, 'frozen_inputs': len(r['source_sha256']),
    'generation_checks': len(r['generation']), 'elapsed_seconds': r['elapsed_seconds'],
    'scope': scope, 'development_attempts': r['development_attempts'],
    'rational_density_closed': True, 'rational_ereal_energy_density_closed': True,
    'actual_norm_upper_limit_closed': True, 'class_integer_minimum_limit_closed': True,
    'class_minimum_finite_attained': True, 'all_divergent_sequences_eventually_in_class': True,
    'period_minimality_claimed': False, 'universal_energy_finiteness_claimed': False,
    'direct_irrational_target_recovery_closed': False, 'obstructive_class_positivity_closed': False,
    'full_kernel_pseudoinverse_closed': False,
    'fcl073_full_claim_closed': False, 'fcl075_full_claim_closed': False,
    'goal_complete': False, 'novelty_established': False, 'external_publication': False,
})
assert '40 jalons formels (dernier G038)' in data['note']
data['note'] = data['note'].replace('40 jalons formels (dernier G038)', '41 jalons formels (dernier G039)')
data['audit_date'] = '2026-10-14'
changed = [a['id'] for a, b in zip(before['claims'], data['claims']) if a != b]
assert changed == ['FCL-075']
assert data['formal_verifications'][:-1] == before['formal_verifications']
for key in before:
    if key not in {'claims', 'formal_verifications', 'audit_date', 'note'}:
        assert data[key] == before[key], key
assert len(data['claims']) == 262 and len(data['formal_verifications']) == 41
write(REGISTRY, data)
write(HERE / 'registry_integration.json', {
    'status': 'PASS_G039_CLASS_LIMIT_SCOPE_INTEGRATION', 'changed_claims': changed,
    'registry_before_sha256': sha(LOT / 'registry_before.json'),
    'registry_after_sha256': sha(REGISTRY), 'verification_sha256': sha(CERT),
    'claims': 262, 'formal_verifications': 41, 'goal_complete': False,
})
print(json.dumps({'status': 'PASS_G039_CLASS_LIMIT_SCOPE_INTEGRATION', 'changed_claims': changed}))

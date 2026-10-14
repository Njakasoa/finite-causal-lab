#!/usr/bin/env python3
"""Register only the independently checked G038 partial research scope."""
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
LOT = REPO / 'experiments/lean_general_singular_regularization_20261013'
CERT = REPO / 'experiments/lean_global_20261012/validation_038/verification.json'
REGISTRY = REPO / 'reports/claims.json'
read = lambda p: json.loads(p.read_text())
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')

before = read(LOT / 'registry_before.json')
assert REGISTRY.read_bytes() == (LOT / 'registry_before.json').read_bytes()
data = read(REGISTRY)
r = read(CERT)
review = read(HERE / 'independent_global_review.json')
assert review['verification_sha256'] == sha(CERT)
assert review['returncode'] == 0
assert r['status'] == 'PASS_LEAN_GENERAL_SINGULAR_REGULARIZATION_AND_ORIENTED_RECOVERY'
assert len(r['builds']) == 421 and r['audited_declarations'] == 2681
assert r['new_audited_declarations'] == 105 and r['freshly_recompiled_modules'] == 11
assert r['preserved_compiled_modules'] == 410
assert r['previous_milestone_inputs_preserved'] == 905
scope = r['general_singular_regularization_scope']
for key in ('goal_complete', 'fcl073_full_claim_closed', 'fcl075_full_claim_closed',
            'full_ig_limsup_or_limit', 'rational_density_proved',
            'irrational_target_recovery_proved', 'structural_seed_is_actual_energy_minimizer_proved'):
    assert scope[key] is False, key
assert len(before['claims']) == 262 and len(before['formal_verifications']) == 39
for rel, digest in r['source_sha256'].items():
    assert sha(REPO / rel) == digest, rel

claim = next(c for c in data['claims'] if c['id'] == 'FCL-075')
old = ('restent ouverts : transport des incréments et récupération sur toute classe pour chaque profil ensemencé, '
       'densité/régularisation rationnelles, limsup et égalité de limite, période explicite suffisante pour cette égalité, '
       'positivité dans les classes obstructives, formule pseudo-inverse complète et correspondances '
       'D6/générales/opérationnelles ; FCL-075 intégral non clos')
assert old in claim['status']
claim['status'].remove(old)
claim['status'] += [
    'G038 : domination quadratique de l’énergie avec majorant réel explicite ; le mélange dans une même fibre IG reste faisable et son énergie EReal converge vers celle de la cible, valeur finie ou +∞, sans hypothèse de connexité',
    'G038 : permutations indépendantes par mode et retour à une orientation canonique construits ; domaines, marges, degrés, profils, objectifs, énergies étendues et graines structurées de classe transportés exactement',
    'G038 : une période positive est construite avant toute orientation, taille initiale, graine et cible ; depuis une vraie graine naturelle GH à q0≥2mT, tout couplage IG rationnel de la même orientation est récupéré sur toute la classe q≥q0 modulo P, avec profil exact, convergence cellulaire et offset uniforme sur toutes les cellules et tailles',
    'G038 : le contre-exemple q=16 est intégré et relié à la vraie référence canonique B0 ; δ est orthogonal à sa direction grossière xK mais un couplage faisable plus déconnecté a une énergie +∞. Le contraste uniforme haut-bas a Q_B0=4 et ne doit pas être confondu avec xK, qui a Q_B0=0. La graine n’est pas affirmée minimisante',
    'restent ouverts : densité affine rationnelle exacte et récupération des cibles irrationnelles, majoration de la vraie norme pour récupérer le minimum variationnel fini de classe, limsup et égalité de limite, critère complet du noyau et formule pseudo-inverse, positivité dans les classes obstructives et correspondances D6/générales/opérationnelles ; FCL-075 intégral non clos',
]
evidence = [f'formal/degree_six/DegreeSix/{m}.lean' for m in scope['proof_modules']]
evidence += [str(CERT.relative_to(REPO)), str((LOT / 'scope.json').relative_to(REPO)),
             str((LOT / 'orientation_recovery_independent_review.md').relative_to(REPO))]
assert not set(evidence) & set(claim['evidence'])
claim['evidence'] += evidence
entry_id = 'LEAN-GENERAL-SINGULAR-REGULARIZATION-AND-ORIENTED-RECOVERY-20261013'
assert not any(v['id'] == entry_id for v in data['formal_verifications'])
data['formal_verifications'].append({
    'id': entry_id, 'date': '2026-10-13', 'status': r['status'], 'language': 'Lean 4',
    'lean': r['lean'], 'mathlib_commit': r['dependencies']['mathlib'], 'base_commit': r['base_commit'],
    'verification': str(CERT.relative_to(REPO)), 'verification_sha256': sha(CERT),
    'compiled_modules': len(r['builds']), 'audited_declarations': r['audited_declarations'],
    'new_audited_declarations': 105, 'freshly_recompiled_modules': 11,
    'preserved_compiled_modules': 410, 'previous_milestone_inputs_preserved': 905,
    'frozen_inputs': len(r['source_sha256']), 'generation_checks': len(r['generation']),
    'elapsed_seconds': r['elapsed_seconds'], 'scope': scope,
    'development_attempts': r['development_attempts'],
    'extended_energy_regularization_closed': True, 'orientation_transport_closed': True,
    'uniform_period_rational_seeded_recovery_closed': True,
    'rational_density_closed': False, 'class_upper_limit_closed': False,
    'fcl073_full_claim_closed': False, 'fcl075_full_claim_closed': False,
    'goal_complete': False, 'novelty_established': False, 'external_publication': False,
})
assert '39 jalons formels (dernier G037)' in data['note']
data['note'] = data['note'].replace('39 jalons formels (dernier G037)', '40 jalons formels (dernier G038)')
data['audit_date'] = '2026-10-13'
changed = [a['id'] for a, b in zip(before['claims'], data['claims']) if a != b]
assert changed == ['FCL-075']
assert data['formal_verifications'][:-1] == before['formal_verifications']
for key in before:
    if key not in {'claims', 'formal_verifications', 'audit_date', 'note'}:
        assert data[key] == before[key], key
assert len(data['claims']) == 262 and len(data['formal_verifications']) == 40
write(REGISTRY, data)
write(HERE / 'registry_integration.json', {
    'status': 'PASS_G038_PARTIAL_SCOPE_INTEGRATION', 'changed_claims': changed,
    'registry_before_sha256': sha(LOT / 'registry_before.json'),
    'registry_after_sha256': sha(REGISTRY), 'verification_sha256': sha(CERT),
    'claims': 262, 'formal_verifications': 40, 'goal_complete': False,
})
print(json.dumps({'status': 'PASS_G038_PARTIAL_SCOPE_INTEGRATION', 'changed_claims': changed}))

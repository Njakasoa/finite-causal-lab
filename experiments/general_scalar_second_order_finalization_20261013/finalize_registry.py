#!/usr/bin/env python3
"""Integrate only the exact compiled G035 coverage; keep the full goal open."""
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
read = lambda p: json.loads(p.read_text())
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
lot = REPO / 'experiments/lean_general_scalar_second_order_20261013'
prior = lot / 'registry_before.json'
path = REPO / 'reports/claims.json'
assert path.read_bytes() == prior.read_bytes()
before = read(prior)
data = read(path)
certificate = REPO / 'experiments/lean_global_20261012/validation_035/verification.json'
report = read(certificate)
assert report['status'] == 'PASS_LEAN_GENERAL_SECOND_ORDER_AND_IG_RECOVERY'
assert report['preserved_compiled_modules'] == 373
assert report['previous_milestone_inputs_preserved'] == 666
assert report['goal_complete'] is False
scope = report['general_scalar_second_order_scope']
assert scope['fcl073_full_claim_closed'] is False and scope['fcl075_full_claim_closed'] is False
assert len(before['claims']) == 262 and len(before['formal_verifications']) == 36
assert not any(d['id'] == 'LEAN-GENERAL-SECOND-ORDER-AND-IG-RECOVERY-20261013' for d in data['formal_verifications'])
evidence = str(certificate.relative_to(REPO))
for c in data['claims']:
    if c['id'] == 'FCL-073':
        c['status'] = [s for s in c['status'] if s != 'restent ouverts : expansion au second ordre des vrais minima λ/M et identification au succès causal général ; FCL-073 intégral non clos'] + [
            'G035 : taux contrôlé de la vraie racine GH et expansion de λ=q+r/m+g²/(2Vq)+O(q⁻²) pour q≥2mT, puis du vrai minimum entier M au-delà d’un seuil construit, compilés avec constantes explicites à format fixé',
            'le pont causal général identifiant M^(−T) au succès robuste et donc FCL-073 intégral restent ouverts']
        c['evidence'] += ['formal/degree_six/DegreeSix/GeneralTensorGHRootSecondOrderBound.lean',
            'formal/degree_six/DegreeSix/GeneralTensorGHScalarSecondOrderBound.lean',
            'formal/degree_six/DegreeSix/GeneralTensorGHScalarCompletion.lean',
            'formal/degree_six/DegreeSix/GeneralTensorGHIntegerSecondOrderBound.lean', evidence]
    if c['id'] == 'FCL-075':
        c['status'] = [s for s in c['status'] if s != 'période/incréments canoniques, graines par classe, énergie singulière, deux bornes du vrai minimum, limite IG générale et conséquences opérationnelles restent ouverts ; FCL-075 intégral non clos'] + [
            'G035 : période suffisante positive et incrément canonique naturels construits pour un même groupe haut dans chaque mode ; produit des dénominateurs construit le second incrément de tout couplage rationnel faisable, supports singuliers admis',
            'G035 : depuis une vraie graine explicite, récupération entière exacte et convergence cellulaire sur toute classe énumérée q0+P*n ; la référence canonique rationnelle donne aussi A0+nH sans prémisse supplémentaire de couplage',
            'transport des groupes hauts indépendants, caractérisation des graines par profil/classe, énergie singulière, régularisation, deux bornes et vraie limite complète du minimum et conséquences opérationnelles restent ouverts ; FCL-075 intégral non clos']
        c['evidence'] += ['formal/degree_six/DegreeSix/GeneralTensorIGCanonicalIncrement.lean',
            'formal/degree_six/DegreeSix/GeneralTensorIGRationalRecovery.lean',
            'experiments/lean_general_scalar_second_order_20261013/ig_rational_recovery_scope.md', evidence]
data['audit_date'] = '2026-10-13'
data['note'] = data['note'].replace('36 jalons formels (dernier G034)', '37 jalons formels (dernier G035)')
data['formal_verifications'].append({
    'id': 'LEAN-GENERAL-SECOND-ORDER-AND-IG-RECOVERY-20261013', 'date': '2026-10-13',
    'status': report['status'], 'language': 'Lean 4', 'lean': report['lean'],
    'mathlib_commit': report['dependencies']['mathlib'], 'base_commit': report['base_commit'],
    'verification': evidence, 'verification_sha256': sha(certificate),
    'compiled_modules': len(report['builds']), 'audited_declarations': report['audited_declarations'],
    'new_audited_declarations': report['new_audited_declarations'],
    'freshly_recompiled_modules': report['freshly_recompiled_modules'],
    'preserved_compiled_modules': 373, 'previous_milestone_inputs_preserved': 666,
    'frozen_inputs': len(report['source_sha256']), 'generation_checks': len(report['generation']),
    'elapsed_seconds': report['elapsed_seconds'],
    'fcl073_controlled_second_order_scalar_closed': True,
    'fcl073_full_claim_closed': False, 'fcl075_full_claim_closed': False,
    'scope': scope, 'development_attempts': report['development_attempts'],
    'goal_complete': False, 'novelty_established': False, 'external_publication': False})
changed = [a['id'] for a, b in zip(before['claims'], data['claims']) if a != b]
assert changed == ['FCL-073', 'FCL-075']
assert len(data['claims']) == 262 and len(data['formal_verifications']) == 37
assert data['formal_verifications'][:-1] == before['formal_verifications']
for k in before:
    if k not in {'audit_date', 'note', 'claims', 'formal_verifications'}:
        assert before[k] == data[k], k
write(path, data)
write(HERE / 'registry_integration.json', {
    'status': 'PASS_G035_PARTIAL_SCOPE_INTEGRATION', 'changed_claims': changed,
    'claims': 262, 'formal_verifications': 37,
    'registry_before_sha256': sha(prior), 'registry_after_sha256': sha(path),
    'verification_sha256': sha(certificate), 'goal_complete': False})
print(json.dumps({'status': 'PASS_G035_PARTIAL_SCOPE_INTEGRATION',
    'changed_claims': changed, 'claims': 262, 'formal_verifications': 37}))

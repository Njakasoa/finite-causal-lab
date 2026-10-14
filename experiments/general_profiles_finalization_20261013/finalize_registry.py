#!/usr/bin/env python3
"""Integrate exactly G034's partial FCL-073/075 coverage into the registry."""
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
prior = REPO / 'experiments/lean_general_profiles_20261013/registry_before.json'
path = REPO / 'reports/claims.json'
assert path.read_bytes() == prior.read_bytes()
before = json.loads(prior.read_text())
data = json.loads(path.read_text())
certificate = REPO / 'experiments/lean_global_20261012/validation_034/verification.json'
report = json.loads(certificate.read_text())
assert report['status'] == 'PASS_LEAN_GENERAL_CENTERED_LAYER_PROFILES'
assert sha(certificate) == '729081af844c3f8e7b5862b1a5f56a2db8afb810573244e08e0bbc5b43d47e8d'
assert report['audited_declarations'] == 2414 and len(report['builds']) == 373
evidence = str(certificate.relative_to(REPO))
for c in data['claims']:
    if c['id'] == 'FCL-073':
        c['status'] = [s for s in c['status'] if s != 'aucune formalisation compilée'] + [
            'formalisation Lean partielle G034 : borne uniforme des deux degrés de couche de tous les vrais minimiseurs et famille finie de profils centrés, sans hypothèses initiales de balance/support/profil',
            'G034 : V>0, paramètres D6, racine GH construite avec q(z-1)→g/V et majorants des deux déficits tensoriels inverse-puissance compilés',
            'restent ouverts : expansion au second ordre des vrais minima λ/M et identification au succès causal général ; FCL-073 intégral non clos']
        c['evidence'] += [
            'formal/degree_six/DegreeSix/GeneralTensorLayerDegreeBound.lean',
            'formal/degree_six/DegreeSix/GeneralTensorFiniteLayerProfiles.lean',
            'formal/degree_six/DegreeSix/GeneralTensorScalarRootLimit.lean',
            'formal/degree_six/DegreeSix/GeneralTensorInversePowerBounds.lean', evidence]
    if c['id'] == 'FCL-075':
        c['status'] = [s for s in c['status'] if s != 'aucune formalisation compilée'] + [
            'formalisation Lean partielle G034 : récupération entière exacte sur toute classe énumérée q0+P0*n, conditionnelle à une vraie graine et deux incréments naturels explicites ; domaine, marges, support, profil et convergence cellulaire compilés',
            'période/incréments canoniques, graines par classe, énergie singulière, deux bornes du vrai minimum, limite IG générale et conséquences opérationnelles restent ouverts ; FCL-075 intégral non clos']
        c['evidence'] += ['formal/degree_six/DegreeSix/GeneralTensorIGRecovery.lean',
            'experiments/lean_general_profiles_20261013/ig_recovery_scope.md', evidence]
data['audit_date'] = '2026-10-13'
data['note'] = data['note'].replace('35 jalons formels (dernier G033)',
    '36 jalons formels (dernier G034)')
data['formal_verifications'].append({
    'id': 'LEAN-GENERAL-CENTERED-LAYER-PROFILES-20261013', 'date': '2026-10-13',
    'status': report['status'], 'language': 'Lean 4', 'lean': report['lean'],
    'mathlib_commit': report['dependencies']['mathlib'], 'base_commit': report['base_commit'],
    'verification': evidence, 'verification_sha256': sha(certificate),
    'compiled_modules': len(report['builds']), 'audited_declarations': 2414,
    'new_audited_declarations': 66, 'freshly_recompiled_modules': 9,
    'preserved_compiled_modules': 364, 'previous_milestone_inputs_preserved': 638,
    'frozen_inputs': len(report['source_sha256']), 'generation_checks': 41,
    'elapsed_seconds': report['elapsed_seconds'],
    'fcl073_layer_profiles_closed': True, 'fcl073_full_claim_closed': False,
    'fcl075_full_claim_closed': False, 'scope': report['general_centered_profiles_scope'],
    'development_attempts': report['development_attempts'],
    'goal_complete': False, 'novelty_established': False, 'external_publication': False})
changed = [a['id'] for a, b in zip(before['claims'], data['claims']) if a != b]
assert changed == ['FCL-073', 'FCL-075']
assert len(data['claims']) == 262 and len(data['formal_verifications']) == 36
assert data['formal_verifications'][:-1] == before['formal_verifications']
for k in before:
    if k not in {'audit_date', 'note', 'claims', 'formal_verifications'}:
        assert before[k] == data[k], k
write(path, data)
write(HERE / 'registry_integration.json', {'status': 'PASS_G034_PARTIAL_SCOPE_INTEGRATION',
    'changed_claims': changed, 'claims': 262, 'formal_verifications': 36,
    'registry_before_sha256': sha(prior), 'registry_after_sha256': sha(path),
    'verification_sha256': sha(certificate), 'goal_complete': False})
print(json.dumps({'status': 'PASS_G034_PARTIAL_SCOPE_INTEGRATION',
    'changed_claims': changed, 'claims': 262, 'formal_verifications': 36}))

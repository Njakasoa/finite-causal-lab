#!/usr/bin/env python3
"""Freeze G040 only after all final sources, audit and reviews are available."""
from pathlib import Path
import hashlib
import importlib.util
import json
import re

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
FORMAL = REPO / 'formal/degree_six'
SCOPE_FREEZE_AUTHORIZED = True
STATUS = 'PASS_LEAN_GENERAL_CLASS_POSITIVITY_INVERSE_POWER_AND_KERNEL'
SCOPE_KEY = 'general_class_positivity_inverse_power_kernel_scope'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
read = lambda p: json.loads(p.read_text())
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')

spec = importlib.util.spec_from_file_location('g040_scope_generator', HERE / 'generate_audit.py')
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)

REQUIRED_REVIEWS = (
    'class_positivity_inverse_power_independent_review.md',
    'kernel_pseudoinverse_independent_review.md',
    'class_zero_recovery_independent_review.md',
    'workflow_scripts_independent_review.md',
    'final_research_review.md',
)
REQUIRED_NAMES = (
    'DegreeSix.GeneralTensor.ig_profile_energy_eq_zero_iff',
    'DegreeSix.GeneralTensor.gh_class_variational_eq_zero_iff_integer_criterion',
    'DegreeSix.GeneralTensor.gh_class_variational_pos_iff_no_integer_criterion',
    'DegreeSix.GeneralTensor.gh_uniform_zero_class_recovery_period',
    'DegreeSix.GeneralTensor.gh_global_class_asymptotics',
    'DegreeSix.GeneralTensor.finite_gh_minima_ratio_limits',
    'DegreeSix.GeneralTensor.finite_gh_minimum_inverse_power_limits',
    'DegreeSix.QuadraticEnergy.normal_solution_of_kernel_annihilation',
    'DegreeSix.QuadraticEnergy.normal_pseudo_inverse_penrose',
    'DegreeSix.QuadraticEnergy.normal_pseudo_inverse_adjoint_products',
    'DegreeSix.GeneralTensor.ig_incidence_zero_iff_support_equalities',
    'DegreeSix.GeneralTensor.ig_profile_energy_ne_top_iff_full_kernel',
    'DegreeSix.GeneralTensor.ig_normal_solution_exists',
    'DegreeSix.GeneralTensor.ig_pseudo_inverse_penrose',
    'DegreeSix.GeneralTensor.ig_profile_energy_pseudo_inverse_dichotomy',
)


def main():
    assert SCOPE_FREEZE_AUTHORIZED, 'Root must accept the final reviewed scope first'
    assert not (HERE / 'scope.json').exists(), 'Scope is immutable after freeze'
    assert g.GENERATION_AUTHORIZED and g.FINAL_INVENTORY_CONFIRMED
    modules, names = g.ordered_modules(), g.names()
    assert len(modules) == 11 and len(names) == 69
    assert set(REQUIRED_NAMES) <= set(names)
    assert all((HERE / name).is_file() for name in REQUIRED_REVIEWS)
    base = read(HERE / 'baseline.json')
    prior = REPO / base['previous_validation']
    assert sha(prior) == base['previous_validation_sha256']
    expected_sources = {FORMAL / (m.replace('.', '/') + '.lean') for m in base['previous_builds']}
    expected_sources.update(FORMAL / 'DegreeSix' / (m + '.lean') for m in modules + [g.AUDIT])
    actual_sources = set((FORMAL / 'DegreeSix').rglob('*.lean')) | {FORMAL / 'DegreeSix.lean'}
    assert actual_sources == expected_sources, 'Full Lean inventory must match before scope freeze'
    assert (REPO / 'reports/claims.json').read_bytes() == (HERE / 'registry_before.json').read_bytes()
    for rel, digest in base['previous_inputs_sha256'].items():
        assert sha(REPO / rel) == digest, rel
    attempts = sorted(HERE.glob('*_attempt_[0-9]*.json'))
    files, latest, records = {}, {}, []
    for p in attempts:
        d = read(p)
        assert d['timeout_seconds'] == 540 and d['lean_threads'] == 2
        assert d['elapsed_seconds'] < 550 and d['source_unchanged_during_compilation']
        assert sha(p.with_suffix('.lean')) == d['source_sha256']
        assert sha(p.with_suffix('.log')) == d['log_sha256']
        assert (REPO / d['source_snapshot']).resolve() == p.with_suffix('.lean').resolve()
        for f in (p, p.with_suffix('.lean'), p.with_suffix('.log')):
            files[str(f.relative_to(REPO))] = sha(f)
        active = FORMAL / (d['module'].replace('.', '/') + '.lean')
        if d['returncode'] == 0 and sha(active) == d['source_sha256']:
            latest[d['module']] = p
        records.append(dict(file=str(p.relative_to(REPO)), **d))
    expected = {'DegreeSix.' + m for m in modules} | {'DegreeSix.' + g.AUDIT}
    assert expected <= set(latest), sorted(expected - set(latest))
    for module in expected:
        log = latest[module].with_suffix('.log').read_text()
        assert 'warning:' not in log and 'error:' not in log, module
    audit_log = latest['DegreeSix.' + g.AUDIT].with_suffix('.log').read_text()
    found = set(re.findall(r"'([^']+)' depends on axioms:", audit_log))
    found.update(re.findall(r"'([^']+)' does not depend on any axioms", audit_log))
    assert found == set(names)
    success = sum(read(p)['returncode'] == 0 for p in attempts)
    counts = dict(attempts=len(attempts), successes=success,
                  failed_or_timed_out_attempts=len(attempts)-success, files=len(files))
    manifest = dict(status='ALL_LOCAL_ATTEMPTS_ARCHIVED_SOURCE_UNCHANGED',
                    counts=counts, attempts=records, files_sha256=files)
    write(HERE / 'development_attempt_manifest.json', manifest)
    notes = [p for p in HERE.glob('*.md') if p.name != 'inverse_power_notes.md']
    metadata = [p for p in HERE.glob('*.json') if '_attempt_' not in p.name and p.name not in
                {'baseline.json', 'registry_before.json', 'scope.json', 'development_attempt_manifest.json',
                 'reviewed_inventory.json'}]
    consult = REPO / 'experiments/claude_general_full_kernel_abstract_20261014'
    consultation = sorted(p for p in consult.iterdir() if p.is_file())
    assert len(consultation) == 8 and (consult / 'luna_review.md').is_file()
    sources = [FORMAL / 'DegreeSix' / (m + '.lean') for m in modules]
    reviewed = {str(p.relative_to(REPO)): sha(p) for p in sources + notes + metadata + consultation}
    draft = REPO / 'manuscripts/degree_six/main_v0_17_draft.tex'
    assert draft.is_file()
    draft_preflight = read(HERE / 'manuscript_v0_17_draft_preflight.json')
    assert sha(draft) == draft_preflight['draft_sha256'] == \
        '6ee19f1c239f101a921db58f11b6cf9f058745c1aceeed58437f8e1e4c5921be'
    reviewed[str(draft.relative_to(REPO))] = sha(draft)
    public_counts = {m: len(re.findall(r'^\s*(?:theorem|lemma)\s+',
                     g.strip_comments(p.read_text()), re.M)) for m,p in zip(modules,sources)}
    assert sum(public_counts.values()) == 69
    write(HERE / 'reviewed_inventory.json', dict(proof_modules=modules,
        public_theorems=69, counts=public_counts, declarations=names,
        sources_sha256={str(p.relative_to(REPO)): sha(p) for p in sources}))
    metadata.append(HERE / 'reviewed_inventory.json')
    reviewed[str((HERE / 'reviewed_inventory.json').relative_to(REPO))] = sha(HERE / 'reviewed_inventory.json')
    claims = dict(
        classwise_true_integer_minimum_limit_preserved=True,
        classwise_inverse_power_constants_formalized=True,
        zero_class_iff_actual_zero_seed_formalized=True,
        zero_positive_class_arithmetic_criterion_formalized=True,
        eventual_exact_attainment_iff_zero_class_formalized=True,
        one_common_period_for_all_class_conclusions_formalized=True,
        full_actual_centered_kernel_finiteness_criterion_formalized=True,
        normal_solution_existence_derived_not_postulated=True,
        linear_projected_pseudoinverse_four_penrose_identities_formalized=True,
        physical_pseudoinverse_value_and_infinite_dichotomy_formalized=True,
        unrestricted_cross_residue_limit_asserted=False, universal_energy_finiteness_asserted=False,
        period_minimality_asserted=False, causal_success_identity_general_formalized=False,
        fcl073_full_claim_closed=False, fcl075_full_claim_closed=False,
        goal_complete=False, novelty_established=False, external_publication=False)
    baseline = dict(previous_inputs_preserved=1407, previous_compiled_modules_preserved=434,
        previous_audited_declarations=2761, prior_generator_count=46,
        manuscript_artifacts_preserved=30, manuscript_verification_artifacts_preserved=201,
        scratch_artifacts_preserved=63, finalization_artifacts_preserved=15,
        protected_historical_files_preserved=4976, registry_claims=262, registry_formal_verifications=41)
    scope = dict(status=STATUS, scope_key=SCOPE_KEY, date='2026-10-14', proof_modules=modules,
        audit_module=g.AUDIT, required_public_declarations=list(REQUIRED_NAMES),
        public_declaration_count=69, reviewed_source_sha256=reviewed,
        reviewed_notes=sorted(str(p.relative_to(REPO)) for p in notes),
        reviewed_metadata=sorted(str(p.relative_to(REPO)) for p in metadata),
        reviewed_consultation_artifacts=[str(p.relative_to(REPO)) for p in consultation],
        baseline=baseline, claims=claims, attempt_manifest=dict(
            path=str((HERE / 'development_attempt_manifest.json').relative_to(REPO)), counts=counts),
        domain='Physical kernel theorems: m,T>0, B nonnegative, delta centered; c nonzero for the finiteness dichotomy. Class asymptotics: fixed m,T>=2, 0<r<m, one D and positive P before all valid residues, real finite attained values and every divergent size sequence eventually in a class. Actual seeds are never postulated to minimize.',
        remaining_obligations=[
            'The general causal identity identifying robust optimized success with M^(-T) remains open, with all memories, preparation and adaptive policy quantifiers explicit.',
            'Complete D6/general correspondences and operational consequences remain open.',
            'FCL-071 historical obligations, EC1, NP53.2-6, height, Presburger, minimal field and weighted requirements remain open.',
            'A direct recovery theorem for arbitrary irrational targets may be formalized separately; it is not required as a premise for the proved class limit.',
            'Primary-source priority audit and novelty assessment remain open.'])
    write(HERE / 'scope.json', scope)
    print(json.dumps(dict(status='PASS_G040_SCOPE_AND_ATTEMPTS_FROZEN',
        proof_modules=len(modules), public_theorems=69, counts=counts)))


if __name__ == '__main__':
    main()

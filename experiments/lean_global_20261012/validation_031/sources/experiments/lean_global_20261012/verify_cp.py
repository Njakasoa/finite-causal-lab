#!/usr/bin/env python3
"""Offline complete replay of general D6 CP equivalence; full tensor gap limit remains open."""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import time

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
ROOT = REPO / 'formal/degree_six'
PREVIOUS = REPO / 'experiments/lean_profiles_20261012'
spec = importlib.util.spec_from_file_location('profiles_replay', PREVIOUS / 'verify.py')
previous = importlib.util.module_from_spec(spec)
spec.loader.exec_module(previous)
algebra = previous.algebra
spec_population = importlib.util.spec_from_file_location('population_replay', SESSION / 'verify.py')
population = importlib.util.module_from_spec(spec_population)
spec_population.loader.exec_module(population)
spec_balancing = importlib.util.spec_from_file_location('balancing_replay', SESSION / 'verify_balancing.py')
balancing = importlib.util.module_from_spec(spec_balancing)
spec_balancing.loader.exec_module(balancing)
spec_global_pb = importlib.util.spec_from_file_location('global_pb_replay', SESSION / 'verify_global_pb.py')
global_pb = importlib.util.module_from_spec(spec_global_pb)
spec_global_pb.loader.exec_module(global_pb)
spec_tensor_objects = importlib.util.spec_from_file_location('tensor_objects_replay', SESSION / 'verify_tensor_objects.py')
tensor_objects = importlib.util.module_from_spec(spec_tensor_objects)
spec_tensor_objects.loader.exec_module(tensor_objects)
spec_tensor_balancing = importlib.util.spec_from_file_location('tensor_balancing_replay', SESSION / 'verify_tensor_balancing.py')
tensor_balancing = importlib.util.module_from_spec(spec_tensor_balancing)
spec_tensor_balancing.loader.exec_module(tensor_balancing)
spec_tensor_scalar = importlib.util.spec_from_file_location('tensor_scalar_replay', SESSION / 'verify_tensor_scalar.py')
tensor_scalar = importlib.util.module_from_spec(spec_tensor_scalar)
spec_tensor_scalar.loader.exec_module(tensor_scalar)
NEW = ['FiniteAssignment', 'BinarySchedule', 'IntegerSchedule',
       'CentralIntegerConstruction', 'ProfileConstruction', 'CPConstructionAudit']
MODULES = tensor_scalar.MODULES + ['DegreeSix.' + name for name in NEW]
ALLOWED_CHANGES = {'AGENTS.md', 'README.md', 'STATE.md', 'RESEARCH_QUESTION.md',
                   'formal/degree_six/README.md', 'manuscripts/degree_six/README.md',
                   'reports/claims.json'}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    ids = [int(p.name.split('_')[1]) for p in SESSION.glob('validation_[0-9][0-9][0-9]')]
    folder = SESSION / f'validation_{max(ids, default=0)+1:03d}'
    folder.mkdir()
    start = time.monotonic()
    sources = list((ROOT / 'DegreeSix').glob('*.lean')) + [ROOT / 'DegreeSix.lean']
    assert {str(p.relative_to(ROOT)) for p in sources} == {
        module.replace('.', '/') + '.lean' for module in MODULES}, 'Unregistered Lean module'
    inputs = sources + [ROOT / name for name in [
        'lakefile.toml', 'lake-manifest.json', 'lean-toolchain']]
    inputs += list(SESSION.glob('*.py')) + [SESSION / 'baseline_sha256.json',
        SESSION / 'balancing_baseline.json', SESSION / 'global_pb_baseline.json',
        SESSION / 'tensor_objects_baseline.json', SESSION / 'tensor_balancing_baseline.json', SESSION / 'tensor_scalar_baseline.json', SESSION / 'cp_baseline.json',
        SESSION / 'validation_001/verification.json', SESSION / 'validation_002/verification.json',
        SESSION / 'validation_003/verification.json', SESSION / 'validation_004/verification.json', SESSION / 'validation_005/verification.json', SESSION / 'validation_006/verification.json']
    before = {str(p.relative_to(REPO)): sha(p) for p in inputs}
    for p in inputs:
        dest = folder / 'sources' / p.relative_to(REPO)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(p.read_bytes())
    for p in sources:
        source = p.read_text()
        assert 'set_option autoImplicit false' in source, p
        clean = re.sub(r'/-.*?-/|--[^\n]*', '', source, flags=re.S)
        assert not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe)\b', clean), p
    env = os.environ.copy()
    env['PATH'] = str(ROOT / '.tools/lean-4.34.1-linux/bin') + ':' + env['PATH']
    env['LEAN_NUM_THREADS'] = '2'
    version = subprocess.check_output(['lean', '--version'], cwd=ROOT, env=env, text=True).strip()
    assert 'version 4.34.1,' in version
    deps = {}
    for package in json.loads((ROOT / 'lake-manifest.json').read_text())['packages']:
        commit = subprocess.check_output(['git', '-C', str(ROOT / '.lake/packages' / package['name']),
                                         'rev-parse', 'HEAD'], text=True).strip()
        assert commit == package['rev']
        deps[package['name']] = commit
    assert deps['mathlib'] == 'd13f23b723b8a846827a245b89c10fc7d3f11612'
    generators = [ROOT / 'generate_certificates.py']
    generators += [previous.PREVIOUS / f'generate_{name}.py'
                   for name in ['data', 'signs', 'stationarity', 'dual', 'audit']]
    generators += [PREVIOUS / 'generate_integer.py', PREVIOUS / 'generate_audit.py',
                   SESSION / 'generate_audit.py', SESSION / 'generate_balancing_audit.py',
                   SESSION / 'generate_global_pb_audit.py', SESSION / 'generate_tensor_objects_audit.py', SESSION / 'generate_tensor_balancing_audit.py', SESSION / 'generate_tensor_scalar_audit.py', SESSION / 'generate_cp_audit.py']
    generation = {}
    for p in generators:
        name = p.parent.name + '_' + p.stem
        generation[name] = algebra.run(['python3', '-B', str(p), '--check'], env, folder, name)
    builds = {}
    for module in MODULES:
        source = ROOT / (module.replace('.', '/') + '.lean')
        output = ROOT / '.lake/build/lib/lean' / (module.replace('.', '/') + '.olean')
        output.parent.mkdir(parents=True, exist_ok=True)
        name = module.replace('.', '_')
        builds[module] = algebra.run(['lake', 'env', 'lean', '-j2', '-T4000000',
                                     '-o', str(output), str(source)], env, folder, name)
        builds[module]['olean_sha256'] = sha(output)
        log = (folder / (name + '.log')).read_text()
        assert 'warning:' not in log and 'error:' not in log, module
        print(f'PASS {module}: {builds[module]["elapsed_seconds"]:.3f}s', flush=True)
    audited = {}
    new_names = set()
    for name in ['Audit', 'CouplingAudit', 'ProfilesAudit', 'PopulationAudit', 'PopulationBalancingAudit', 'GlobalPBAudit', 'TensorObjectsAudit', 'TensorBalancingAudit', 'TensorScalarAudit', 'CPConstructionAudit']:
        log = (folder / ('DegreeSix_' + name + '.log')).read_text()
        entries = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", log)
        entries += [(n, '') for n in re.findall(r"'([^']+)' does not depend on any axioms", log)]
        expected = set(re.findall(r'#print axioms (\S+)', (ROOT / 'DegreeSix' / (name+'.lean')).read_text()))
        assert {n for n, _ in entries} == expected
        if name == 'CPConstructionAudit':
            new_names = expected
        for theorem, axioms in entries:
            actual = set(a.strip() for a in axioms.split(',') if a.strip())
            assert actual <= algebra.ALLOWED_AXIOMS, (theorem, actual)
            audited[theorem] = sorted(actual)
    assert all(sha(REPO / path) == digest for path, digest in before.items())
    prior_report = json.loads((SESSION / 'validation_006/verification.json').read_text())
    prior_protected = prior_report['source_sha256']
    assert all(sha(REPO / p) == h for p, h in prior_protected.items()), 'Earlier Lean milestone changed'
    global_baseline = json.loads((SESSION / 'cp_baseline.json').read_text())
    assert sha(REPO / 'reports/claims.json') == global_baseline['registry_sha256'], 'Registry changed during replay'
    baseline = json.loads((SESSION / 'baseline_sha256.json').read_text())
    preserved = {p: h for p, h in baseline['files'].items() if p not in ALLOWED_CHANGES}
    assert all(sha(REPO / p) == h for p, h in preserved.items())
    registry_before = json.loads(subprocess.check_output([
        'git', 'show', baseline['base_commit'] + ':reports/claims.json'], cwd=REPO, text=True))
    registry = json.loads((REPO / 'reports/claims.json').read_text())
    for field in ['claims', 'external_source_audits', 'manuscript_drafts', 'manuscript_outputs']:
        assert registry[field] == registry_before[field], field
    assert registry['formal_verifications'][:len(registry_before['formal_verifications'])] == \
        registry_before['formal_verifications']
    report = {
        'status': 'PASS_LEAN_D6_GENERAL_CP_EQUIVALENCE',
        'base_commit': baseline['base_commit'], 'lean': version, 'dependencies': deps,
        'source_sha256': before, 'source_preservation': True,
        'historical_files_preserved': len(preserved), 'previous_milestone_inputs_preserved': len(prior_protected),
        'registry_before_sha256': global_baseline['registry_sha256'], 'generation': generation, 'builds': builds,
        'audited_declarations': len(audited), 'new_audited_declarations': len(new_names),
        'axiom_audit': audited, 'allowed_logical_axioms': sorted(algebra.ALLOWED_AXIOMS),
        'population_aggregation_and_uniform_lift_formalized': True,
        'extended_energy_equality_formalized': True,
        'replication_finite_certificates_formalized': True,
        'canonical_d6_population_connection_formalized': True,
        'centered_unrestricted_energy_equality_formalized': True,
        'terminating_rational_population_balancing_formalized': True,
        'denominator_clearing_and_finite_label_realization_formalized': True,
        'terminating_integer_block_energy_balancing_formalized': True,
        'balanced_clone_composite_certificate_formalized': True,
        'two_level_block_count_and_divisibility_formalized': True,
        'global_pb_formalized': True,
        'global_pb_scope': 'D6, q%45=7, all explicit CP degree profiles and all realized integer-plan profiles',
        'canonical_global_minimum_attained_formalized': True,
        'realized_profile_conditions_derived_formalized': True,
        'singular_and_infinite_energy_competitors_included': True,
        'tensor_norm_maximum_and_continuity_formalized': True,
        'integer_and_integral_margin_relaxed_domains_formalized': True,
        'actual_integer_and_relaxed_minima_attained_formalized': True,
        'actual_relaxed_le_integer_formalized': True,
        'scalar_positive_maximizer_constructed_unique_formalized': True,
        'constructed_scalar_parameter_slope_limit_formalized': True,
        'integer_plan_to_actual_tensor_bridge_formalized': True,
        'tensor_norm_margin_bound_formalized': True,
        'reference_tensor_relaxed_feasibility_and_upper_bound_formalized': True,
        'tensor_independent_label_permutations_and_mix_contraction_formalized': True,
        'actual_tensor_unit_margin_transfers_formalized': True,
        'terminating_actual_tensor_margin_balancing_formalized': True,
        'six_low_ten_high_margins_derived_formalized': True,
        'actual_relaxed_minimum_attained_at_balanced_tensor_formalized': True,
        'two_level_test_lower_bound_for_actual_relaxation_formalized': True,
        'weighted_am_gm_norm_certificate_formalized': True,
        'reference_tensor_norm_scalar_equality_formalized': True,
        'actual_relaxation_scalar_formula_formalized': True,
        'actual_relaxed_minimum_first_order_formalized': True,
        'general_cp_iff_formalized': True,
        'general_cp_scope': 'All real D6 profiles, every natural q with q%45=7; no large-q or positive-degree assumption',
        'general_cp_actual_integer_tensor_bridge_formalized': True,
        'full_tensor_norm_asymptotic_formalized': False,
        'remaining_obligations': [
            'integer upper bound, global curvature, stability and compactness extraction',
            'Taylor estimates for actual tensor sequences and full recovery',
            'full-class asymptotic limit, causal reduction and remaining historical claims'],
        'novelty_established': False, 'external_publication': False,
        'maximum_simultaneous_lean_processes': 1, 'lean_threads': 2,
        'per_command_timeout_seconds': 540, 'elapsed_seconds': time.monotonic()-start}
    (folder / 'verification.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k: report[k] for k in [
        'status', 'audited_declarations', 'new_audited_declarations', 'elapsed_seconds']}))


if __name__ == '__main__':
    main()

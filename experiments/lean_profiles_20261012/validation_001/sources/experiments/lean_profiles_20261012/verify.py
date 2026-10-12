#!/usr/bin/env python3
"""Offline replay: old D6 chain, canonical CP, PB components, conditional limits."""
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
PREVIOUS = REPO / 'experiments/lean_coupling_20261012'
spec = importlib.util.spec_from_file_location('previous_replay', PREVIOUS/'verify.py')
previous = importlib.util.module_from_spec(spec)
spec.loader.exec_module(previous)
algebra = previous.algebra
NEW = ['ProfileComparison', 'ProfileSymmetry', 'ProfileBalancing', 'PopulationComparison',
       'IntegerPlan', 'IntegerData', 'IntegerProfiles', 'AsymptoticBridge',
       'ProfileRegularization', 'ScalarAsymptotics', 'ProfilesMain', 'ProfilesAudit']
MODULES = previous.MODULES + ['DegreeSix.'+name for name in NEW]
ALLOWED_CHANGES = {'README.md', 'STATE.md', 'RESEARCH_QUESTION.md',
                   'formal/degree_six/README.md', 'manuscripts/degree_six/README.md',
                   'reports/claims.json'}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    ids = [int(p.name.split('_')[1]) for p in SESSION.glob('validation_[0-9][0-9][0-9]')]
    folder = SESSION/f'validation_{max(ids, default=0)+1:03d}'
    folder.mkdir()
    start = time.monotonic()
    inputs = list((ROOT/'DegreeSix').glob('*.lean')) + [ROOT/'DegreeSix.lean',
              ROOT/'lakefile.toml', ROOT/'lake-manifest.json', ROOT/'lean-toolchain']
    inputs += list(ROOT.glob('*.py')) + list(SESSION.glob('*.py'))
    inputs += list(PREVIOUS.glob('generate_*.py')) + [PREVIOUS/'stationarity_coefficients.json',
              PREVIOUS/'verify.py', SESSION/'integer_plans.json']
    before = {str(p.relative_to(REPO)): sha(p) for p in inputs}
    for path in inputs:
        dest = folder/'sources'/path.relative_to(REPO)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(path.read_bytes())
    for path in (ROOT/'DegreeSix').glob('*.lean'):
        source = path.read_text()
        assert 'set_option autoImplicit false' in source, path
        clean = re.sub(r'/-.*?-/|--[^\n]*', '', source, flags=re.S)
        assert not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe)\b', clean), path
    env = os.environ.copy()
    env['PATH'] = str(ROOT/'.tools/lean-4.34.1-linux/bin')+':'+env['PATH']
    env['LEAN_NUM_THREADS'] = '2'
    version = subprocess.check_output(['lean', '--version'], cwd=ROOT, env=env, text=True).strip()
    assert 'version 4.34.1,' in version
    deps = {}
    for package in json.loads((ROOT/'lake-manifest.json').read_text())['packages']:
        commit = subprocess.check_output(['git', '-C', str(ROOT/'.lake/packages'/package['name']),
                                         'rev-parse', 'HEAD'], text=True).strip()
        assert commit == package['rev']
        deps[package['name']] = commit
    assert deps['mathlib'] == 'd13f23b723b8a846827a245b89c10fc7d3f11612'
    generators = [ROOT/'generate_certificates.py']
    generators += [PREVIOUS/f'generate_{name}.py' for name in ['data', 'signs', 'stationarity', 'dual', 'audit']]
    generators += [SESSION/'generate_integer.py', SESSION/'generate_audit.py']
    generation = {}
    for path in generators:
        name = path.parent.name+'_'+path.stem
        generation[name] = algebra.run(['python3', '-B', str(path), '--check'], env, folder, name)
    transcription = algebra.check_transcription()
    builds = {}
    for module in MODULES:
        source = ROOT/(module.replace('.', '/')+'.lean')
        output = ROOT/'.lake/build/lib/lean'/(module.replace('.', '/')+'.olean')
        output.parent.mkdir(parents=True, exist_ok=True)
        name = module.replace('.', '_')
        builds[module] = algebra.run(['lake', 'env', 'lean', '-j2', '-T4000000',
                                     '-o', str(output), str(source)], env, folder, name)
        builds[module]['olean_sha256'] = sha(output)
        log = (folder/(name+'.log')).read_text()
        assert 'warning:' not in log and 'error:' not in log, module
        print(f'PASS {module}: {builds[module]["elapsed_seconds"]:.3f}s', flush=True)
    audited = {}
    new_names = set()
    for name in ['Audit', 'CouplingAudit', 'ProfilesAudit']:
        log = (folder/('DegreeSix_'+name+'.log')).read_text()
        entries = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", log)
        entries += [(n, '') for n in re.findall(r"'([^']+)' does not depend on any axioms", log)]
        expected = set(re.findall(r'#print axioms (\S+)', (ROOT/'DegreeSix'/(name+'.lean')).read_text()))
        assert {n for n, a in entries} == expected, name
        if name == 'ProfilesAudit':
            new_names = expected
        for theorem, axioms in entries:
            actual = set(a.strip() for a in axioms.split(',') if a.strip())
            assert actual <= algebra.ALLOWED_AXIOMS, (theorem, actual)
            audited[theorem] = sorted(actual)
    assert all(sha(REPO/path) == digest for path, digest in before.items())
    baseline = json.loads((SESSION/'baseline_sha256.json').read_text())
    preserved = {path: digest for path, digest in baseline['files'].items() if path not in ALLOWED_CHANGES}
    assert all(sha(REPO/path) == digest for path, digest in preserved.items())
    report = {'status': 'PASS_LEAN_CANONICAL_CP_PB_COMPONENTS_CONDITIONAL_ASYMPTOTIC_BRIDGE',
              'base_commit': baseline['base_commit'], 'lean': version, 'dependencies': deps,
              'source_sha256': before, 'source_preservation': True,
              'historical_files_preserved': len(preserved),
              'historical_algebra_transcription': transcription, 'generation': generation,
              'builds': builds, 'audited_declarations': len(audited),
              'new_audited_declarations': len(new_names), 'axiom_audit': audited,
              'allowed_logical_axioms': sorted(algebra.ALLOWED_AXIOMS),
              'canonical_integer_realization': {'threshold': 97, 'modulus': 45, 'residue': 7,
                                                'universal': True, 'seed_cells': 74, 'increment_cells': 66},
              'pb_components': ['joint coupling/profile convexity', 'type preserving permutations',
                                'finite comparison chains', 'population convexity and dilation',
                                'integer transfer and canonical mark counts', 'universal norm bound'],
              'asymptotic_components': ['exact gamma and Taylor polynomial rescaling',
                                       'conditional cluster lower bound, including singular energies',
                                       'conditional recovery squeeze', 'sixty residue union',
                                       'positive uniform coupling and regularization bound',
                                       'quantitative scalar stationarity matching'],
              'remaining_obligations': ['global population aggregation, cloning and return to 16 labels',
                                        'general CP sufficiency for arbitrary profiles',
                                        'tensor norm definition and derivative estimates',
                                        'integer upper bound, stability and compactness extraction',
                                        'Taylor hypotheses for actual tensor sequences and recovery'],
              'global_pb_formalized': False, 'general_cp_iff_formalized': False,
              'full_tensor_norm_asymptotic_formalized': False,
              'novelty_established': False, 'external_publication': False,
              'maximum_simultaneous_lean_processes': 1, 'lean_threads': 2,
              'per_command_timeout_seconds': 540, 'elapsed_seconds': time.monotonic()-start}
    (folder/'verification.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k: report[k] for k in ['status', 'audited_declarations',
                                          'new_audited_declarations', 'elapsed_seconds']}), flush=True)


if __name__ == '__main__':
    main()

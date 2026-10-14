#!/usr/bin/env python3
"""Preserve validation026 and freshly replay the full PB canonical-return extension."""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import time

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
ROOT = REPO / 'formal/degree_six'
PRIOR_PATH = SESSION / 'validation_026/verification.json'
read = lambda p: json.loads(p.read_text())
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
PRIOR = read(PRIOR_PATH)
BASE = read(SESSION / 'general_pb_return_baseline.json')
BEFORE = read(SESSION / 'general_pb_return_registry_before.json')
ALLOWED = {'propext', 'Classical.choice', 'Quot.sound'}
STATUS = 'PASS_LEAN_GENERAL_PB_CANONICAL_RETURN_AND_CP'
SCOPE_PATH = SESSION / 'general_pb_return_scope.json'
spec = importlib.util.spec_from_file_location('return_audit', SESSION / 'generate_general_pb_return_audit.py')
generator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(generator)
NEW = ['DegreeSix.' + m for m in generator.MODULES] + ['DegreeSix.GeneralPBReturnAudit']
MODULES = list(PRIOR['builds']) + NEW
NAMES = generator.names()


def axioms(log):
    items = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", log)
    items += [(n, '') for n in re.findall(r"'([^']+)' does not depend on any axioms", log)]
    return {n: sorted(a.strip() for a in aa.split(',') if a.strip()) for n, aa in items}


def preserve():
    assert sha(PRIOR_PATH) == BASE['previous_validation_sha256']
    assert sha(SESSION / 'general_pb_return_registry_before.json') == BASE['registry_sha256']
    assert len(PRIOR['source_sha256']) == BASE['previous_inputs'] == 433
    for p, h in PRIOR['source_sha256'].items():
        assert sha(REPO / p) == h and sha(PRIOR_PATH.parent / 'sources' / p) == h, p
    exceptions = {'AGENTS.md', 'README.md', 'STATE.md', 'RESEARCH_QUESTION.md',
                  'formal/degree_six/README.md', 'manuscripts/degree_six/README.md', 'reports/claims.json'}
    protected = {p: h for p, h in read(SESSION / 'baseline_sha256.json')['files'].items()
                 if p not in exceptions}
    assert len(protected) == 4976
    assert all(sha(REPO / p) == h for p, h in protected.items())
    assert all(sha(REPO / p) == h for p, h in BASE['preserved_manuscript_artifacts'].items())
    assert subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=REPO, text=True).strip() == BASE['base_commit']


def prior_artifacts():
    assert len(PRIOR['builds']) == 289 and PRIOR['audited_declarations'] == 1688
    found = {}
    for module, d in PRIOR['builds'].items():
        rel = module.replace('.', '/') + '.olean'
        log = PRIOR_PATH.parent / (module.replace('.', '_') + '.log')
        assert d['returncode'] == 0 and sha(log) == d['log_sha256']
        assert 'warning:' not in log.read_text() and 'error:' not in log.read_text()
        assert sha(ROOT / '.lake/build/lib/lean' / rel) == d['olean_sha256']
        assert sha(PRIOR_PATH.parent / 'compiled' / rel) == d['olean_sha256']
        found.update(axioms(log.read_text()))
    assert found == PRIOR['axiom_audit']
    assert all(set(a) <= ALLOWED for a in found.values())


def inputs():
    paths = {REPO / p for p in PRIOR['source_sha256']}
    paths.update((ROOT / 'DegreeSix').glob('*.lean'))
    paths.update(SESSION.glob('*.py'))
    paths.update([PRIOR_PATH, SESSION / 'general_pb_return_baseline.json',
                  SESSION / 'general_pb_return_registry_before.json', SCOPE_PATH])
    scope = read(SCOPE_PATH)
    assert scope['status'] == 'REVIEWED_GENERAL_PB_CANONICAL_RETURN_AND_CP'
    for p, h in scope['reviewed_source_sha256'].items():
        assert sha(REPO / p) == h, p
        paths.add(REPO / p)
    sources = list((ROOT / 'DegreeSix').glob('*.lean')) + [ROOT / 'DegreeSix.lean']
    assert {str(p.relative_to(ROOT)) for p in sources} == {m.replace('.', '/') + '.lean' for m in MODULES}
    for p in sources:
        source = p.read_text()
        assert 'set_option autoImplicit false' in source
        clean = re.sub(r'/-.*?-/|--[^\n]*', '', source, flags=re.S)
        assert not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe)\b', clean), p
    return {str(p.relative_to(REPO)): sha(p) for p in sorted(paths)}


def development():
    latest = {}
    for p in sorted(SESSION.glob('*.json'), key=lambda q: q.stat().st_mtime_ns):
        d = read(p)
        if isinstance(d, dict) and d.get('module') in NEW and p.with_suffix('.lean').exists():
            latest[d['module']] = (p, d)
    assert set(latest) == set(NEW), set(NEW) - set(latest)
    for module, (p, d) in latest.items():
        assert d['returncode'] == 0 and sha(ROOT / (module.replace('.', '/') + '.lean')) == d['source_sha256'], module
        assert sha(p.with_suffix('.lean')) == d['source_sha256']
        log = p.with_suffix('.log')
        assert sha(log) == d['log_sha256']
        assert 'warning:' not in log.read_text() and 'error:' not in log.read_text(), module
    audit = axioms(latest[NEW[-1]][0].with_suffix('.log').read_text())
    assert set(audit) == set(NAMES) and all(set(a) <= ALLOWED for a in audit.values())


def artifacts(folder, r):
    assert all(sha(REPO / p) == h and sha(folder / 'sources' / p) == h for p, h in r['source_sha256'].items())
    for module, d in r['builds'].items():
        rel = module.replace('.', '/') + '.olean'
        assert d['returncode'] == 0
        assert sha(ROOT / '.lake/build/lib/lean' / rel) == d['olean_sha256']
        assert sha(folder / 'compiled' / rel) == d['olean_sha256']
        log = folder / (module.replace('.', '_') + '.log')
        assert sha(log) == d['log_sha256'] and 'warning:' not in log.read_text() and 'error:' not in log.read_text()
    for name, d in r['generation'].items():
        assert d['returncode'] == 0 and sha(folder / (name + '.log')) == d['log_sha256']


def replay():
    preserve(); prior_artifacts(); development()
    assert read(REPO / 'reports/claims.json') == BEFORE
    start = time.monotonic()
    frozen = inputs()
    env = os.environ.copy()
    env['PATH'] = str(ROOT / '.tools/lean-4.34.1-linux/bin') + ':' + env['PATH']
    env['LEAN_NUM_THREADS'] = '2'
    lean = subprocess.check_output(['lean', '--version'], cwd=ROOT, env=env, text=True).strip()
    assert lean == PRIOR['lean']
    deps = {}
    for pkg in read(ROOT / 'lake-manifest.json')['packages']:
        commit = subprocess.check_output(['git', '-C', str(ROOT / '.lake/packages' / pkg['name']),
                                          'rev-parse', 'HEAD'], text=True).strip()
        assert commit == pkg['rev']; deps[pkg['name']] = commit
    assert deps == PRIOR['dependencies'] and len(deps) == 9
    ids = [int(p.name.split('_')[1]) for p in SESSION.glob('validation_[0-9][0-9][0-9]')]
    folder = SESSION / f'validation_{max(ids) + 1:03d}'
    folder.mkdir()
    for p, h in frozen.items():
        dest = folder / 'sources' / p; dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO / p, dest); assert sha(dest) == h
    spec = importlib.util.spec_from_file_location('return_runner', ROOT / 'verify.py')
    runner = importlib.util.module_from_spec(spec); spec.loader.exec_module(runner)
    commands = {name: d['command'] for name, d in PRIOR['generation'].items()}
    commands['lean_global_20261012_generate_general_pb_return_audit'] = [
        'python3', '-B', str(SESSION / 'generate_general_pb_return_audit.py'), '--check']
    assert len(commands) == 35
    generation = {name: runner.run(cmd, env, folder, name) for name, cmd in commands.items()}
    builds = {}
    for module, d in PRIOR['builds'].items():
        shutil.copyfile(PRIOR_PATH.parent / (module.replace('.', '_') + '.log'),
                        folder / (module.replace('.', '_') + '.log'))
        builds[module] = dict(d, preserved_from=str(PRIOR_PATH.relative_to(REPO)),
                             preserved_report_sha256=sha(PRIOR_PATH))
    print('PASS: 289 certified modules and 433 frozen prior inputs preserved', flush=True)
    fresh_start = time.monotonic()
    for module in NEW:
        source = ROOT / (module.replace('.', '/') + '.lean')
        output = ROOT / '.lake/build/lib/lean' / (module.replace('.', '/') + '.olean')
        d = runner.run(['lake', 'env', 'lean', '-j2', '-T4000000', '-o', str(output), str(source)],
                       env, folder, module.replace('.', '_'))
        d['olean_sha256'] = sha(output)
        log = (folder / (module.replace('.', '_') + '.log')).read_text()
        assert 'warning:' not in log and 'error:' not in log, module
        builds[module] = d
        print(f'PASS FRESH {module}: {d["elapsed_seconds"]:.3f}s', flush=True)
    fresh_seconds = time.monotonic() - fresh_start
    found = {}
    for module, d in builds.items():
        rel = module.replace('.', '/') + '.olean'; target = folder / 'compiled' / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / '.lake/build/lib/lean' / rel, target)
        found.update(axioms((folder / (module.replace('.', '_') + '.log')).read_text()))
    assert set(found) == set(PRIOR['axiom_audit']) | set(NAMES)
    assert all(set(a) <= ALLOWED for a in found.values())
    preserve(); prior_artifacts()
    elapsed = time.monotonic() - start
    assert elapsed < 590
    r = dict(PRIOR)
    scope = read(SCOPE_PATH)
    r['preserved_validation026_general_pb_extension_scope'] = r.pop('general_pb_extension_scope')
    r.update(status=STATUS, base_commit=BASE['base_commit'], lean=lean, dependencies=deps,
             source_sha256=frozen, generation=generation, builds=builds, axiom_audit=found,
             audited_declarations=len(found), new_audited_declarations=len(NAMES),
             prior_validation=str(PRIOR_PATH.relative_to(REPO)), prior_validation_sha256=sha(PRIOR_PATH),
             preserved_compiled_modules=289, previous_milestone_inputs_preserved=433,
             freshly_recompiled_modules=len(NEW), elapsed_seconds=elapsed,
             replay_batches=[{'modules': len(NEW), 'elapsed_seconds': fresh_seconds}],
             preserved_baseline_replay_batches=PRIOR['replay_batches'],
             verification_kind='PRESERVED_CERTIFIED_BASELINE_AND_FRESH_CANONICAL_RETURN_REPLAY',
             historical_files_preserved=4976, manuscript_versions_0_2_and_0_3_preserved=True,
             general_pb_canonical_return_and_cp_formalized=True,
             general_pb_full_end_to_end_formalized=scope['general_pb_claim_fcl140_closed'],
             general_pb_claim_fcl140_closed=scope['general_pb_claim_fcl140_closed'],
             general_pb_return_scope=scope,
             general_pb_extension_scope='General PB.1/FCL-140: exact canonical return, eventual integer CP realization and a physical centered canonical minimum on every nonempty admissible residue class. The old validation026 scope is preserved separately as historical provenance.',
             remaining_obligations=scope['remaining_obligations'],
             full_historical_arithmetic_claims_closed=False, goal_complete=False,
             maximum_simultaneous_lean_processes=1, lean_threads=2)
    artifacts(folder, r)
    write(folder / 'verification.json', r)
    print(json.dumps({'status': STATUS, 'folder': folder.name, 'modules': len(builds),
                      'new_theorems': len(NAMES), 'audited_declarations': len(found),
                      'elapsed_seconds': elapsed, 'sha256': sha(folder / 'verification.json')}))


def check(folder=None):
    preserve(); prior_artifacts(); development()
    frozen = inputs()
    if folder is None:
        assert read(REPO / 'reports/claims.json') == BEFORE
        print(json.dumps({'status': 'PASS_GENERAL_PB_RETURN_PREFLIGHT', 'modules': len(MODULES),
                          'new_theorems': len(NAMES), 'frozen_inputs': len(frozen)}))
        return
    r = read(folder / 'verification.json')
    assert r['status'] == STATUS and list(r['builds']) == MODULES
    assert r['source_sha256'] == frozen and r['new_audited_declarations'] == len(NAMES)
    assert len(r['axiom_audit']) == r['audited_declarations'] == 1688 + len(NAMES)
    assert r['preserved_compiled_modules'] == 289 and r['freshly_recompiled_modules'] == len(NEW)
    assert all(r['builds'][m]['preserved_report_sha256'] == sha(PRIOR_PATH) for m in PRIOR['builds'])
    assert len(r['generation']) == 35 and r['elapsed_seconds'] < 590
    artifacts(folder, r)
    print(json.dumps({'status': 'PASS_GENERAL_PB_RETURN_REPLAY_CHECK', 'modules': len(MODULES),
                      'new_theorems': len(NAMES), 'sha256': sha(folder / 'verification.json')}))


if __name__ == '__main__':
    args = sys.argv[1:]
    if args == ['--replay']:
        replay()
    elif len(args) == 2 and args[0] == '--check':
        assert re.fullmatch(r'validation_[0-9]{3}', args[1])
        check(SESSION / args[1])
    else:
        assert not args
        check()

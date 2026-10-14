#!/usr/bin/env python3
"""Offline targeted replay; preserve the certified validation025 baseline."""
from pathlib import Path
import datetime
import hashlib
import json
import os
import re
import signal
import subprocess
import time

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
ROOT = REPO / 'formal/degree_six'
PRIOR_PATH = SESSION / 'validation_025/verification.json'
PRIOR_SHA = '7903349ef56fb1a85737765f8712d1a9f64f7c9d473a7b4d5609c79adc618b28'
MODULES = ['DegreeSix.TensorGlobalCurvature',
           'DegreeSix.TensorIntegerNormUpper', 'DegreeSix.GlobalCurvatureAudit']
ALLOWED = {'propext', 'Classical.choice', 'Quot.sound'}
EXCEPTIONS = {'AGENTS.md', 'README.md', 'STATE.md', 'RESEARCH_QUESTION.md',
              'formal/degree_six/README.md', 'manuscripts/degree_six/README.md',
              'reports/claims.json'}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def axiom_audit(log):
    pairs = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", log)
    pairs += [(n, '') for n in re.findall(
        r"'([^']+)' does not depend on any axioms", log)]
    return {n: sorted(a.strip() for a in aa.split(',') if a.strip())
            for n, aa in pairs}


def preserve(prior):
    assert sha(PRIOR_PATH) == PRIOR_SHA
    assert len(prior['source_sha256']) == 399
    for rel, digest in prior['source_sha256'].items():
        assert sha(REPO / rel) == digest, rel
        assert sha(PRIOR_PATH.parent / 'sources' / rel) == digest, rel
    assert len(prior['builds']) == 261
    found = {}
    for module, build in prior['builds'].items():
        rel = module.replace('.', '/') + '.olean'
        assert build['returncode'] == 0
        assert sha(PRIOR_PATH.parent / 'compiled' / rel) == build['olean_sha256']
        assert sha(ROOT / '.lake/build/lib/lean' / rel) == build['olean_sha256']
        log = PRIOR_PATH.parent / (module.replace('.', '_') + '.log')
        assert sha(log) == build['log_sha256']
        text = log.read_text()
        assert 'warning:' not in text and 'error:' not in text
        found.update(axiom_audit(text))
    assert found == prior['axiom_audit'] and len(found) == 1417
    assert all(set(xs) <= ALLOWED for xs in found.values())
    historical = read(SESSION / 'baseline_sha256.json')['files']
    protected = {p: h for p, h in historical.items() if p not in EXCEPTIONS}
    assert len(protected) == 4976
    for rel, digest in protected.items():
        assert sha(REPO / rel) == digest, rel
    assert subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=REPO,
                                   text=True).strip() == prior['base_commit']


def main():
    prior = read(PRIOR_PATH)
    preserve(prior)
    registry_path = REPO / 'reports/claims.json'
    registry = read(registry_path)
    assert len(registry['claims']) == 262
    assert len(registry['formal_verifications']) == 28
    # Retain all unfinished modules without presenting them as validated025.
    pending = {str(p.relative_to(REPO)): sha(p)
               for p in (ROOT / 'DegreeSix').glob('*.lean')
               if str(p.relative_to(REPO)) not in prior['source_sha256']}
    env = os.environ.copy()
    env['PATH'] = str(ROOT / '.tools/lean-4.34.1-linux/bin') + ':' + env['PATH']
    env['LEAN_NUM_THREADS'] = '2'
    lean = subprocess.check_output(['lean', '--version'], cwd=ROOT,
                                   env=env, text=True).strip()
    assert lean == prior['lean']
    deps = {}
    for p in read(ROOT / 'lake-manifest.json')['packages']:
        rev = subprocess.check_output(
            ['git', '-C', str(ROOT / '.lake/packages' / p['name']),
             'rev-parse', 'HEAD'], text=True).strip()
        assert rev == p['rev']
        deps[p['name']] = rev
    assert deps == prior['dependencies'] and len(deps) == 9
    ids = [int(p.name.rsplit('_', 1)[1])
           for p in SESSION.glob('curvature_upper_validation025_recheck_[0-9][0-9][0-9]')]
    folder = SESSION / f'curvature_upper_validation025_recheck_{max(ids, default=0)+1:03d}'
    folder.mkdir()
    write(folder / 'registry_before.json', registry)
    (folder / Path(__file__).name).write_bytes(Path(__file__).read_bytes())
    builds = {}
    start = time.monotonic()
    for module in MODULES:
        source = ROOT / (module.replace('.', '/') + '.lean')
        clean = re.sub(r'/-.*?-/|--[^\n]*', '', source.read_text(), flags=re.S)
        assert not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe)\b', clean)
        snap = folder / (module.replace('.', '_') + '.lean')
        snap.write_bytes(source.read_bytes())
        output = ROOT / '.lake/build/lib/lean' / (module.replace('.', '/') + '.olean')
        command = ['lake', 'env', 'lean', '-j2', '-T4000000',
                   '-o', str(output), str(source)]
        log = folder / (module.replace('.', '_') + '.log')
        then = time.monotonic()
        with log.open('w') as stream:
            proc = subprocess.Popen(command, cwd=ROOT, env=env, stdout=stream,
                                    stderr=subprocess.STDOUT, start_new_session=True)
            try:
                code = proc.wait(timeout=540)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGTERM)
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    os.killpg(proc.pid, signal.SIGKILL)
                    proc.wait()
                code = 124
        entry = {'command': command, 'cwd': str(ROOT), 'returncode': code,
                 'elapsed_seconds': time.monotonic()-then, 'timeout_seconds': 540,
                 'lean_threads': 2, 'source_sha256': sha(snap),
                 'log_sha256': sha(log)}
        if code == 0:
            entry['olean_sha256'] = sha(output)
            (folder / (module.replace('.', '_') + '.olean')).write_bytes(output.read_bytes())
        builds[module] = entry
        write(folder / 'builds.json', builds)
        print(module, code, round(entry['elapsed_seconds'], 3), flush=True)
        assert code == 0 and 'warning:' not in log.read_text() and 'error:' not in log.read_text()
        assert entry['source_sha256'] == prior['source_sha256'][str(source.relative_to(REPO))]
        assert entry['olean_sha256'] == prior['builds'][module]['olean_sha256']
    names = re.findall(r'^#print axioms (\S+)',
                       (ROOT / 'DegreeSix/GlobalCurvatureAudit.lean').read_text(), re.M)
    audit = axiom_audit((folder / 'DegreeSix_GlobalCurvatureAudit.log').read_text())
    assert len(names) == 57 and set(audit) == set(names)
    assert all(set(xs) <= ALLOWED for xs in audit.values())
    assert audit == {n: prior['axiom_audit'][n] for n in names}
    preserve(prior)
    assert read(registry_path) == registry
    assert all(sha(REPO / p) == h for p, h in pending.items())
    report = {
        'status': 'PASS_TARGETED_CURVATURE_INTEGER_NORM_UPPER_VALIDATION025_RECHECK',
        'checked_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'scope': 'Three unchanged D6 modules recompiled, 57 signatures and axiom sets checked; no new full replay or research milestone',
        'previous_validation': str(PRIOR_PATH.relative_to(REPO)),
        'previous_validation_sha256': PRIOR_SHA,
        'frozen_inputs_checked_unchanged': 399,
        'preserved_compiled_modules_checked': 261,
        'preserved_audited_declarations_checked': 1417,
        'historical_files_checked_unchanged': 4976,
        'unregistered_lean_sources_preserved': pending,
        'unregistered_lean_sources_certified_by_this_check': False,
        'lean': lean, 'dependencies': deps, 'builds': builds,
        'axiom_audit': audit, 'allowed_logical_axioms': sorted(ALLOWED),
        'elapsed_compile_seconds': time.monotonic()-start,
        'registry_before_sha256': sha(registry_path),
        'scientific_claims': 262, 'formal_milestones': 28,
        'new_scientific_claims': 0, 'new_formal_declarations': 0,
        'base_commit_unchanged': prior['base_commit'],
        'preserved_artifacts': {p: sha(REPO / p) for p in
                                ['manuscripts/degree_six/main.tex', 'manuscripts/degree_six/main.pdf']},
        'boundary_differentiability_assumed': False,
        'congruence_required_for_q_minus_three_bound': False,
        'scope_is_arbitrary_modes_and_states': False,
        'goal_complete': False, 'external_publication': False,
        'commit_created': False, 'script_sha256': sha(Path(__file__))}
    write(folder / 'verification.json', report)
    print(str((folder / 'verification.json').relative_to(REPO)), flush=True)


if __name__ == '__main__':
    main()

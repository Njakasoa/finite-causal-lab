#!/usr/bin/env python3
"""Preserve validation025 and replay all general PB foundations and arithmetic corollaries."""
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
PRIOR_PATH = SESSION / 'validation_025/verification.json'
PRIOR = json.loads(PRIOR_PATH.read_text())
BASELINE = json.loads((SESSION / 'general_pb_baseline.json').read_text())
BEFORE = json.loads((SESSION / 'general_pb_registry_before.json').read_text())
STATUS = 'PASS_LEAN_GENERAL_PB_FOUNDATIONS_AND_ARITHMETIC_COROLLARIES'
KIND = 'PRESERVED_CERTIFIED_BASELINE_AND_FRESH_EXTENSION_REPLAY'
ALLOWED = {'propext', 'Classical.choice', 'Quot.sound'}
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
read = lambda p: json.loads(p.read_text())
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2)+'\n')
spec = importlib.util.spec_from_file_location('general_pb_generator', SESSION / 'generate_general_pb_audit.py')
generator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(generator)
NEW = ['DegreeSix.'+m for m in generator.MODULES]+['DegreeSix.GeneralPBExtensionAudit']
MODULES = list(PRIOR['builds'])+NEW
NAMES = generator.names()
assert len(MODULES) == len(set(MODULES)) == 289 and len(NEW) == 28 and len(NAMES) == 271
SCOPE = (
    'General finite mode/category/label/layer optimization, with actual EReal suprema and infima. '
    'Joint convexity, partial-infimum convexity and nonnegative homogeneity include infeasible and infinite-energy models. '
    'Mode permutations transport real couplings and all finite bounds; natural square descent constructs balanced rational populations, preserves moments and clears denominators. '
    'Exact product-fiber first and second moments prove labeled/population infimum equality under normalized layer slopes and horizon>=1, including absent categories and infinite values. '
    'Replication on Label x Fin(s) scales the actual extended infimum for every natural s, including zero. '
    'One-mode involutive mixing transports the actual coupling and charges, has exact (horizon-1) variance correction, preserves all layer margins/support within a category, and contracts the energy. '
    'Actual terminating integer block balancing transports certificates and orders the true infima, with moments and lower/upper degree bounds preserved. '
    'Under nonempty modes and labels, centered charges, total vertex margins one and horizon>=cardMode, centering gives equality of centered and unrestricted energies without rank, connectedness or energy-finiteness assumptions. '
    'Integral populations with a common row cardinal are realized on the original Fin(N) label set; no integral coupling cells are claimed. '
    'Compactness and lower semicontinuity attain the actual infimum whenever the mode type and feasible set are nonempty; infinite minimum values are admitted. '
    'Balanced clone blocks have an explicit quotient bijection; canonical four-category counts, quadratic sum and the true general IG layer slopes are derived including degenerate branches. '
    'Nineteen arithmetic corollaries derive irrationality and degree six of generated fields, divisibility for finite containing fields under explicit energy-membership hypotheses, and separation of normalized true minimum gaps from every fixed rational number. '
    'The complete canonical PB inequality and eventual CP realizability for arbitrary m,T,r remain open, as do descent of optimal energy into coupling-coordinate fields, uniform height bounds, fixed-increment/Presburger rigidity and exhaustive historical counterexamples. '
    'No external novelty claim or completion of all 262 historical claims is asserted.')
REMAINING = [
    'General PB end-to-end canonical comparison, exact quotient identification and eventual CP realizability for arbitrary m,T,r',
    'General IG/state/round/weighted spectral and operational results beyond D6, including historical norm-normalization correspondence',
    'Optimal energy membership in the coupling-coordinate field, including compatible singular systems, and exclusion of rational globally optimal couplings',
    'Uniform denominator/height bounds, fixed-increment rigidity and full semilinear/Presburger consequences',
    'Exhaustive formal correspondence of all historical claims and their counterexamples']
FLAGS = {
    'general_extended_population_convexity_formalized': True,
    'general_terminating_population_first_phase_formalized': True,
    'general_labeled_population_infimum_equality_formalized': True,
    'general_actual_replication_equality_formalized': True,
    'general_actual_labeled_mixing_formalized': True,
    'general_terminating_integer_block_energy_balancing_formalized': True,
    'general_physical_centering_bridge_formalized': True,
    'general_integral_population_realization_formalized': True,
    'general_partial_minimum_attainment_formalized': True,
    'general_block_quotient_canonical_counts_and_ig_slopes_formalized': True,
    'degree_six_irrationality_and_fixed_rational_separation_formalized': True,
    'general_pb_full_end_to_end_formalized': False,
    'optimal_energy_coordinate_field_membership_formalized': False,
    'full_arithmetic_rigidity_and_historical_counterexamples_formalized': False}


def axioms(log):
    entries = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", log)
    entries += [(n, '') for n in re.findall(r"'([^']+)' does not depend on any axioms", log)]
    return {n: sorted(a.strip() for a in aa.split(',') if a.strip()) for n, aa in entries}


def preserve():
    assert sha(PRIOR_PATH) == BASELINE['previous_validation_sha256']
    assert sha(SESSION / 'general_pb_registry_before.json') == BASELINE['registry_sha256']
    assert len(PRIOR['source_sha256']) == 399
    for p, h in PRIOR['source_sha256'].items():
        assert sha(REPO / p) == h and sha(PRIOR_PATH.parent / 'sources' / p) == h, p
    historical = read(SESSION / 'baseline_sha256.json')['files']
    exceptions = {'AGENTS.md', 'README.md', 'STATE.md', 'RESEARCH_QUESTION.md',
                  'formal/degree_six/README.md', 'manuscripts/degree_six/README.md', 'reports/claims.json'}
    protected = {p: h for p, h in historical.items() if p not in exceptions}
    assert len(protected) == 4976
    assert all(sha(REPO / p) == h for p, h in protected.items())
    assert subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=REPO, text=True).strip() == BASELINE['base_commit']


def frozen_inputs():
    paths = {REPO / p for p in PRIOR['source_sha256']}
    paths.update((ROOT / 'DegreeSix').glob('*.lean'))
    paths.update(SESSION.glob('*.py'))
    paths.update([SESSION / 'general_pb_baseline.json', SESSION / 'general_pb_registry_before.json', PRIOR_PATH])
    assert len(paths) == 433, len(paths)
    sources = list((ROOT / 'DegreeSix').glob('*.lean'))+[ROOT / 'DegreeSix.lean']
    assert {str(p.relative_to(ROOT)) for p in sources} == {m.replace('.', '/')+'.lean' for m in MODULES}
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
    assert set(latest) == set(NEW), set(NEW)-set(latest)
    for module, (p, d) in latest.items():
        assert d['returncode'] == 0 and sha(ROOT / (module.replace('.', '/')+'.lean')) == d['source_sha256'], module
        log = p.with_suffix('.log')
        assert sha(log) == d['log_sha256'] and 'warning:' not in log.read_text() and 'error:' not in log.read_text(), module
    audit = axioms(latest[NEW[-1]][0].with_suffix('.log').read_text())
    assert set(audit) == set(NAMES) and all(set(a) <= ALLOWED for a in audit.values())


def baseline_artifacts():
    found = {}
    assert len(PRIOR['builds']) == 261 and PRIOR['audited_declarations'] == 1417
    for module, d in PRIOR['builds'].items():
        log = PRIOR_PATH.parent / (module.replace('.', '_')+'.log')
        assert d['returncode'] == 0 and sha(log) == d['log_sha256']
        assert 'warning:' not in log.read_text() and 'error:' not in log.read_text()
        rel = module.replace('.', '/')+'.olean'
        assert sha(ROOT / '.lake/build/lib/lean' / rel) == d['olean_sha256']
        assert sha(PRIOR_PATH.parent / 'compiled' / rel) == d['olean_sha256']
        found.update(axioms(log.read_text()))
    assert found == PRIOR['axiom_audit'] and all(set(a) <= ALLOWED for a in found.values())


def verify_artifacts(folder, r):
    assert all(sha(REPO / p) == h and sha(folder / 'sources' / p) == h for p, h in r['source_sha256'].items())
    for module, d in r['builds'].items():
        rel = module.replace('.', '/')+'.olean'
        assert d['returncode'] == 0 and sha(ROOT / '.lake/build/lib/lean' / rel) == d['olean_sha256']
        assert sha(folder / 'compiled' / rel) == d['olean_sha256']
        log = folder / (module.replace('.', '_')+'.log')
        assert sha(log) == d['log_sha256'] and 'warning:' not in log.read_text() and 'error:' not in log.read_text()
    for name, d in r['generation'].items():
        assert d['returncode'] == 0 and sha(folder / (name+'.log')) == d['log_sha256']


def replay():
    preserve(); development(); baseline_artifacts()
    assert read(REPO / 'reports/claims.json') == BEFORE
    start = time.monotonic()
    inputs = frozen_inputs()
    env = os.environ.copy()
    env['PATH'] = str(ROOT / '.tools/lean-4.34.1-linux/bin')+':'+env['PATH']
    env['LEAN_NUM_THREADS'] = '2'
    lean = subprocess.check_output(['lean', '--version'], cwd=ROOT, env=env, text=True).strip()
    assert lean == PRIOR['lean']
    deps = {}
    for package in read(ROOT / 'lake-manifest.json')['packages']:
        commit = subprocess.check_output(['git', '-C', str(ROOT / '.lake/packages' / package['name']),
                                          'rev-parse', 'HEAD'], text=True).strip()
        assert commit == package['rev']; deps[package['name']] = commit
    assert deps == PRIOR['dependencies'] and len(deps) == 9
    ids = [int(p.name.split('_')[1]) for p in SESSION.glob('validation_[0-9][0-9][0-9]')]
    folder = SESSION / f'validation_{max(ids)+1:03d}'
    folder.mkdir()
    for p, h in inputs.items():
        dest = folder / 'sources' / p; dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO / p, dest); assert sha(dest) == h
    spec = importlib.util.spec_from_file_location('general_pb_runner', ROOT / 'verify.py')
    runner = importlib.util.module_from_spec(spec); spec.loader.exec_module(runner)
    commands = {name: d['command'] for name, d in PRIOR['generation'].items()}
    commands['lean_global_20261012_generate_general_pb_audit'] = ['python3', '-B', str(SESSION / 'generate_general_pb_audit.py'), '--check']
    assert len(commands) == 34
    generation = {name: runner.run(cmd, env, folder, name) for name, cmd in commands.items()}
    builds = {}
    for module, d in PRIOR['builds'].items():
        name = module.replace('.', '_')
        shutil.copyfile(PRIOR_PATH.parent / (name+'.log'), folder / (name+'.log'))
        old = dict(d); old.update(preserved_from=str(PRIOR_PATH.relative_to(REPO)), preserved_report_sha256=sha(PRIOR_PATH))
        builds[module] = old
    print('PASS: 261 certified baseline modules and 399 prior inputs preserved', flush=True)
    fresh_start = time.monotonic()
    for module in NEW:
        source = ROOT / (module.replace('.', '/')+'.lean')
        output = ROOT / '.lake/build/lib/lean' / (module.replace('.', '/')+'.olean')
        d = runner.run(['lake', 'env', 'lean', '-j2', '-T4000000', '-o', str(output), str(source)],
                       env, folder, module.replace('.', '_'))
        d['olean_sha256'] = sha(output)
        log = (folder / (module.replace('.', '_')+'.log')).read_text()
        assert 'warning:' not in log and 'error:' not in log, module
        builds[module] = d
        print(f'PASS FRESH {module}: {d["elapsed_seconds"]:.3f}s', flush=True)
    fresh_seconds = time.monotonic()-fresh_start
    found = {}
    for module, d in builds.items():
        rel = module.replace('.', '/')+'.olean'; target = folder / 'compiled' / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / '.lake/build/lib/lean' / rel, target)
        found.update(axioms((folder / (module.replace('.', '_')+'.log')).read_text()))
    assert set(found) == set(PRIOR['axiom_audit']) | set(NAMES) and len(found) == 1688
    assert all(set(a) <= ALLOWED for a in found.values())
    preserve(); baseline_artifacts()
    elapsed = time.monotonic()-start; assert elapsed < 590
    result = dict(PRIOR)
    result.update(status=STATUS, verification_kind=KIND, base_commit=BASELINE['base_commit'],
                  lean=lean, dependencies=deps, source_sha256=inputs, source_preservation=True,
                  historical_files_preserved=4976, previous_milestone_inputs_preserved=399,
                  registry_before_sha256=BASELINE['registry_sha256'], generation=generation, builds=builds,
                  audited_declarations=1688, new_audited_declarations=271, axiom_audit=found,
                  allowed_logical_axioms=sorted(ALLOWED), general_pb_extension_scope=SCOPE,
                  remaining_obligations=REMAINING, prior_validation=str(PRIOR_PATH.relative_to(REPO)),
                  prior_validation_sha256=sha(PRIOR_PATH), preserved_compiled_modules=261,
                  freshly_recompiled_modules=28, replay_batches=[{'modules': 28, 'elapsed_seconds': fresh_seconds}],
                  preserved_baseline_replay_batches=PRIOR['replay_batches'], elapsed_seconds=elapsed,
                  mathematical_clone_comparison_only=True, general_pb_claim_fcl140_closed=False,
                  full_historical_arithmetic_claims_closed=False, goal_complete=False,
                  maximum_simultaneous_lean_processes=1, lean_threads=2, **FLAGS)
    result.pop('checkpoints', None); result.pop('phase1_sha256', None)
    verify_artifacts(folder, result)
    write(folder / 'verification.json', result)
    print(json.dumps({'status': STATUS, 'folder': folder.name, 'modules': 289,
                      'freshly_recompiled': 28, 'preserved_compiled': 261, 'audited_declarations': 1688,
                      'new_theorems': 271, 'elapsed_seconds': elapsed, 'verification_sha256': sha(folder / 'verification.json')}))


def finalize(folder):
    preserve(); development(); baseline_artifacts()
    report = folder / 'verification.json'; r = read(report)
    assert r['status'] == STATUS and r['verification_kind'] == KIND
    verify_artifacts(folder, r)
    registry_path = REPO / 'reports/claims.json'
    assert read(registry_path) == BEFORE and sha(registry_path) == r['registry_before_sha256']
    pdf_report_path = REPO / 'experiments/manuscript_lean_sync_20261013/verification.json'
    pdf = read(pdf_report_path)
    assert pdf['status'] == 'PASS_WSL_MANUSCRIPT_V0_3_LEAN_SYNC'
    assert pdf['lean_validation_sha256'] == sha(report)
    assert all(sha(REPO / p) == h for p, h in pdf['artifacts_sha256'].items())
    rel = str(report.relative_to(REPO))
    title = 'Lean : fondations PB générales et premières conséquences arithmétiques — 13 octobre 2026'
    brief = f'''**Les fondations PB sont compilées pour des types finis arbitraires de modes, labels, catégories et couches.** Les vrais suprema/infima EReal, la convexité, l’homogénéité, les mélanges effectifs, la descente entière terminante, les invariants, la dilation, la réplication, la réalisation des populations et le quotient des blocs sont démontrés. L’égalité des énergies de populations et étiquetées inclut +∞ et les catégories absentes. Le raccord aux potentiels centrés exige explicitement des modes/labels non vides, des charges centrées, des marges totales unitaires et horizon≥cardMode. Le minimum est atteint sous modes non vides et faisabilité non vide ; sa finitude n’est pas supposée. Comptes canoniques, somme quadratique et pentes IG sont dérivés avec leurs cas dégénérés.

**PB général complet reste ouvert.** Il faut encore assembler le retour au profil canonique et sa réalisation CP éventuelle pour tous m,T,r. Les 19 premières conséquences arithmétiques compilées établissent l’irrationalité de la valeur de degré six, le degré des corps qu’elle engendre et la séparation du vrai écart normalisé à tout rationnel fixé. Les divisibilités des corps contenant la valeur supposent explicitement son appartenance et la dimension finie ; l’appartenance depuis les cellules d’un couplage optimal, la borne uniforme de hauteur et les conséquences Presburger restent ouvertes.

Le [certificat]({rel}) couvre **289 modules et 1688 déclarations auditées, dont 271 nouveaux théorèmes**. Les 261 modules de025 sont conservés avec sources, journaux et objets certifiés ; les 28 nouveaux modules sont fraîchement recompilés. Aucun avertissement, sorry, admit ou nouvel axiome. Neuf dépendances épinglées, 34 générateurs et 433 entrées gelées ; 399 entrées antérieures et 4976 fichiers historiques protégés sont conservés. Le registre garde 262 affirmations scientifiques et atteint 29 jalons formels. Trois contributeurs internes ont construit/relu des fichiers distincts.

Le manuscrit **0.3-local** et son PDF WSL de {pdf['pages']} pages présentent la carte formelle jusqu’à026 et les obligations encore analytiques. La version0.2 est conservée. Antériorité non établie ; objectif intégral actif, tout local, sans commit ni publication.
'''
    updates = {}
    def prepend(path, text):
        old = path.read_text(); assert title not in old
        first, rest = old.split('\n', 1)
        updates[path] = first+'\n\n## '+title+'\n\n'+text+'\n'+rest.lstrip('\n')
    for name in ('README.md', 'STATE.md', 'RESEARCH_QUESTION.md'):
        prepend(REPO / name, brief)
    for path in (ROOT / 'README.md', REPO / 'manuscripts/degree_six/README.md', SESSION / 'tensor_limit_obligations.md'):
        prepend(path, brief.replace('(experiments/', '(../../experiments/'))
    prepend(REPO / 'reports/lab_status_20261012.md', brief.replace('(experiments/', '(../experiments/'))
    for path in (ROOT / 'FORMALIZATION_PLAN.md', SESSION / 'session.md'):
        updates[path] = path.read_text()+'\n## '+title+'\n\n'+brief.replace('(experiments/', '(../../experiments/')
    updates[SESSION / 'session.md'] += '\nPréférence utilisateur pour les prochains sous-agents : Sol, effort Max. La restauration du compilateur WSL et de ses ressources publiques est distincte du rejeu Lean intégralement hors ligne ; aucun manuscrit n’a été transmis à un service externe.\n'
    tracked = list(updates)+[SESSION / 'general_pb_scope_review_20261013.md',
                            SESSION / 'general_pb_extension_review_20261013.md',
                            SESSION / 'general_pb_requirements_correspondence_20261013.json',
                            SESSION / 'general_pb_next_steps.md', pdf_report_path,
                            REPO / 'manuscripts/degree_six/main_v0_3.tex',
                            REPO / 'manuscripts/degree_six/main_v0_3.pdf',
                            REPO / 'experiments/manuscript_lean_sync_20261013/compile_wsl.py']
    assert all(p.exists() for p in tracked)
    entry = {'id': 'LEAN-GENERAL-PB-FOUNDATIONS-ARITHMETIC-20261013', 'status': STATUS,
             'date': '2026-10-13', 'base_commit': r['base_commit'], 'language': 'Lean 4',
             'lean': r['lean'], 'mathlib_commit': r['dependencies']['mathlib'], 'scope': SCOPE,
             'modules': list(r['builds']), 'audited_declarations': 1688, 'new_audited_declarations': 271,
             'verification_kind': KIND, 'preserved_compiled_modules': 261, 'freshly_recompiled_modules': 28,
             'prior_validation': r['prior_validation'], 'prior_validation_sha256': r['prior_validation_sha256'],
             'allowed_logical_axioms': sorted(ALLOWED), 'new_axioms': False, 'sorry': False,
             'native_decide': False, 'remaining_obligations': REMAINING, 'novelty_established': False,
             'external_publication': False, 'verification': rel, 'verification_sha256': sha(report),
             'source_manifest': r['source_sha256'], 'elapsed_seconds': r['elapsed_seconds'],
             'general_pb_claim_fcl140_closed': False, 'full_historical_arithmetic_claims_closed': False}
    entry.update(FLAGS)
    registry = read(registry_path)
    registry['formal_verifications'].append(entry)
    registry['manuscript_drafts'].append(pdf['registry_draft'])
    registry['manuscript_outputs'].append(pdf['registry_output'])
    write(registry_path, registry)
    for p, text in updates.items():
        p.write_text(text)
    preserve(); verify_artifacts(folder, r)
    write(SESSION / 'general_pb_final_integrity.json', {
        'status': STATUS, 'verification': rel, 'verification_sha256': sha(report),
        'registry_sha256': sha(registry_path), 'goal_complete': False, 'no_commit': True,
        'source_sha256': {str(p.relative_to(REPO)): sha(p) for p in tracked}})
    print(json.dumps({'status': STATUS, 'formal_entries': 29, 'modules': 289, 'new_theorems': 271,
                      'manuscript_version': '0.3-local', 'pages': pdf['pages']}))


def check(folder=None):
    preserve(); development(); baseline_artifacts(); frozen_inputs()
    registry = read(REPO / 'reports/claims.json')
    out = {'status': 'PASS_GENERAL_PB_PREFLIGHT', 'modules': 289, 'new_theorems': 271,
           'frozen_inputs': 433, 'preserved_compiled_modules': 261, 'freshly_recompiled_modules': 28,
           'goal_complete': False, 'no_commit': True}
    if folder is None:
        assert registry == BEFORE; target = SESSION / 'general_pb_preflight.json'
    else:
        r = read(folder / 'verification.json')
        assert r['status'] == STATUS and r['verification_kind'] == KIND
        assert len(r['builds']) == 289 and r['audited_declarations'] == 1688 and r['new_audited_declarations'] == 271
        assert len(r['generation']) == 34 and len(r['dependencies']) == 9 and len(r['source_sha256']) == 433
        assert r['preserved_compiled_modules'] == 261 and r['freshly_recompiled_modules'] == 28
        assert list(r['builds']) == MODULES and r['elapsed_seconds'] < 590
        assert all(r['builds'][m]['preserved_report_sha256'] == sha(PRIOR_PATH) for m in PRIOR['builds'])
        verify_artifacts(folder, r)
        assert len(registry['claims']) == 262 and len(registry['formal_verifications']) == 29
        assert registry['formal_verifications'][:-1] == BEFORE['formal_verifications']
        assert registry['manuscript_drafts'][:-1] == BEFORE['manuscript_drafts']
        assert registry['manuscript_outputs'][:-1] == BEFORE['manuscript_outputs']
        assert all(registry[k] == v for k, v in BEFORE.items()
                   if k not in {'formal_verifications', 'manuscript_drafts', 'manuscript_outputs'})
        assert registry['formal_verifications'][-1]['verification_sha256'] == sha(folder / 'verification.json')
        integrity = read(SESSION / 'general_pb_final_integrity.json')
        assert integrity['registry_sha256'] == sha(REPO / 'reports/claims.json')
        assert all(sha(REPO / p) == h for p, h in integrity['source_sha256'].items())
        out.update(status='PASS_GENERAL_PB_EXTENSION_COMPLETION', audited_declarations=1688,
                   formal_entries=29, verification_sha256=sha(folder / 'verification.json'), elapsed_seconds=r['elapsed_seconds'])
        target = SESSION / 'general_pb_completion_checks.json'
    write(target, out); print(json.dumps(out))


if __name__ == '__main__':
    args = sys.argv[1:]
    if args == ['--replay']:
        replay()
    elif len(args) == 2 and args[0] in ('--finalize', '--complete'):
        assert re.fullmatch(r'validation_[0-9]{3}', args[1])
        (finalize if args[0] == '--finalize' else check)(SESSION / args[1])
    else:
        assert not args; check()

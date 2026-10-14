#!/usr/bin/env python3
"""Preserve G036 and replay the reviewed G037 minimizer/class lower bound."""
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
ROOT = REPO / "formal/degree_six"
GLOBAL = REPO / "experiments/lean_global_20261012"
BASE_PATH = SESSION / "baseline.json"
EXPECTED_BASELINE_SHA256 = "594aa0289047fcb50c90636dee6a13675329dbe97089ba79a9a5cd5c5351e97c"
EXPECTED_REGISTRY_SHA256 = "839299226220706b14b31afa7bca54694390623722f7c8cd1eba82cb9d34c27e"
SCOPE_PATH = SESSION / "scope.json"
MANIFEST_PATH = SESSION / "development_attempt_manifest.json"
read = lambda p: json.loads(p.read_text())
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
BASE = read(BASE_PATH)
PRIOR_PATH = REPO / BASE["previous_validation"]
PRIOR = read(PRIOR_PATH)
SCOPE = read(SCOPE_PATH)
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
VALIDATION_NAME = "validation_037"
STATUS = "PASS_LEAN_GENERAL_MINIMIZER_EXTRACTION_AND_CLASS_LOWER"
SCOPE_KEY = "general_minimizer_extraction_scope"
REQUIRED_OPEN_OBLIGATIONS = {
    "Classwise limsup/recovery and full classwise convergence, including recovery for all profiles and orientations",
    "Unconditional natural structured-seed existence for every abstract or realizable feasible IG profile; class nonemptiness and a finite-energy candidate are currently constructed from true minimizer sequences",
    "Rational density and regularization transport for general constrained feasible classes",
    "Orientation-independent canonical IG transport and all-class period/increment realization",
    "Global finite-energy upper bounds and energy limits beyond the proved seeded classwise liminf",
    "General positivity and obstructive-profile classification, periodicity and D6 consequences",
    "FCL-073 causal normal form, spectral/calendar attainment and robust operational-success identification",
    "FCL-071 historical EC.1 constants and threshold correspondence",
    "NP53.2–6 and height/Presburger/minimal-field/weighted-history obligations",
    "Full FCL-073 and FCL-075 claims and all remaining universal-class obligations",
    "External primary-literature audit and novelty assessment",
}
REQUIRED_PUBLIC_DECLARATIONS = {
    "DegreeSix.GeneralTensor.gh_integer_minimizer_compact_subsequence",
    "DegreeSix.GeneralTensor.gh_minimizer_eventual_orientation_profile",
    "DegreeSix.GeneralTensor.gh_integer_minimizer_joint_cluster",
    "DegreeSix.GeneralTensor.gh_integer_minimizer_joint_cluster_of_family",
    "DegreeSix.GeneralTensor.gh_class_seed_of_fixed_minimizer_subsequence",
    "DegreeSix.GeneralTensor.gh_integer_minimizer_class_seed_cluster",
    "DegreeSix.GeneralTensor.gh_class_seed_feasible_energy_bounded_on_ray",
    "DegreeSix.GeneralTensor.gh_ig_limit_feasible_compact",
    "DegreeSix.GeneralTensor.gh_ig_energy_minimizer_exists",
    "DegreeSix.GeneralTensor.gh_class_variational_minimum_attained",
    "DegreeSix.GeneralTensor.gh_class_variational_finite_minimum_attained",
    "DegreeSix.GeneralTensor.gh_class_variational_le_liminf",
    "DegreeSix.GeneralTensor.gh_class_variational_eventual_lower",
    "DegreeSix.GeneralTensor.gh_global_class_variational_lower",
}
PB_KEY = "lean_global_20261012_generate_general_pb_return_audit"
PB_PRIOR_PATH = GLOBAL / "validation_028/verification.json"
PB_SNAPSHOT = (GLOBAL / "validation_028/sources/experiments/lean_global_20261012/"
               "generate_general_pb_return_audit.py")
INTEGRITY_PATH = REPO / BASE["previous_final_integrity"]


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


generator = load_module("general_minimizer_extraction_generator",
                        SESSION / "generate_audit.py")
NEW_PROOFS = ["DegreeSix." + m for m in generator.PROOFS]
NEW = NEW_PROOFS + ["DegreeSix." + generator.AUDIT]
MODULES = list(PRIOR["builds"]) + NEW
NAMES = generator.names()


def axioms(log):
    items = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", log)
    items += [(n, "") for n in
              re.findall(r"'([^']+)' does not depend on any axioms", log)]
    return {n: sorted(a.strip() for a in aa.split(",") if a.strip())
            for n, aa in items}


def pb_snapshot():
    prior_pb = read(PB_PRIOR_PATH)
    source_rel = "experiments/lean_global_20261012/generate_general_pb_return_audit.py"
    expected = prior_pb["source_sha256"][source_rel]
    assert sha(PB_SNAPSHOT) == expected
    assert PRIOR["generation"][PB_KEY]["command"] == [
        "python3", "-B", str(PB_SNAPSHOT), "--check"]
    return expected


def preserve():
    assert sha(BASE_PATH) == EXPECTED_BASELINE_SHA256
    assert BASE["registry_sha256"] == EXPECTED_REGISTRY_SHA256
    assert sha(PRIOR_PATH) == BASE["previous_validation_sha256"]
    assert sha(INTEGRITY_PATH) == BASE["previous_final_integrity_sha256"]
    integrity = read(INTEGRITY_PATH)
    assert integrity["math_validation_sha256"] == sha(PRIOR_PATH)
    assert integrity["goal_status"] == "active" and integrity["goal_complete"] is False
    assert sha(SESSION / "registry_before.json") == BASE["registry_sha256"]
    assert (REPO / "reports/claims.json").read_bytes() == (
        SESSION / "registry_before.json"
    ).read_bytes()
    assert len(PRIOR["source_sha256"]) == BASE["previous_inputs"] == 735
    assert len(PRIOR["builds"]) == BASE["preserved_compiled_modules"] == 395
    assert PRIOR["audited_declarations"] == BASE["audited_declarations"] == 2538
    assert len(PRIOR["generation"]) == 43
    assert len(BASE["preserved_manuscript_artifacts"]) == 24
    assert len(BASE["preserved_manuscript_verification_artifacts"]) == 110
    for p, h in PRIOR["source_sha256"].items():
        assert sha(REPO / p) == h and sha(PRIOR_PATH.parent / "sources" / p) == h, p
    exceptions = {
        "AGENTS.md", "README.md", "STATE.md", "RESEARCH_QUESTION.md",
        "formal/degree_six/README.md", "manuscripts/degree_six/README.md",
        "reports/claims.json",
    }
    protected = {
        p: h for p, h in read(GLOBAL / "baseline_sha256.json")["files"].items()
        if p not in exceptions
    }
    assert len(protected) == 4976
    for p, h in protected.items():
        assert sha(REPO / p) == h, p
    for p, h in BASE["preserved_manuscript_artifacts"].items():
        assert sha(REPO / p) == h, p
    for p, h in BASE["preserved_manuscript_verification_artifacts"].items():
        assert sha(REPO / p) == h, p
    assert subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip() == BASE["base_commit"]
    pb_snapshot()


def prior_artifacts():
    assert len(PRIOR["builds"]) == 395
    assert PRIOR["audited_declarations"] == 2538
    found = {}
    for module, d in PRIOR["builds"].items():
        rel = module.replace(".", "/") + ".olean"
        log = PRIOR_PATH.parent / (module.replace(".", "_") + ".log")
        assert d["returncode"] == 0 and sha(log) == d["log_sha256"]
        assert "warning:" not in log.read_text() and "error:" not in log.read_text()
        assert sha(ROOT / ".lake/build/lib/lean" / rel) == d["olean_sha256"]
        assert sha(PRIOR_PATH.parent / "compiled" / rel) == d["olean_sha256"]
        found.update(axioms(log.read_text()))
    assert found == PRIOR["axiom_audit"]
    assert all(set(a) <= ALLOWED for a in found.values())


def development():
    manifest = read(MANIFEST_PATH)
    attempts = sorted(SESSION.glob("*_attempt_[0-9]*.json"))
    stems = {p.with_suffix("") for p in attempts}
    for suffix in (".lean", ".log"):
        companions = set(SESSION.glob(f"*_attempt_[0-9]*{suffix}"))
        assert companions == {p.with_suffix(suffix) for p in stems}, suffix
    expected_files = {
        str(f.relative_to(REPO))
        for p in attempts for f in (p, p.with_suffix(".lean"), p.with_suffix(".log"))
    }
    assert set(manifest["files_sha256"]) == expected_files
    counts = manifest["counts"]
    successes = sum(read(p)["returncode"] == 0 for p in attempts)
    assert counts == {
        "attempts": len(attempts),
        "successes": successes,
        "failed_or_timed_out_attempts": len(attempts) - successes,
        "files": len(expected_files),
    }
    expected_modules = set(NEW)
    latest = {}
    for p in attempts:
        d = read(p)
        source = p.with_suffix(".lean")
        log = p.with_suffix(".log")
        assert sha(source) == d["source_sha256"], p.name
        assert sha(log) == d["log_sha256"], p.name
        assert d.get("source_unchanged_during_compilation") is True, p.name
        assert d["timeout_seconds"] == 540 and d["elapsed_seconds"] < 550, p.name
        assert d["module"] in expected_modules, (p.name, d.get("module"))
        assert (REPO / d["source_snapshot"]).resolve() == source.resolve(), p.name
    for p, h in manifest["files_sha256"].items():
        assert sha(REPO / p) == h, p
    for p in attempts:
        d = read(p)
        if d["module"] in expected_modules and d["returncode"] == 0:
            module_path = ROOT / (d["module"].replace(".", "/") + ".lean")
            if sha(module_path) == d["source_sha256"]:
                latest[d["module"]] = (p, d)
    assert set(latest) == expected_modules, sorted(expected_modules - set(latest))
    for module, (p, d) in latest.items():
        log = p.with_suffix(".log").read_text()
        assert d["source_unchanged_during_compilation"] is True
        assert d["returncode"] == 0
        assert "warning:" not in log and "error:" not in log, module
    assert manifest["status"] == "ALL_LOCAL_ATTEMPTS_ARCHIVED_SOURCE_UNCHANGED"
    return manifest


def inputs():
    paths = {REPO / p for p in PRIOR["source_sha256"]}
    paths.update(ROOT / (m.replace(".", "/") + ".lean") for m in NEW)
    paths.update(SESSION.glob("*.py"))
    paths.update([
        PRIOR_PATH, BASE_PATH, SESSION / "registry_before.json", SCOPE_PATH,
        MANIFEST_PATH, PB_PRIOR_PATH, PB_SNAPSHOT, INTEGRITY_PATH,
    ])
    paths.update(REPO / p for p in BASE["preserved_manuscript_artifacts"])
    paths.update(REPO / p for p in BASE["preserved_manuscript_verification_artifacts"])
    scope = read(SCOPE_PATH)
    assert scope["status"] == "MINIMIZER_EXTRACTION_AND_CLASS_VARIATIONAL_LOWER"
    assert scope["proof_modules"] == list(generator.PROOFS)
    assert set(scope["required_public_declarations"]) == REQUIRED_PUBLIC_DECLARATIONS
    assert REQUIRED_PUBLIC_DECLARATIONS <= set(NAMES)
    assert scope["fcl073_full_claim_closed"] is False
    assert scope["fcl075_full_claim_closed"] is False
    assert scope["goal_complete"] is False
    assert REQUIRED_OPEN_OBLIGATIONS <= set(scope["remaining_obligations"])
    assert scope["global_D_chosen_before_residue_quantifiers"] is True
    assert scope["all_positive_period_residue_classes_have_finite_attained_seeded_minimum"] is True
    assert scope["class_minimum_attained"] is True
    assert scope["class_minimum_finite"] is True
    assert scope["class_minimum_nonnegative"] is True
    assert scope["class_minimum_bounded_by_a_finite_real"] is True
    assert scope["class_liminf_for_every_divergent_sequence_eventually_in_class"] is True
    assert scope["actual_seed_required"] is True
    assert scope["seed_need_not_be_minimizer"] is True
    assert scope["all_abstract_profiles_seeded"] is False
    assert scope["classwise_limsup_recovery"] is False
    assert scope["full_classwise_limit"] is False
    assert scope["true_minimizer_extraction"] is True
    assert scope["novelty_established"] is False
    assert scope["new_primary_literature_audit"] is False
    assert scope["external_publication"] is False
    assert scope["baseline"]["previous_inputs_preserved"] == 735
    assert scope["baseline"]["previous_compiled_modules_preserved"] == 395
    assert scope["baseline"]["manuscript_artifacts_preserved"] == 24
    assert scope["baseline"]["manuscript_verification_artifacts_preserved"] == 110
    assert scope["baseline"]["prior_generator_count"] == 43
    for p, h in scope["reviewed_source_sha256"].items():
        assert sha(REPO / p) == h, p
        paths.add(REPO / p)
    sources = list((ROOT / "DegreeSix").glob("*.lean")) + [ROOT / "DegreeSix.lean"]
    assert {str(p.relative_to(ROOT)) for p in sources} == {
        m.replace(".", "/") + ".lean" for m in MODULES
    }
    for p in sources:
        source = p.read_text()
        assert "set_option autoImplicit false" in source, p
        clean = re.sub(r"/-.*?-/|--[^\n]*", "", source, flags=re.S)
        assert not re.search(
            r"\b(sorry|admit|axiom|native_decide|unsafe)\b", clean), p
    return {str(p.relative_to(REPO)): sha(p) for p in sorted(paths)}


def artifacts(folder, report):
    for p, h in report["source_sha256"].items():
        assert sha(REPO / p) == h and sha(folder / "sources" / p) == h, p
    for module, d in report["builds"].items():
        rel = module.replace(".", "/") + ".olean"
        assert d["returncode"] == 0
        assert sha(ROOT / ".lake/build/lib/lean" / rel) == d["olean_sha256"]
        assert sha(folder / "compiled" / rel) == d["olean_sha256"]
        log = folder / (module.replace(".", "_") + ".log")
        assert sha(log) == d["log_sha256"]
        assert "warning:" not in log.read_text() and "error:" not in log.read_text()
    for name, d in report["generation"].items():
        assert d["returncode"] == 0
        assert sha(folder / (name + ".log")) == d["log_sha256"]


def replay():
    preserve()
    prior_artifacts()
    development()
    start = time.monotonic()
    frozen = inputs()
    env = os.environ.copy()
    env["PATH"] = str(ROOT / ".tools/lean-4.34.1-linux/bin") + ":" + env["PATH"]
    env["LEAN_NUM_THREADS"] = "2"
    lean = subprocess.check_output(
        ["lean", "--version"], cwd=ROOT, env=env, text=True).strip()
    assert lean == PRIOR["lean"]
    deps = {}
    for pkg in read(ROOT / "lake-manifest.json")["packages"]:
        commit = subprocess.check_output(
            ["git", "-C", str(ROOT / ".lake/packages" / pkg["name"]),
             "rev-parse", "HEAD"], text=True).strip()
        assert commit == pkg["rev"]
        deps[pkg["name"]] = commit
    assert deps == PRIOR["dependencies"] and len(deps) == 9
    ids = [
        int(p.name.split("_")[1])
        for p in GLOBAL.glob("validation_[0-9][0-9][0-9]")
    ]
    assert max(ids) == 36
    folder = GLOBAL / VALIDATION_NAME
    folder.mkdir()
    for p, h in frozen.items():
        dest = folder / "sources" / p
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO / p, dest)
        assert sha(dest) == h
    runner = load_module("followthrough_runner", ROOT / "verify.py")
    commands = {name: list(d["command"]) for name, d in PRIOR["generation"].items()}
    assert len(commands) == 43 and PB_KEY in commands
    commands[PB_KEY] = ["python3", "-B", str(PB_SNAPSHOT), "--check"]
    commands["general_minimizer_extraction_generate_audit"] = [
        "python3", "-B", str(SESSION / "generate_audit.py"), "--check"
    ]
    assert len(commands) == 44
    generation = {
        name: runner.run(cmd, env, folder, name)
        for name, cmd in commands.items()
    }
    builds = {}
    for module, d in PRIOR["builds"].items():
        rel = module.replace(".", "/") + ".olean"
        shutil.copyfile(
            PRIOR_PATH.parent / (module.replace(".", "_") + ".log"),
            folder / (module.replace(".", "_") + ".log"))
        old_olean = PRIOR_PATH.parent / "compiled" / rel
        new_olean = folder / "compiled" / rel
        new_olean.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(old_olean, new_olean)
        assert sha(new_olean) == d["olean_sha256"], module
        builds[module] = dict(
            d, preserved_from=str(PRIOR_PATH.relative_to(REPO)),
            preserved_report_sha256=sha(PRIOR_PATH))
    print("PASS: 395 G036 modules and 735 prior inputs preserved", flush=True)
    fresh_start = time.monotonic()
    for module in NEW:
        source = ROOT / (module.replace(".", "/") + ".lean")
        output = ROOT / ".lake/build/lib/lean" / (
            module.replace(".", "/") + ".olean")
        d = runner.run(
            ["lake", "env", "lean", "-j2", "-T4000000",
             "-o", str(output), str(source)],
            env, folder, module.replace(".", "_"))
        d["olean_sha256"] = sha(output)
        log = (folder / (module.replace(".", "_") + ".log")).read_text()
        assert "warning:" not in log and "error:" not in log, module
        builds[module] = d
        print(f"PASS FRESH {module}: {d['elapsed_seconds']:.3f}s", flush=True)
    fresh_seconds = time.monotonic() - fresh_start
    found = {}
    for module, d in builds.items():
        rel = module.replace(".", "/") + ".olean"
        target = folder / "compiled" / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / ".lake/build/lib/lean" / rel, target)
        found.update(axioms(
            (folder / (module.replace(".", "_") + ".log")).read_text()))
    assert set(found) == set(PRIOR["axiom_audit"]) | set(NAMES)
    assert all(set(a) <= ALLOWED for a in found.values())
    preserve()
    prior_artifacts()
    development()
    assert frozen == inputs()
    elapsed = time.monotonic() - start
    assert elapsed < 590
    scope = read(SCOPE_PATH)
    report = dict(PRIOR)
    report.update(
        status=STATUS,
        source_sha256=frozen,
        generation=generation,
        builds=builds,
        axiom_audit=found,
        audited_declarations=len(found),
        new_audited_declarations=len(NAMES),
        registry_before_sha256=sha(SESSION / "registry_before.json"),
        prior_validation=str(PRIOR_PATH.relative_to(REPO)),
        prior_validation_sha256=sha(PRIOR_PATH),
        preserved_compiled_modules=395,
        previous_milestone_inputs_preserved=735,
        preserved_manuscript_artifacts=24,
        preserved_manuscript_verification_artifacts=110,
        previous_final_integrity=str(INTEGRITY_PATH.relative_to(REPO)),
        previous_final_integrity_sha256=sha(INTEGRITY_PATH),
        freshly_recompiled_modules=len(NEW),
        elapsed_seconds=elapsed,
        replay_batches=[{"modules": len(NEW), "elapsed_seconds": fresh_seconds}],
        preserved_baseline_replay_batches=PRIOR["replay_batches"],
        verification_kind="PRESERVED_G036_AND_FRESH_MINIMIZER_EXTRACTION_CLASS_LOWER_REPLAY",
        old_dynamic_generator_checked_against_frozen_snapshot=str(
            PB_SNAPSHOT.relative_to(REPO)),
        old_dynamic_generator_sha256=sha(PB_SNAPSHOT),
        general_minimizer_extraction_scope=scope,
        remaining_obligations=scope["remaining_obligations"],
        full_historical_arithmetic_claims_closed=False,
        goal_complete=False,
        manuscript_versions_0_2_through_0_13_preserved=True,
        maximum_simultaneous_lean_processes=1,
        lean_threads=2,
        development_attempts=development()["counts"],
    )
    artifacts(folder, report)
    write(folder / "verification.json", report)
    print(json.dumps({
        "status": STATUS,
        "folder": folder.name,
        "modules": len(builds),
        "new_theorems": len(NAMES),
        "audited_declarations": len(found),
        "elapsed_seconds": elapsed,
        "sha256": sha(folder / "verification.json"),
    }))


def check(folder):
    preserve()
    prior_artifacts()
    manifest = development()
    report = read(folder / "verification.json")
    assert report["status"] == STATUS and report["goal_complete"] is False
    assert report["prior_validation_sha256"] == sha(PRIOR_PATH)
    assert report["previous_final_integrity"] == str(INTEGRITY_PATH.relative_to(REPO))
    assert report["previous_final_integrity_sha256"] == sha(INTEGRITY_PATH)
    assert report["source_sha256"] == inputs()
    scope = read(SCOPE_PATH)
    assert report[SCOPE_KEY] == scope
    assert report["remaining_obligations"] == scope["remaining_obligations"]
    assert set(report["builds"]) == set(MODULES)
    assert set(report["axiom_audit"]) == set(PRIOR["axiom_audit"]) | set(NAMES)
    assert all(set(a) <= ALLOWED for a in report["axiom_audit"].values())
    assert report["audited_declarations"] == 2538 + len(NAMES) == 2576
    assert report["new_audited_declarations"] == len(NAMES)
    assert len(generator.PROOFS) == 14 and len(NAMES) == 38
    assert report["freshly_recompiled_modules"] == len(NEW)
    assert report["freshly_recompiled_modules"] == 15
    assert report["preserved_compiled_modules"] == 395
    assert report["previous_milestone_inputs_preserved"] == 735
    assert report["preserved_manuscript_artifacts"] == 24
    assert report["preserved_manuscript_verification_artifacts"] == 110
    assert report["registry_before_sha256"] == BASE["registry_sha256"]
    assert report["dependencies"] == PRIOR["dependencies"]
    assert report["lean"] == PRIOR["lean"]
    assert report["development_attempts"] == manifest["counts"]
    assert report["old_dynamic_generator_checked_against_frozen_snapshot"] == str(
        PB_SNAPSHOT.relative_to(REPO))
    assert report["old_dynamic_generator_sha256"] == sha(PB_SNAPSHOT)
    assert report["generation"][PB_KEY]["command"] == [
        "python3", "-B", str(PB_SNAPSHOT), "--check"]
    assert set(report["generation"]) == (
        set(PRIOR["generation"]) | {"general_minimizer_extraction_generate_audit"})
    assert len(report["generation"]) == 44
    for name, d in PRIOR["generation"].items():
        if name != PB_KEY:
            assert report["generation"][name]["command"] == d["command"]
    assert report["generation"]["general_minimizer_extraction_generate_audit"]["command"] == [
        "python3", "-B", str(SESSION / "generate_audit.py"), "--check"]
    found = {}
    for module in MODULES:
        found.update(axioms(
            (folder / (module.replace(".", "_") + ".log")).read_text()))
    assert found == report["axiom_audit"]
    assert sum(batch["modules"] for batch in report["replay_batches"]) == len(NEW)
    assert report["manuscript_versions_0_2_through_0_13_preserved"] is True
    assert report["verification_kind"] == "PRESERVED_G036_AND_FRESH_MINIMIZER_EXTRACTION_CLASS_LOWER_REPLAY"
    artifacts(folder, report)
    print(json.dumps({
        "status": STATUS,
        "folder": folder.name,
        "modules": len(MODULES),
        "audited_declarations": report["audited_declarations"],
        "verification_sha256": sha(folder / "verification.json"),
    }))


if __name__ == "__main__":
    if sys.argv[1:] == ["--replay"]:
        replay()
    else:
        assert len(sys.argv) == 3 and sys.argv[1] == "--check"
        assert sys.argv[2] == VALIDATION_NAME
        check(GLOBAL / sys.argv[2])


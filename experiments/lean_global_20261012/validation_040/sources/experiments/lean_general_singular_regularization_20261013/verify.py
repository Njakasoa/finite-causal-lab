#!/usr/bin/env python3
"""Preserve G037 and replay G038 singular regularization/orientation proofs."""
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
EXPECTED_BASELINE_SHA256 = "6798de8bd836ed9c9e3e4b5019a55879b7fae5a721236b4cca199295bcc36887"
EXPECTED_REGISTRY_SHA256 = "0d076bb99508de0492512a3d4792fff12bc19f126462adb79d51c90b7e6fc4a1"
SCOPE_PATH = SESSION / "scope.json"
MANIFEST_PATH = SESSION / "development_attempt_manifest.json"
read = lambda path: json.loads(path.read_text())
write = lambda path, data: path.write_text(
    json.dumps(data, ensure_ascii=False, indent=2) + "\n"
)
sha = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
BASE = read(BASE_PATH)
PRIOR_PATH = REPO / BASE["previous_validation"]
PRIOR = read(PRIOR_PATH)
SCOPE = read(SCOPE_PATH)
INTEGRITY_PATH = REPO / BASE["previous_final_integrity"]
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
VALIDATION_NAME = "validation_038"
STATUS = "PASS_LEAN_GENERAL_SINGULAR_REGULARIZATION_AND_ORIENTED_RECOVERY"
SCOPE_KEY = "general_singular_regularization_scope"
REQUIRED_OPEN_OBLIGATIONS = {
    "Full IG limsup/recovery and equality or convergence of the complete integer minimum sequence",
    "Exact rational density of feasible IG targets and recovery for arbitrary, possibly irrational, targets; continuous EReal energy regularization by convex mixtures is already proved but does not provide this density or recovery",
    "A general full-kernel criterion for finite IG energy; the exceptional disconnected example shows that coarse-kernel orthogonality alone need not imply finiteness",
    "Characterize which structurally seeded profiles are actually optimal and establish the asymptotic values of the true integer minimum",
    "A finite norm upper bound sufficient to recover the finite variational minimum of a seeded class, including irrational optimizers via rational approximation; this is not universal finiteness of energy for every feasible B and profile",
    "General positivity and obstructive-profile classification, periodicity and D6 consequences",
    "FCL-073 causal normal form, spectral/calendar attainment and robust operational-success identification",
    "FCL-071 historical EC.1 constants and threshold correspondence",
    "NP53.2–6 and height/Presburger/minimal-field/weighted-history obligations",
    "Full FCL-073 and FCL-075 claims and all remaining universal-class obligations",
    "External primary-literature audit and novelty assessment",
}
REQUIRED_PUBLIC_DECLARATIONS = {
    "DegreeSix.GeneralTensor.gh_ig_limit_feasible_mix",
    "DegreeSix.GeneralTensor.ig_mix_tensor_tendsto",
    "DegreeSix.GeneralTensor.ig_energy_mix_bound",
    "DegreeSix.GeneralTensor.ig_objective_quadratic_domination",
    "DegreeSix.GeneralTensor.ig_energy_quadratic_domination_bound",
    "DegreeSix.GeneralTensor.ig_energy_mix_tendsto_finite",
    "DegreeSix.GeneralTensor.ig_energy_mix_tendsto_top",
    "DegreeSix.GeneralTensor.ig_energy_mix_tendsto",
    "DegreeSix.GeneralTensor.gh_ig_feasible_regularization",
    "DegreeSix.GeneralTensor.ExceptionalKernel.exceptional_finiteness_counterexample",
    "DegreeSix.GeneralTensor.ExceptionalKernel.canonical_exceptional_kernel_witness",
    "DegreeSix.GeneralTensor.gh_ig_limit_feasible_permute_iff",
    "DegreeSix.GeneralTensor.ig_profile_energy_permute",
    "DegreeSix.GeneralTensor.gh_class_seed_profile_permute_iff",
    "DegreeSix.GeneralTensor.exists_canonical_orientation",
    "DegreeSix.GeneralTensor.ig_oriented_canonical_increment_exists",
    "DegreeSix.GeneralTensor.ig_high_set_exists",
    "DegreeSix.GeneralTensor.ig_oriented_rational_recovery_class",
    "DegreeSix.GeneralTensor.ig_uniform_oriented_rational_recovery",
}
PB_KEY = "lean_global_20261012_generate_general_pb_return_audit"
PB_PRIOR_PATH = GLOBAL / "validation_028/verification.json"
PB_SNAPSHOT = (
    GLOBAL / "validation_028/sources/experiments/lean_global_20261012/"
    "generate_general_pb_return_audit.py"
)


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


generator = load_module(
    "general_singular_regularization_generator", SESSION / "generate_audit.py"
)
NEW_PROOFS = ["DegreeSix." + module for module in generator.PROOFS]
NEW = NEW_PROOFS + ["DegreeSix." + generator.AUDIT]
MODULES = list(PRIOR["builds"]) + NEW
NAMES = generator.names()
assert len(generator.PROOFS) == 10
assert len(NAMES) == 105, len(NAMES)
assert len(MODULES) == 421


def axioms(log):
    items = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", log)
    items += [(name, "") for name in
              re.findall(r"'([^']+)' does not depend on any axioms", log)]
    return {
        name: sorted(axiom.strip() for axiom in used.split(",") if axiom.strip())
        for name, used in items
    }


def pb_snapshot():
    prior_pb = read(PB_PRIOR_PATH)
    source_rel = (
        "experiments/lean_global_20261012/generate_general_pb_return_audit.py"
    )
    expected = prior_pb["source_sha256"][source_rel]
    assert sha(PB_SNAPSHOT) == expected
    assert PRIOR["generation"][PB_KEY]["command"] == [
        "python3", "-B", str(PB_SNAPSHOT), "--check"
    ]
    return expected


def preserve():
    assert sha(BASE_PATH) == EXPECTED_BASELINE_SHA256
    assert BASE["registry_sha256"] == EXPECTED_REGISTRY_SHA256
    assert sha(PRIOR_PATH) == BASE["previous_validation_sha256"]
    assert sha(INTEGRITY_PATH) == BASE["previous_final_integrity_sha256"]
    assert sha(INTEGRITY_PATH) == BASE["scratch_final_integrity_sha256"]
    integrity = read(INTEGRITY_PATH)
    assert integrity["math_validation_sha256"] == sha(PRIOR_PATH)
    assert integrity["goal_status"] == "active" and integrity["goal_complete"] is False
    assert integrity["frozen_G037_inputs_preserved"] == 905
    assert integrity["global_compiled_modules_preserved"] == 410
    assert integrity["global_audited_declarations"] == 2576
    assert integrity["local_scratch_included_in_global_G037"] is False
    assert integrity["fcl073_full_claim_closed"] is False
    assert integrity["fcl075_full_claim_closed"] is False
    assert sha(SESSION / "registry_before.json") == BASE["registry_sha256"]
    assert (REPO / "reports/claims.json").read_bytes() == (
        SESSION / "registry_before.json"
    ).read_bytes()
    assert len(PRIOR["source_sha256"]) == BASE["previous_inputs"] == 905
    assert len(PRIOR["builds"]) == BASE["preserved_compiled_modules"] == 410
    assert PRIOR["audited_declarations"] == BASE["audited_declarations"] == 2576
    assert len(PRIOR["generation"]) == BASE["prior_generators"] == 44
    assert len(BASE["preserved_manuscript_artifacts"]) == 26
    assert len(BASE["preserved_manuscript_verification_artifacts"]) == 128
    assert len(BASE["preserved_scratch_artifacts"]) == 63
    assert integrity["artifacts_sha256"] == BASE["preserved_scratch_artifacts"]
    for path, digest in PRIOR["source_sha256"].items():
        assert sha(REPO / path) == digest and sha(
            PRIOR_PATH.parent / "sources" / path
        ) == digest, path
    exceptions = {
        "AGENTS.md", "README.md", "STATE.md", "RESEARCH_QUESTION.md",
        "formal/degree_six/README.md", "manuscripts/degree_six/README.md",
        "reports/claims.json",
    }
    protected = {
        path: digest
        for path, digest in read(GLOBAL / "baseline_sha256.json")["files"].items()
        if path not in exceptions
    }
    assert len(protected) == 4976
    for path, digest in protected.items():
        assert sha(REPO / path) == digest, path
    for path, digest in BASE["preserved_manuscript_artifacts"].items():
        assert sha(REPO / path) == digest, path
    for path, digest in BASE["preserved_manuscript_verification_artifacts"].items():
        assert sha(REPO / path) == digest, path
    for path, digest in BASE["preserved_scratch_artifacts"].items():
        assert sha(REPO / path) == digest, path
    assert subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=REPO, text=True
    ).strip() == BASE["base_commit"]
    pb_snapshot()


def prior_artifacts():
    assert len(PRIOR["builds"]) == 410
    assert PRIOR["audited_declarations"] == 2576
    found = {}
    for module, data in PRIOR["builds"].items():
        rel = module.replace(".", "/") + ".olean"
        log = PRIOR_PATH.parent / (module.replace(".", "_") + ".log")
        assert data["returncode"] == 0 and sha(log) == data["log_sha256"]
        assert "warning:" not in log.read_text() and "error:" not in log.read_text()
        assert sha(ROOT / ".lake/build/lib/lean" / rel) == data["olean_sha256"]
        assert sha(PRIOR_PATH.parent / "compiled" / rel) == data["olean_sha256"]
        found.update(axioms(log.read_text()))
    assert found == PRIOR["axiom_audit"]
    assert all(set(used) <= ALLOWED for used in found.values())


def development():
    manifest = read(MANIFEST_PATH)
    attempts = sorted(SESSION.glob("*_attempt_[0-9]*.json"))
    stems = {path.with_suffix("") for path in attempts}
    for suffix in (".lean", ".log"):
        companions = set(SESSION.glob(f"*_attempt_[0-9]*{suffix}"))
        assert companions == {path.with_suffix(suffix) for path in stems}, suffix
    expected_files = {
        str(file.relative_to(REPO))
        for path in attempts
        for file in (path, path.with_suffix(".lean"), path.with_suffix(".log"))
    }
    assert set(manifest["files_sha256"]) == expected_files
    counts = manifest["counts"]
    successes = sum(read(path)["returncode"] == 0 for path in attempts)
    assert counts == {
        "attempts": len(attempts),
        "successes": successes,
        "failed_or_timed_out_attempts": len(attempts) - successes,
        "files": len(expected_files),
    }
    expected_modules = set(NEW)
    latest = {}
    for path in attempts:
        data = read(path)
        source = path.with_suffix(".lean")
        log = path.with_suffix(".log")
        assert sha(source) == data["source_sha256"], path.name
        assert sha(log) == data["log_sha256"], path.name
        assert data.get("source_unchanged_during_compilation") is True, path.name
        assert data["timeout_seconds"] == 540 and data["elapsed_seconds"] < 550
        assert data["module"] in expected_modules, (path.name, data.get("module"))
        assert (REPO / data["source_snapshot"]).resolve() == source.resolve()
    for path, digest in manifest["files_sha256"].items():
        assert sha(REPO / path) == digest, path
    for path in attempts:
        data = read(path)
        if data["module"] in expected_modules and data["returncode"] == 0:
            active = ROOT / (data["module"].replace(".", "/") + ".lean")
            if sha(active) == data["source_sha256"]:
                latest[data["module"]] = (path, data)
    assert set(latest) == expected_modules, sorted(expected_modules - set(latest))
    for module, (path, data) in latest.items():
        log = path.with_suffix(".log").read_text()
        assert data["source_unchanged_during_compilation"] is True
        assert data["returncode"] == 0
        assert "warning:" not in log and "error:" not in log, module
    assert manifest["status"] == "ALL_LOCAL_ATTEMPTS_ARCHIVED_SOURCE_UNCHANGED"
    return manifest


def inputs():
    paths = {REPO / path for path in PRIOR["source_sha256"]}
    paths.update(ROOT / (module.replace(".", "/") + ".lean") for module in NEW)
    paths.update(SESSION.glob("*.py"))
    paths.update([
        PRIOR_PATH, BASE_PATH, SESSION / "registry_before.json", SCOPE_PATH,
        MANIFEST_PATH, PB_PRIOR_PATH, PB_SNAPSHOT, INTEGRITY_PATH,
    ])
    paths.update(REPO / path for path in BASE["preserved_manuscript_artifacts"])
    paths.update(
        REPO / path for path in BASE["preserved_manuscript_verification_artifacts"]
    )
    paths.update(REPO / path for path in BASE["preserved_scratch_artifacts"])
    manifest = read(MANIFEST_PATH)
    paths.update(REPO / path for path in manifest["files_sha256"])
    scope = read(SCOPE_PATH)
    assert scope["status"] == STATUS
    assert scope["proof_modules"] == list(generator.PROOFS)
    assert set(scope["required_public_declarations"]) == REQUIRED_PUBLIC_DECLARATIONS
    assert set(scope["required_public_declarations"]) <= set(NAMES)
    assert scope["fcl073_full_claim_closed"] is False
    assert scope["fcl075_full_claim_closed"] is False
    assert scope["goal_complete"] is False
    assert REQUIRED_OPEN_OBLIGATIONS <= set(scope["remaining_obligations"])
    for key in (
        "extended_energy_mixture_converges_at_all_ereal_values",
        "finite_energy_mixture_converges_to_same_value",
        "infinite_energy_mixture_converges_to_top",
        "same_fiber_feasibility_eventual",
        "quadratic_domination_requires_explicit_real_bound",
        "exceptional_counterexample_exact_seed_q16",
        "orientation_permutation_covariance",
        "canonical_high_set_constructed_from_r",
        "orientation_independent_positive_period",
        "period_chosen_before_q0_orientation_seed_target",
        "oriented_increment_constructed_for_each_orientation",
        "oriented_recovery_requires_existing_natural_seed",
        "rational_feasible_target_recovery",
        "cellwise_target_convergence",
        "uniform_cell_offset_over_ray_and_cells",
        "whole_eventual_residue_class_covered",
    ):
        assert scope[key] is True, key
    for key in (
        "exceptional_seed_minimizer_claim",
        "all_abstract_profiles_seeded",
        "full_ig_limsup_or_limit",
        "full_ig_recovery",
        "exceptional_mixture_is_coercive",
        "fcl073_full_claim_closed",
        "fcl075_full_claim_closed",
        "goal_complete",
        "novelty_established",
        "new_primary_literature_audit",
        "rational_density_proved",
        "irrational_target_recovery_proved",
        "structural_seed_is_actual_energy_minimizer_proved",
        "external_publication",
    ):
        assert scope[key] is False, key
    assert scope["baseline"]["previous_inputs_preserved"] == 905
    assert scope["baseline"]["previous_compiled_modules_preserved"] == 410
    assert scope["baseline"]["manuscript_artifacts_preserved"] == 26
    assert scope["baseline"]["manuscript_verification_artifacts_preserved"] == 128
    assert scope["baseline"]["scratch_artifacts_preserved"] == 63
    assert scope["baseline"]["prior_generator_count"] == 44
    for path, digest in scope["reviewed_source_sha256"].items():
        assert sha(REPO / path) == digest, path
        paths.add(REPO / path)
    sources = list((ROOT / "DegreeSix").glob("*.lean")) + [ROOT / "DegreeSix.lean"]
    assert {str(path.relative_to(ROOT)) for path in sources} == {
        module.replace(".", "/") + ".lean" for module in MODULES
    }
    for path in sources:
        source = path.read_text()
        assert "set_option autoImplicit false" in source, path
        clean = re.sub(r"/-.*?-/|--[^\n]*", "", source, flags=re.S)
        assert not re.search(
            r"\b(sorry|admit|axiom|native_decide|unsafe)\b", clean
        ), path
    return {
        str(path.relative_to(REPO)): sha(path)
        for path in sorted(paths)
    }


def artifacts(folder, report):
    for path, digest in report["source_sha256"].items():
        assert sha(REPO / path) == digest and sha(folder / "sources" / path) == digest, path
    for module, data in report["builds"].items():
        rel = module.replace(".", "/") + ".olean"
        assert data["returncode"] == 0
        assert sha(ROOT / ".lake/build/lib/lean" / rel) == data["olean_sha256"]
        assert sha(folder / "compiled" / rel) == data["olean_sha256"]
        log = folder / (module.replace(".", "_") + ".log")
        assert sha(log) == data["log_sha256"]
        assert "warning:" not in log.read_text() and "error:" not in log.read_text()
    for name, data in report["generation"].items():
        assert data["returncode"] == 0
        assert sha(folder / (name + ".log")) == data["log_sha256"]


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
        ["lean", "--version"], cwd=ROOT, env=env, text=True
    ).strip()
    assert lean == PRIOR["lean"]
    dependencies = {}
    for package in read(ROOT / "lake-manifest.json")["packages"]:
        commit = subprocess.check_output(
            ["git", "-C", str(ROOT / ".lake/packages" / package["name"]),
             "rev-parse", "HEAD"],
            text=True,
        ).strip()
        assert commit == package["rev"]
        dependencies[package["name"]] = commit
    assert dependencies == PRIOR["dependencies"] and len(dependencies) == 9
    ids = [
        int(path.name.split("_")[1])
        for path in GLOBAL.glob("validation_[0-9][0-9][0-9]")
    ]
    assert max(ids) == 37
    folder = GLOBAL / VALIDATION_NAME
    folder.mkdir()
    for path, digest in frozen.items():
        dest = folder / "sources" / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO / path, dest)
        assert sha(dest) == digest

    runner = load_module("followthrough_runner", ROOT / "verify.py")
    commands = {
        name: list(data["command"])
        for name, data in PRIOR["generation"].items()
    }
    assert len(commands) == 44 and PB_KEY in commands
    commands[PB_KEY] = ["python3", "-B", str(PB_SNAPSHOT), "--check"]
    audit_key = "general_singular_regularization_generate_audit"
    commands[audit_key] = [
        "python3", "-B", str(SESSION / "generate_audit.py"), "--check"
    ]
    assert len(commands) == 45
    generation = {
        name: runner.run(command, env, folder, name)
        for name, command in commands.items()
    }

    builds = {}
    for module, data in PRIOR["builds"].items():
        rel = module.replace(".", "/") + ".olean"
        shutil.copyfile(
            PRIOR_PATH.parent / (module.replace(".", "_") + ".log"),
            folder / (module.replace(".", "_") + ".log"),
        )
        old_olean = PRIOR_PATH.parent / "compiled" / rel
        new_olean = folder / "compiled" / rel
        new_olean.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(old_olean, new_olean)
        assert sha(new_olean) == data["olean_sha256"], module
        builds[module] = dict(
            data,
            preserved_from=str(PRIOR_PATH.relative_to(REPO)),
            preserved_report_sha256=sha(PRIOR_PATH),
        )
    print("PASS: 410 G037 modules and 905 prior inputs preserved", flush=True)

    fresh_start = time.monotonic()
    for module in NEW:
        source = ROOT / (module.replace(".", "/") + ".lean")
        output = ROOT / ".lake/build/lib/lean" / (module.replace(".", "/") + ".olean")
        data = runner.run(
            ["lake", "env", "lean", "-j2", "-T4000000",
             "-o", str(output), str(source)],
            env, folder, module.replace(".", "_"),
        )
        data["olean_sha256"] = sha(output)
        log = (folder / (module.replace(".", "_") + ".log")).read_text()
        assert "warning:" not in log and "error:" not in log, module
        builds[module] = data
        print(f"PASS FRESH {module}: {data['elapsed_seconds']:.3f}s", flush=True)
    fresh_seconds = time.monotonic() - fresh_start

    found = {}
    for module, data in builds.items():
        rel = module.replace(".", "/") + ".olean"
        target = folder / "compiled" / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / ".lake/build/lib/lean" / rel, target)
        found.update(axioms(
            (folder / (module.replace(".", "_") + ".log")).read_text()
        ))
    assert set(found) == set(PRIOR["axiom_audit"]) | set(NAMES)
    assert all(set(used) <= ALLOWED for used in found.values())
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
        preserved_compiled_modules=410,
        previous_milestone_inputs_preserved=905,
        preserved_manuscript_artifacts=26,
        preserved_manuscript_verification_artifacts=128,
        preserved_scratch_artifacts=63,
        previous_final_integrity=str(INTEGRITY_PATH.relative_to(REPO)),
        previous_final_integrity_sha256=sha(INTEGRITY_PATH),
        scratch_final_integrity_sha256=sha(INTEGRITY_PATH),
        new_proof_modules=len(generator.PROOFS),
        freshly_recompiled_modules=len(NEW),
        elapsed_seconds=elapsed,
        replay_batches=[{"modules": len(NEW), "elapsed_seconds": fresh_seconds}],
        preserved_baseline_replay_batches=PRIOR["replay_batches"],
        verification_kind=(
            "PRESERVED_G037_AND_FRESH_SINGULAR_REGULARIZATION_ORIENTATION_REPLAY"
        ),
        old_dynamic_generator_checked_against_frozen_snapshot=str(
            PB_SNAPSHOT.relative_to(REPO)
        ),
        old_dynamic_generator_sha256=sha(PB_SNAPSHOT),
        general_singular_regularization_scope=scope,
        remaining_obligations=scope["remaining_obligations"],
        full_historical_arithmetic_claims_closed=False,
        goal_complete=False,
        manuscript_versions_0_2_through_0_14_preserved=True,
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
        "new_proof_modules": len(generator.PROOFS),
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
    scope = read(SCOPE_PATH)
    assert report["status"] == STATUS and report["goal_complete"] is False
    assert report["prior_validation_sha256"] == sha(PRIOR_PATH)
    assert report["previous_final_integrity"] == str(INTEGRITY_PATH.relative_to(REPO))
    assert report["previous_final_integrity_sha256"] == sha(INTEGRITY_PATH)
    assert report["scratch_final_integrity_sha256"] == BASE["scratch_final_integrity_sha256"]
    assert report["source_sha256"] == inputs()
    assert report[SCOPE_KEY] == scope
    assert report["remaining_obligations"] == scope["remaining_obligations"]
    assert set(report["builds"]) == set(MODULES)
    assert set(report["axiom_audit"]) == set(PRIOR["axiom_audit"]) | set(NAMES)
    assert all(set(used) <= ALLOWED for used in report["axiom_audit"].values())
    assert report["audited_declarations"] == 2576 + len(NAMES)
    assert report["audited_declarations"] == 2681
    assert report["new_audited_declarations"] == len(NAMES)
    assert report["new_audited_declarations"] == 105
    assert len(generator.PROOFS) == 10
    assert report["new_proof_modules"] == 10
    assert report["freshly_recompiled_modules"] == len(NEW) == 11
    assert len(report["builds"]) == 410 + len(NEW) == 421
    assert len(MODULES) == 421
    assert report["preserved_compiled_modules"] == 410
    assert report["previous_milestone_inputs_preserved"] == 905
    assert report["preserved_manuscript_artifacts"] == 26
    assert report["preserved_manuscript_verification_artifacts"] == 128
    assert report["preserved_scratch_artifacts"] == 63
    assert report["registry_before_sha256"] == BASE["registry_sha256"]
    assert report["dependencies"] == PRIOR["dependencies"]
    assert report["lean"] == PRIOR["lean"]
    assert report["development_attempts"] == manifest["counts"]
    assert report["old_dynamic_generator_checked_against_frozen_snapshot"] == str(
        PB_SNAPSHOT.relative_to(REPO)
    )
    assert report["old_dynamic_generator_sha256"] == sha(PB_SNAPSHOT)
    assert report["generation"][PB_KEY]["command"] == [
        "python3", "-B", str(PB_SNAPSHOT), "--check"
    ]
    new_audit_key = "general_singular_regularization_generate_audit"
    assert set(report["generation"]) == set(PRIOR["generation"]) | {new_audit_key}
    assert len(report["generation"]) == 45
    for name, data in PRIOR["generation"].items():
        if name != PB_KEY:
            assert report["generation"][name]["command"] == data["command"]
    assert report["generation"][new_audit_key]["command"] == [
        "python3", "-B", str(SESSION / "generate_audit.py"), "--check"
    ]
    found = {}
    for module in MODULES:
        found.update(axioms(
            (folder / (module.replace(".", "_") + ".log")).read_text()
        ))
    assert found == report["axiom_audit"]
    assert sum(batch["modules"] for batch in report["replay_batches"]) == len(NEW)
    assert report["manuscript_versions_0_2_through_0_14_preserved"] is True
    assert report["verification_kind"] == (
        "PRESERVED_G037_AND_FRESH_SINGULAR_REGULARIZATION_ORIENTATION_REPLAY"
    )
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

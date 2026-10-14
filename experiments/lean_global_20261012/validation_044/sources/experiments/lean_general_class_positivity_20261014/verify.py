#!/usr/bin/env python3
"""G040 preservation/replay skeleton, with freeze and replay gates CLOSED.

After final inventory, review, audit compilation and explicit authorization:
  flock -w 45 /tmp/finite_causal_lab_lean.lock python3 -B \
    experiments/lean_general_class_positivity_20261014/verify.py --replay

This preparation does not freeze scope, generate a LeanAudit, or replay.
The owner must finalize the constants and separately supply scope.json and
development_attempt_manifest.json. Mutable session notes stay outside inputs.
"""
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
BASE = json.loads(BASE_PATH.read_text())
EXPECTED_BASELINE_SHA256 = "79277acee7b6e0e9bb71becfc2de1e30c27818c570fa39cd78450b2bae801fb6"
EXPECTED_REGISTRY_SHA256 = "2d2f09e2ac931cdb8b2a411edf5868cfc3c78cf28c1f5ce88aaeb1992f968f7c"
SCOPE_PATH = SESSION / "scope.json"
MANIFEST_PATH = SESSION / "development_attempt_manifest.json"
VALIDATION_NAME = "validation_040"
STATUS = "PASS_LEAN_GENERAL_CLASS_POSITIVITY_INVERSE_POWER_AND_KERNEL"
SCOPE_KEY = "general_class_positivity_inverse_power_kernel_scope"
FREEZE_AUTHORIZED = True
REPLAY_AUTHORIZED = True
FINAL_SCOPE_CLAIMS_CONFIRMED = True

# Provisional lower bound on the final scope. The owner must add the exact
# positivity/kernel/pseudoinverse claims surviving independent review.
REQUIRED_TRUE_SCOPE_CLAIMS = (
    "classwise_true_integer_minimum_limit_preserved",
    "classwise_inverse_power_constants_formalized",
    "zero_class_iff_actual_zero_seed_formalized",
    "zero_positive_class_arithmetic_criterion_formalized",
    "eventual_exact_attainment_iff_zero_class_formalized",
    "one_common_period_for_all_class_conclusions_formalized",
    "full_actual_centered_kernel_finiteness_criterion_formalized",
    "normal_solution_existence_derived_not_postulated",
    "linear_projected_pseudoinverse_four_penrose_identities_formalized",
    "physical_pseudoinverse_value_and_infinite_dichotomy_formalized",
)
REQUIRED_FALSE_SCOPE_CLAIMS = (
    "unrestricted_cross_residue_limit_asserted",
    "fcl073_full_claim_closed",
    "fcl075_full_claim_closed",
    "goal_complete",
    "novelty_established",
    "external_publication",
    "universal_energy_finiteness_asserted",
    "period_minimality_asserted",
    "causal_success_identity_general_formalized",
)
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
PRIOR_INPUT_COUNT = 1407
PRIOR_MODULE_COUNT = 434
PRIOR_DECLARATION_COUNT = 2761
PRIOR_GENERATOR_COUNT = 46
PROTECTED_HISTORICAL_COUNT = 4976
PRESERVED_GROUP_COUNTS = {
    "preserved_manuscript_artifacts": 30,
    "preserved_manuscript_verification_artifacts": 201,
    "preserved_scratch_artifacts": 63,
    "preserved_finalization_artifacts": 15,
}
MUTABLE_SESSION_NOTES = {
    "experiments/lean_general_class_positivity_20261014/notes/session.md",
    "experiments/lean_general_class_positivity_20261014/inverse_power_notes.md",
}
CONSULTATION_DIRECTORY = "experiments/claude_general_full_kernel_abstract_20261014"
CONSULTATION_ARTIFACT_COUNT = 8
MANDATORY_CONSULTATION_FILES = {
    "prompt.txt", "prepared_command.json", "result.json", "response.md",
    "stderr.log", "run.json", "root_review.md",
}

spec = importlib.util.spec_from_file_location(
    "general_class_positivity_kernel_generator", SESSION / "generate_audit.py"
)
generator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(generator)
PRIOR_PATH = REPO / BASE["previous_validation"]
PRIOR = json.loads(PRIOR_PATH.read_text())
INTEGRITY_PATH = REPO / BASE["previous_final_integrity"]
PB_KEY = "lean_global_20261012_generate_general_pb_return_audit"
PB_PRIOR_PATH = GLOBAL / "validation_028/verification.json"
PB_SNAPSHOT = (
    GLOBAL / "validation_028/sources/experiments/lean_global_20261012/"
    "generate_general_pb_return_audit.py"
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def consultation_paths(scope):
    paths = scope["reviewed_consultation_artifacts"]
    assert len(paths) == len(set(paths)) == CONSULTATION_ARTIFACT_COUNT
    directory = REPO / CONSULTATION_DIRECTORY
    expected = {directory / name for name in MANDATORY_CONSULTATION_FILES}
    actual = {REPO / path for path in paths}
    assert all(path.parent == directory for path in actual)
    assert expected <= actual
    # The eighth reviewed artifact is supplied by the owner; do not guess its
    # filename or assume the missing review has already finished.
    assert actual == {path for path in directory.iterdir() if path.is_file()}
    return actual


def require_final_scope():
    generator.require_final_inventory()
    if not FREEZE_AUTHORIZED:
        raise RuntimeError("G040 scope freeze/consumption remains owner-gated.")
    if not FINAL_SCOPE_CLAIMS_CONFIRMED:
        raise RuntimeError("G040 positivity/kernel scope claims remain provisional.")
    assert generator.GENERATION_AUTHORIZED is True
    assert SCOPE_PATH.exists(), "scope not frozen; wait for final inventory"
    assert MANIFEST_PATH.exists(), "development-attempt manifest not frozen"
    scope = read(SCOPE_PATH)
    assert scope["status"] == STATUS and scope["scope_key"] == SCOPE_KEY
    assert scope["proof_modules"] == list(generator.FINAL_PROOF_MODULES)
    for claim in REQUIRED_TRUE_SCOPE_CLAIMS:
        assert scope["claims"][claim] is True, claim
    for claim in REQUIRED_FALSE_SCOPE_CLAIMS:
        assert scope["claims"][claim] is False, claim
    consultation_paths(scope)
    return scope


def modules_and_names():
    require_final_scope()
    proofs = generator.ordered_modules()
    new = ["DegreeSix." + module for module in proofs]
    new.append("DegreeSix." + generator.AUDIT)
    assert not set(new) & set(BASE["previous_builds"])
    modules = list(BASE["previous_builds"]) + new
    names = generator.names()
    assert len(names) == generator.FINAL_PUBLIC_DECLARATION_COUNT
    assert len(modules) == PRIOR_MODULE_COUNT + len(new)
    return proofs, new, modules, names


def axioms(log):
    items = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", log)
    items += [(name, "") for name in
              re.findall(r"'([^']+)' does not depend on any axioms", log)]
    return {name: sorted(axiom.strip() for axiom in used.split(",") if axiom.strip())
            for name, used in items}


def pb_snapshot():
    prior_pb = read(PB_PRIOR_PATH)
    source = "experiments/lean_global_20261012/generate_general_pb_return_audit.py"
    expected = prior_pb["source_sha256"][source]
    assert sha(PB_SNAPSHOT) == expected
    assert PRIOR["generation"][PB_KEY]["command"] == [
        "python3", "-B", str(PB_SNAPSHOT), "--check"
    ]
    return expected


def preserve():
    assert sha(BASE_PATH) == EXPECTED_BASELINE_SHA256
    assert BASE["previous_registry_sha256"] == EXPECTED_REGISTRY_SHA256
    assert sha(PRIOR_PATH) == BASE["previous_validation_sha256"]
    assert sha(INTEGRITY_PATH) == BASE["previous_final_integrity_sha256"]
    assert BASE["previous_inputs_sha256"] == PRIOR["source_sha256"]
    assert BASE["previous_builds"] == PRIOR["builds"]
    assert BASE["previous_generation"] == PRIOR["generation"]
    assert BASE["previous_audited_declarations"] == PRIOR_DECLARATION_COUNT
    assert BASE["dependencies"] == PRIOR["dependencies"]
    assert len(BASE["previous_inputs_sha256"]) == PRIOR_INPUT_COUNT
    assert len(BASE["previous_builds"]) == PRIOR_MODULE_COUNT
    assert len(BASE["previous_generation"]) == PRIOR_GENERATOR_COUNT
    assert PRIOR["audited_declarations"] == PRIOR_DECLARATION_COUNT
    assert PRIOR["status"] == "PASS_LEAN_GENERAL_RATIONAL_DENSITY_AND_CLASS_LIMIT"
    integrity = read(INTEGRITY_PATH)
    assert integrity["math_validation_sha256"] == sha(PRIOR_PATH)
    assert integrity["frozen_inputs_preserved"] == PRIOR_INPUT_COUNT
    assert integrity["compiled_modules_preserved"] == PRIOR_MODULE_COUNT
    assert integrity["audited_declarations"] == PRIOR_DECLARATION_COUNT
    assert integrity["protected_historical_files_preserved"] == PROTECTED_HISTORICAL_COUNT
    assert integrity["registry_formal_verifications"] == 41
    assert integrity["goal_status"] == "active" and integrity["goal_complete"] is False
    assert integrity["fcl073_full_claim_closed"] is False
    assert integrity["fcl075_full_claim_closed"] is False
    registry = read(SESSION / "registry_before.json")
    assert len(registry["claims"]) == 262
    assert len(registry["formal_verifications"]) == 41
    assert sha(SESSION / "registry_before.json") == EXPECTED_REGISTRY_SHA256
    # Keep 262 claims / 41 milestones until replay plus independent review.
    assert (REPO / "reports/claims.json").read_bytes() == (
        SESSION / "registry_before.json"
    ).read_bytes()
    for path, digest in BASE["previous_inputs_sha256"].items():
        assert sha(REPO / path) == digest, path
        assert sha(PRIOR_PATH.parent / "sources" / path) == digest, path
    for group, count in PRESERVED_GROUP_COUNTS.items():
        assert len(BASE[group]) == count
        for path, digest in BASE[group].items():
            assert sha(REPO / path) == digest, path
    exceptions = {
        "AGENTS.md", "README.md", "STATE.md", "RESEARCH_QUESTION.md",
        "formal/degree_six/README.md", "manuscripts/degree_six/README.md",
        "reports/claims.json",
    }
    protected = {path: digest for path, digest in
                 read(GLOBAL / "baseline_sha256.json")["files"].items()
                 if path not in exceptions}
    assert len(protected) == PROTECTED_HISTORICAL_COUNT
    for path, digest in protected.items():
        assert sha(REPO / path) == digest, path
    assert subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=REPO, text=True
    ).strip() == BASE["base_commit"]
    pb_snapshot()


def prior_artifacts():
    assert len(BASE["previous_builds"]) == PRIOR_MODULE_COUNT
    found = {}
    for module, data in BASE["previous_builds"].items():
        rel = module.replace(".", "/") + ".olean"
        log = PRIOR_PATH.parent / (module.replace(".", "_") + ".log")
        assert data["returncode"] == 0 and sha(log) == data["log_sha256"]
        assert "warning:" not in log.read_text() and "error:" not in log.read_text()
        assert sha(ROOT / ".lake/build/lib/lean" / rel) == data["olean_sha256"]
        assert sha(PRIOR_PATH.parent / "compiled" / rel) == data["olean_sha256"]
        found.update(axioms(log.read_text()))
    assert found == PRIOR["axiom_audit"]
    assert all(set(used) <= ALLOWED_AXIOMS for used in found.values())


def development():
    scope = require_final_scope()
    manifest = read(MANIFEST_PATH)
    attempts = sorted(SESSION.glob("*_attempt_[0-9]*.json"))
    stems = {path.with_suffix("") for path in attempts}
    for suffix in (".lean", ".log"):
        assert set(SESSION.glob(f"*_attempt_[0-9]*{suffix}")) == {
            path.with_suffix(suffix) for path in stems
        }, suffix
    files = {str(file.relative_to(REPO)) for path in attempts
             for file in (path, path.with_suffix(".lean"), path.with_suffix(".log"))}
    assert set(manifest["files_sha256"]) == files
    for path, digest in manifest["files_sha256"].items():
        assert sha(REPO / path) == digest, path
    successes = sum(read(path)["returncode"] == 0 for path in attempts)
    counts = {"attempts": len(attempts), "successes": successes,
              "failed_or_timed_out_attempts": len(attempts) - successes,
              "files": len(files)}
    assert manifest["counts"] == counts
    finals = set(generator.FINAL_PROOF_MODULES)
    allowed = {"DegreeSix." + module for module in
               set(generator.ANNOUNCED_PROOFS)
               | set(generator.CONDITIONAL_REVIEWED_PROOFS) | finals}
    allowed.add("DegreeSix." + generator.AUDIT)
    required = {"DegreeSix." + module for module in finals}
    required.add("DegreeSix." + generator.AUDIT)
    latest = {}
    for path in attempts:
        data = read(path)
        assert sha(path.with_suffix(".lean")) == data["source_sha256"], path.name
        assert sha(path.with_suffix(".log")) == data["log_sha256"], path.name
        assert data.get("source_unchanged_during_compilation") is True, path.name
        assert data["timeout_seconds"] == 540 and data["elapsed_seconds"] < 550
        assert data["lean_threads"] == 2
        assert data["module"] in allowed, (path.name, data.get("module"))
        assert (REPO / data["source_snapshot"]).resolve() == path.with_suffix(".lean").resolve()
        active = ROOT / (data["module"].replace(".", "/") + ".lean")
        if data["returncode"] == 0 and active.exists() and sha(active) == data["source_sha256"]:
            latest[data["module"]] = (path, data)
    assert required <= set(latest), sorted(required - set(latest))
    for module in required:
        path, data = latest[module]
        log = path.with_suffix(".log").read_text()
        assert "warning:" not in log and "error:" not in log, module
        assert data["source_unchanged_during_compilation"] is True
    assert manifest["status"] == "ALL_LOCAL_ATTEMPTS_ARCHIVED_SOURCE_UNCHANGED"
    assert scope["attempt_manifest"]["counts"] == counts
    return manifest


def inputs():
    scope = require_final_scope()
    manifest = read(MANIFEST_PATH)
    proofs, new, modules, names = modules_and_names()
    paths = {REPO / path for path in BASE["previous_inputs_sha256"]}
    paths.update(ROOT / (module.replace(".", "/") + ".lean") for module in new)
    paths.update(SESSION.glob("*.py"))
    for key in ("reviewed_notes", "reviewed_metadata"):
        paths.update(REPO / path for path in scope[key])
    paths.update(consultation_paths(scope))
    paths.update([PRIOR_PATH, BASE_PATH, SESSION / "registry_before.json",
                  SCOPE_PATH, MANIFEST_PATH, PB_PRIOR_PATH, PB_SNAPSHOT, INTEGRITY_PATH])
    for group in PRESERVED_GROUP_COUNTS:
        paths.update(REPO / path for path in BASE[group])
    paths.update(REPO / path for path in manifest["files_sha256"])
    assert set(scope["required_public_declarations"]) <= set(names)
    expected_baseline = {
        "previous_inputs_preserved": PRIOR_INPUT_COUNT,
        "previous_compiled_modules_preserved": PRIOR_MODULE_COUNT,
        "previous_audited_declarations": PRIOR_DECLARATION_COUNT,
        "prior_generator_count": PRIOR_GENERATOR_COUNT,
        "manuscript_artifacts_preserved": 30,
        "manuscript_verification_artifacts_preserved": 201,
        "scratch_artifacts_preserved": 63,
        "finalization_artifacts_preserved": 15,
        "protected_historical_files_preserved": PROTECTED_HISTORICAL_COUNT,
        "registry_claims": 262,
        "registry_formal_verifications": 41,
    }
    for key, value in expected_baseline.items():
        assert scope["baseline"][key] == value, key
    reviewed = scope["reviewed_source_sha256"]
    assert {"formal/degree_six/DegreeSix/" + module + ".lean"
            for module in proofs} <= set(reviewed)
    for path, digest in reviewed.items():
        assert sha(REPO / path) == digest, path
        paths.add(REPO / path)
    actual_sources = set((ROOT / "DegreeSix").glob("*.lean")) | {ROOT / "DegreeSix.lean"}
    expected_sources = {ROOT / (module.replace(".", "/") + ".lean") for module in modules}
    assert actual_sources == expected_sources, {
        "missing": sorted(str(path) for path in expected_sources - actual_sources),
        "unexpected": sorted(str(path) for path in actual_sources - expected_sources),
    }
    for source_path in expected_sources:
        source = source_path.read_text()
        assert "set_option autoImplicit false" in source, source_path
        assert not re.search(r"\b(sorry|admit|axiom|native_decide|unsafe)\b",
                             generator.strip_comments(source)), source_path
    assert not {REPO / path for path in MUTABLE_SESSION_NOTES} & paths, (
        "mutable session notes must stay outside the G040 freeze"
    )
    return {str(path.relative_to(REPO)): sha(path) for path in sorted(paths)}


def artifacts(folder, report):
    for path, digest in report["source_sha256"].items():
        assert sha(REPO / path) == digest, path
        assert sha(folder / "sources" / path) == digest, path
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
    if not REPLAY_AUTHORIZED:
        raise RuntimeError("G040 replay remains owner-gated.")
    scope = require_final_scope()
    proofs, new, modules, names = modules_and_names()
    preserve()
    prior_artifacts()
    development()
    start = time.monotonic()
    frozen = inputs()
    env = os.environ.copy()
    env["PATH"] = str(ROOT / ".tools/lean-4.34.1-linux/bin") + ":" + env["PATH"]
    env["LEAN_NUM_THREADS"] = "2"
    lean = subprocess.check_output(["lean", "--version"], cwd=ROOT, env=env, text=True).strip()
    assert lean == PRIOR["lean"]
    dependencies = {}
    for package in read(ROOT / "lake-manifest.json")["packages"]:
        commit = subprocess.check_output(
            ["git", "-C", str(ROOT / ".lake/packages" / package["name"]),
             "rev-parse", "HEAD"], text=True).strip()
        assert commit == package["rev"]
        dependencies[package["name"]] = commit
    assert dependencies == BASE["dependencies"] and len(dependencies) == 9
    ids = [int(path.name.split("_")[1]) for path in
           GLOBAL.glob("validation_[0-9][0-9][0-9]")]
    assert max(ids) == 39
    folder = GLOBAL / VALIDATION_NAME
    assert not folder.exists(), folder
    folder.mkdir()
    for path, digest in frozen.items():
        target = folder / "sources" / path
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO / path, target)
        assert sha(target) == digest
    runner_spec = importlib.util.spec_from_file_location("g040_replay_runner", ROOT / "verify.py")
    runner = importlib.util.module_from_spec(runner_spec)
    runner_spec.loader.exec_module(runner)
    commands = {name: list(data["command"]) for name, data in BASE["previous_generation"].items()}
    assert len(commands) == PRIOR_GENERATOR_COUNT and PB_KEY in commands
    commands[PB_KEY] = ["python3", "-B", str(PB_SNAPSHOT), "--check"]
    audit_key = "general_class_positivity_inverse_power_kernel_generate_audit"
    commands[audit_key] = ["python3", "-B", str(SESSION / "generate_audit.py"), "--check"]
    assert len(commands) == PRIOR_GENERATOR_COUNT + 1
    generation = {name: runner.run(command, env, folder, name)
                  for name, command in commands.items()}
    builds = {}
    for module, data in BASE["previous_builds"].items():
        rel = module.replace(".", "/") + ".olean"
        shutil.copyfile(PRIOR_PATH.parent / (module.replace(".", "_") + ".log"),
                        folder / (module.replace(".", "_") + ".log"))
        target = folder / "compiled" / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(PRIOR_PATH.parent / "compiled" / rel, target)
        assert sha(target) == data["olean_sha256"], module
        builds[module] = dict(data, preserved_from=str(PRIOR_PATH.relative_to(REPO)),
                              preserved_report_sha256=sha(PRIOR_PATH))
    fresh_start = time.monotonic()
    for module in new:
        source = ROOT / (module.replace(".", "/") + ".lean")
        output = ROOT / ".lake/build/lib/lean" / (module.replace(".", "/") + ".olean")
        data = runner.run(["lake", "env", "lean", "-j2", "-T4000000",
                           "-o", str(output), str(source)], env, folder, module.replace(".", "_"))
        data["olean_sha256"] = sha(output)
        log = (folder / (module.replace(".", "_") + ".log")).read_text()
        assert "warning:" not in log and "error:" not in log, module
        builds[module] = data
    fresh_seconds = time.monotonic() - fresh_start
    found = {}
    for module in builds:
        rel = module.replace(".", "/") + ".olean"
        target = folder / "compiled" / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / ".lake/build/lib/lean" / rel, target)
        found.update(axioms((folder / (module.replace(".", "_") + ".log")).read_text()))
    assert set(found) == set(PRIOR["axiom_audit"]) | set(names)
    assert len(found) == PRIOR_DECLARATION_COUNT + len(names)
    assert all(set(used) <= ALLOWED_AXIOMS for used in found.values())
    preserve()
    prior_artifacts()
    development()
    assert frozen == inputs()
    elapsed = time.monotonic() - start
    assert elapsed < 590
    report = dict(PRIOR)
    report.update(
        status=STATUS, source_sha256=frozen, generation=generation, builds=builds,
        axiom_audit=found, audited_declarations=len(found), new_audited_declarations=len(names),
        registry_before_sha256=sha(SESSION / "registry_before.json"),
        prior_validation=str(PRIOR_PATH.relative_to(REPO)), prior_validation_sha256=sha(PRIOR_PATH),
        preserved_compiled_modules=PRIOR_MODULE_COUNT,
        previous_milestone_inputs_preserved=PRIOR_INPUT_COUNT,
        preserved_manuscript_artifacts=30, preserved_manuscript_verification_artifacts=201,
        preserved_scratch_artifacts=63, preserved_finalization_artifacts=15,
        previous_final_integrity=str(INTEGRITY_PATH.relative_to(REPO)),
        previous_final_integrity_sha256=sha(INTEGRITY_PATH),
        new_proof_modules=len(proofs), freshly_recompiled_modules=len(new), elapsed_seconds=elapsed,
        replay_batches=[{"modules": len(new), "elapsed_seconds": fresh_seconds}],
        preserved_baseline_replay_batches=PRIOR["replay_batches"],
        verification_kind="PRESERVED_G039_AND_FRESH_GENERAL_CLASS_POSITIVITY_INVERSE_POWER_KERNEL_REPLAY",
        old_dynamic_generator_checked_against_frozen_snapshot=str(PB_SNAPSHOT.relative_to(REPO)),
        old_dynamic_generator_sha256=sha(PB_SNAPSHOT),
        **{SCOPE_KEY: scope}, reviewed_new_claims=dict(scope["claims"]),
        remaining_obligations=scope["remaining_obligations"],
        general_true_integer_minimum_limit_proved=True, classwise_true_integer_minimum_limit_proved=True,
        classwise_inverse_power_constants_formalized=True,
        unrestricted_cross_residue_limit_asserted=False, fcl075_full_claim_closed=False,
        fcl073_full_claim_closed=False, full_historical_arithmetic_claims_closed=False,
        goal_complete=False, novelty_established=False, external_publication=False,
        manuscript_versions_0_2_through_0_16_preserved=True,
        maximum_simultaneous_lean_processes=1, lean_threads=2,
        development_attempts=development()["counts"],
    )
    report.update(scope["claims"])
    artifacts(folder, report)
    write(folder / "verification.json", report)
    print(json.dumps({"status": STATUS, "folder": folder.name, "modules": len(builds),
                      "new_proof_modules": len(proofs), "new_theorems": len(names),
                      "audited_declarations": len(found), "elapsed_seconds": elapsed,
                      "sha256": sha(folder / "verification.json")}, ensure_ascii=False))


def check(folder):
    scope = require_final_scope()
    proofs, new, modules, names = modules_and_names()
    preserve()
    prior_artifacts()
    manifest = development()
    report = read(folder / "verification.json")
    assert report["status"] == STATUS and report["goal_complete"] is False
    assert report["prior_validation_sha256"] == sha(PRIOR_PATH)
    assert report["previous_final_integrity"] == str(INTEGRITY_PATH.relative_to(REPO))
    assert report["previous_final_integrity_sha256"] == sha(INTEGRITY_PATH)
    assert report["source_sha256"] == inputs()
    assert report[SCOPE_KEY] == scope and report["reviewed_new_claims"] == scope["claims"]
    assert report["remaining_obligations"] == scope["remaining_obligations"]
    assert set(report["builds"]) == set(modules)
    assert set(report["axiom_audit"]) == set(PRIOR["axiom_audit"]) | set(names)
    assert all(set(used) <= ALLOWED_AXIOMS for used in report["axiom_audit"].values())
    assert report["audited_declarations"] == PRIOR_DECLARATION_COUNT + len(names)
    assert report["new_audited_declarations"] == len(names)
    assert report["new_proof_modules"] == len(proofs)
    assert report["freshly_recompiled_modules"] == len(new)
    assert len(report["builds"]) == PRIOR_MODULE_COUNT + len(new)
    assert report["preserved_compiled_modules"] == PRIOR_MODULE_COUNT
    assert report["previous_milestone_inputs_preserved"] == PRIOR_INPUT_COUNT
    for key, count in PRESERVED_GROUP_COUNTS.items():
        assert report[key] == count
    assert report["registry_before_sha256"] == EXPECTED_REGISTRY_SHA256
    assert report["dependencies"] == BASE["dependencies"] and report["lean"] == PRIOR["lean"]
    assert report["development_attempts"] == manifest["counts"]
    for key in ("general_true_integer_minimum_limit_proved",
                "classwise_true_integer_minimum_limit_proved",
                "classwise_inverse_power_constants_formalized"):
        assert report[key] is True
    for key in REQUIRED_TRUE_SCOPE_CLAIMS:
        assert report[key] is True
    for key in REQUIRED_FALSE_SCOPE_CLAIMS:
        assert report[key] is False
    assert report["verification_kind"] == (
        "PRESERVED_G039_AND_FRESH_GENERAL_CLASS_POSITIVITY_INVERSE_POWER_KERNEL_REPLAY"
    )
    assert report["old_dynamic_generator_checked_against_frozen_snapshot"] == str(PB_SNAPSHOT.relative_to(REPO))
    assert report["old_dynamic_generator_sha256"] == sha(PB_SNAPSHOT)
    audit_key = "general_class_positivity_inverse_power_kernel_generate_audit"
    assert set(report["generation"]) == set(BASE["previous_generation"]) | {audit_key}
    assert len(report["generation"]) == PRIOR_GENERATOR_COUNT + 1
    for name, data in BASE["previous_generation"].items():
        expected = (["python3", "-B", str(PB_SNAPSHOT), "--check"]
                    if name == PB_KEY else data["command"])
        assert report["generation"][name]["command"] == expected
    assert report["generation"][audit_key]["command"] == [
        "python3", "-B", str(SESSION / "generate_audit.py"), "--check"
    ]
    found = {}
    for module in modules:
        found.update(axioms((folder / (module.replace(".", "_") + ".log")).read_text()))
    assert found == report["axiom_audit"]
    assert sum(batch["modules"] for batch in report["replay_batches"]) == len(new)
    artifacts(folder, report)
    print(json.dumps({"status": STATUS, "folder": folder.name, "modules": len(modules),
                      "audited_declarations": report["audited_declarations"],
                      "verification_sha256": sha(folder / "verification.json")}, ensure_ascii=False))


if __name__ == "__main__":
    if sys.argv[1:] == ["--replay"]:
        replay()
    else:
        assert len(sys.argv) == 3 and sys.argv[1] == "--check"
        assert sys.argv[2] == VALIDATION_NAME
        check(GLOBAL / sys.argv[2])

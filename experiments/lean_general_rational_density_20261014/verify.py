#!/usr/bin/env python3
"""G039 preservation/replay gate; replay remains owner-authorized only.

When authorized, run --replay under:
  flock -w 45 /tmp/finite_causal_lab_lean.lock python3 -B \
    experiments/lean_general_rational_density_20261014/verify.py --replay
The replay uses Lean with two threads and preserves the G028 PB generator
snapshot. The inventory is final, but generation, scope freezing, and replay
remain gated until the owner signals.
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
EXPECTED_BASELINE_SHA256 = "48dbe530a3142e85a3e8cd0974804ae6a602d8c23afd5ddccfd880e1ebe3ebbf"
EXPECTED_REGISTRY_SHA256 = "9bf789d46c39c8f88be1b90ca10ffbb7e390d5db7344858039818f5ea8b8e8b2"
SCOPE_PATH = SESSION / "scope.json"
MANIFEST_PATH = SESSION / "development_attempt_manifest.json"
VALIDATION_NAME = "validation_039"
STATUS = "PASS_LEAN_GENERAL_RATIONAL_DENSITY_AND_CLASS_LIMIT"
SCOPE_KEY = "general_rational_density_class_limit_scope"
REPLAY_AUTHORIZED = True
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}

spec = importlib.util.spec_from_file_location(
    "general_rational_density_class_limit_generator", SESSION / "generate_audit.py"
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


def require_final_scope():
    generator.require_final_inventory()
    assert SCOPE_PATH.exists(), "scope not frozen; wait for final inventory"
    assert MANIFEST_PATH.exists(), "development-attempt manifest not frozen"
    scope = read(SCOPE_PATH)
    assert scope["status"] == STATUS and scope["scope_key"] == SCOPE_KEY
    assert scope["proof_modules"] == list(generator.FINAL_PROOF_MODULES)
    assert scope["claims"]["general_true_integer_minimum_limit_proved"] is True
    assert scope["claims"]["classwise_true_integer_minimum_limit_proved"] is True
    assert scope["claims"]["fcl073_full_claim_closed"] is False
    assert scope["claims"]["fcl075_full_claim_closed"] is False
    return scope


def modules_and_names():
    require_final_scope()
    proofs = generator.ordered_modules()
    new = ["DegreeSix." + module for module in proofs]
    new.append("DegreeSix." + generator.AUDIT)
    modules = list(PRIOR["builds"]) + new
    names = generator.names()
    assert len(names) == generator.FINAL_PUBLIC_DECLARATION_COUNT
    assert len(modules) == len(PRIOR["builds"]) + len(new)
    return proofs, new, modules, names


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
    assert BASE["previous_inputs"] == 1117
    assert BASE["preserved_compiled_modules"] == 421
    assert BASE["audited_declarations"] == 2681
    assert BASE["prior_generators"] == 45
    assert len(BASE["preserved_manuscript_artifacts"]) == 28
    assert len(BASE["preserved_manuscript_verification_artifacts"]) == 155
    assert len(BASE["preserved_scratch_artifacts"]) == 63
    assert len(BASE["preserved_finalization_artifacts"]) == 16
    prior = read(PRIOR_PATH)
    integrity = read(INTEGRITY_PATH)
    assert len(prior["source_sha256"]) == 1117
    assert len(prior["builds"]) == 421
    assert len(prior["generation"]) == 45
    assert prior["audited_declarations"] == 2681
    assert integrity["math_validation_sha256"] == sha(PRIOR_PATH)
    assert integrity["frozen_inputs_preserved"] == 1117
    assert integrity["compiled_modules_preserved"] == 421
    assert integrity["audited_declarations"] == 2681
    assert integrity["protected_historical_files_preserved"] == 4976
    assert integrity["registry_formal_verifications"] == 40
    assert integrity["goal_status"] == "active" and integrity["goal_complete"] is False
    assert integrity["fcl073_full_claim_closed"] is False
    assert integrity["fcl075_full_claim_closed"] is False
    registry = read(SESSION / "registry_before.json")
    assert len(registry["formal_verifications"]) == 40
    assert sha(SESSION / "registry_before.json") == EXPECTED_REGISTRY_SHA256
    assert (REPO / "reports/claims.json").read_bytes() == (
        SESSION / "registry_before.json"
    ).read_bytes()
    for path, digest in prior["source_sha256"].items():
        assert sha(REPO / path) == digest, path
        assert sha(PRIOR_PATH.parent / "sources" / path) == digest, path
    for group in (
        "preserved_manuscript_artifacts",
        "preserved_manuscript_verification_artifacts",
        "preserved_scratch_artifacts",
        "preserved_finalization_artifacts",
    ):
        for path, digest in BASE[group].items():
            assert sha(REPO / path) == digest, path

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
    assert subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=REPO, text=True
    ).strip() == BASE["base_commit"]
    pb_snapshot()


def prior_artifacts():
    assert len(PRIOR["builds"]) == 421
    assert PRIOR["audited_declarations"] == 2681
    found = {}
    for module, data in PRIOR["builds"].items():
        rel = module.replace(".", "/") + ".olean"
        log = PRIOR_PATH.parent / (module.replace(".", "_") + ".log")
        assert data["returncode"] == 0 and sha(log) == data["log_sha256"]
        assert "warning:" not in log.read_text()
        assert "error:" not in log.read_text()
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
    final_modules = set(generator.FINAL_PROOF_MODULES)
    allowed = {
        "DegreeSix." + module
        for module in set(generator.ANNOUNCED_PROOFS)
        | set(generator.CONDITIONAL_REVIEWED_PROOFS)
        | final_modules
    } | {"DegreeSix." + generator.AUDIT}
    required = {
        "DegreeSix." + module for module in final_modules
    } | {"DegreeSix." + generator.AUDIT}
    latest = {}
    for path in attempts:
        data = read(path)
        source = path.with_suffix(".lean")
        log = path.with_suffix(".log")
        assert sha(source) == data["source_sha256"], path.name
        assert sha(log) == data["log_sha256"], path.name
        assert data.get("source_unchanged_during_compilation") is True, path.name
        assert data["timeout_seconds"] == 540 and data["elapsed_seconds"] < 550
        assert data["module"] in allowed, (path.name, data.get("module"))
        assert (REPO / data["source_snapshot"]).resolve() == source.resolve()
        if data["returncode"] == 0:
            active = ROOT / (data["module"].replace(".", "/") + ".lean")
            if active.exists() and sha(active) == data["source_sha256"]:
                latest[data["module"]] = (path, data)
    assert required <= set(latest), sorted(required - set(latest))
    for module in required:
        path, data = latest[module]
        log = path.with_suffix(".log").read_text()
        assert data["returncode"] == 0 and data["source_unchanged_during_compilation"]
        assert "warning:" not in log and "error:" not in log, module
    assert manifest["status"] == "ALL_LOCAL_ATTEMPTS_ARCHIVED_SOURCE_UNCHANGED"
    assert scope["attempt_manifest"]["counts"] == counts
    return manifest


def inputs():
    scope = require_final_scope()
    manifest = read(MANIFEST_PATH)
    _, new, modules, names = modules_and_names()
    paths = {REPO / path for path in PRIOR["source_sha256"]}
    paths.update(ROOT / (module.replace(".", "/") + ".lean") for module in new)
    paths.update(SESSION.glob("*.py"))
    paths.update(REPO / path for path in scope["reviewed_notes"])
    paths.update(REPO / path for path in scope["reviewed_metadata"])
    paths.update(REPO / path for path in scope["reviewed_consultation_artifacts"])
    paths.update([
        PRIOR_PATH, BASE_PATH, SESSION / "registry_before.json", SCOPE_PATH,
        MANIFEST_PATH, PB_PRIOR_PATH, PB_SNAPSHOT, INTEGRITY_PATH,
    ])
    for group in (
        "preserved_manuscript_artifacts",
        "preserved_manuscript_verification_artifacts",
        "preserved_scratch_artifacts",
        "preserved_finalization_artifacts",
    ):
        paths.update(REPO / path for path in BASE[group])
    paths.update(REPO / path for path in manifest["files_sha256"])
    assert scope["status"] == STATUS and scope["scope_key"] == SCOPE_KEY
    assert scope["proof_modules"] == list(generator.FINAL_PROOF_MODULES)
    assert set(scope["required_public_declarations"]) <= set(names)
    assert scope["claims"]["rational_density_all_feasible_ig_fibers_formalized"] is True
    assert scope["claims"]["ereal_energy_convergence_for_all_feasible_targets_formalized"] is True
    assert scope["claims"]["regular_positive_localization_majorants_formalized"] is True
    assert scope["claims"]["general_true_integer_minimum_limit_proved"] is True
    assert scope["claims"]["classwise_true_integer_minimum_limit_proved"] is True
    assert scope["claims"]["class_limit_included_after_compilation_and_independent_review"] is True
    assert scope["claims"]["unrestricted_cross_residue_limit_asserted"] is False
    assert scope["claims"]["fcl073_full_claim_closed"] is False
    assert scope["claims"]["fcl075_full_claim_closed"] is False
    assert scope["claims"]["goal_complete"] is False
    assert scope["claims"]["novelty_established"] is False
    assert scope["baseline"]["previous_inputs_preserved"] == 1117
    assert scope["baseline"]["previous_compiled_modules_preserved"] == 421
    assert scope["baseline"]["previous_audited_declarations"] == 2681
    assert scope["baseline"]["manuscript_artifacts_preserved"] == 28
    assert scope["baseline"]["manuscript_verification_artifacts_preserved"] == 155
    assert scope["baseline"]["scratch_artifacts_preserved"] == 63
    assert scope["baseline"]["finalization_artifacts_preserved"] == 16
    assert scope["baseline"]["prior_generator_count"] == 45
    assert scope["baseline"]["registry_formal_verifications"] == 40
    for path, digest in scope["reviewed_source_sha256"].items():
        assert sha(REPO / path) == digest, path
        paths.add(REPO / path)
    expected_sources = {
        ROOT / (module.replace(".", "/") + ".lean")
        for module in modules
    }
    actual_sources = set((ROOT / "DegreeSix").glob("*.lean")) | {ROOT / "DegreeSix.lean"}
    assert actual_sources == expected_sources, {
        "missing": sorted(str(path) for path in expected_sources - actual_sources),
        "unexpected": sorted(str(path) for path in actual_sources - expected_sources),
    }
    for module in modules:
        source_path = ROOT / (module.replace(".", "/") + ".lean")
        source = source_path.read_text()
        assert "set_option autoImplicit false" in source, source_path
        clean = re.sub(r"/-.*?-/|--[^\n]*", "", source, flags=re.S)
        assert not re.search(
            r"\b(sorry|admit|axiom|native_decide|unsafe)\b", clean
        ), source_path
    return {
        str(path.relative_to(REPO)): sha(path)
        for path in sorted(paths)
    }


def artifacts(folder, report):
    for path, digest in report["source_sha256"].items():
        assert sha(REPO / path) == digest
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
        raise RuntimeError("G039 replay remains gated pending the owner's signal.")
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
    assert max(ids) == 38
    folder = GLOBAL / VALIDATION_NAME
    assert not folder.exists(), folder
    folder.mkdir()
    for path, digest in frozen.items():
        dest = folder / "sources" / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO / path, dest)
        assert sha(dest) == digest

    runner_spec = importlib.util.spec_from_file_location(
        "g039_replay_runner", ROOT / "verify.py"
    )
    runner = importlib.util.module_from_spec(runner_spec)
    runner_spec.loader.exec_module(runner)
    commands = {
        name: list(data["command"])
        for name, data in PRIOR["generation"].items()
    }
    assert len(commands) == 45 and PB_KEY in commands
    commands[PB_KEY] = ["python3", "-B", str(PB_SNAPSHOT), "--check"]
    audit_key = "general_rational_density_class_limit_generate_audit"
    commands[audit_key] = [
        "python3", "-B", str(SESSION / "generate_audit.py"), "--check"
    ]
    assert len(commands) == 46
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

    fresh_start = time.monotonic()
    for module in new:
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
    assert set(found) == set(PRIOR["axiom_audit"]) | set(names)
    assert all(set(used) <= ALLOWED_AXIOMS for used in found.values())
    preserve()
    prior_artifacts()
    development()
    assert frozen == inputs()
    elapsed = time.monotonic() - start
    assert elapsed < 590

    report = dict(PRIOR)
    report.update(
        status=STATUS,
        source_sha256=frozen,
        generation=generation,
        builds=builds,
        axiom_audit=found,
        audited_declarations=len(found),
        new_audited_declarations=len(names),
        registry_before_sha256=sha(SESSION / "registry_before.json"),
        prior_validation=str(PRIOR_PATH.relative_to(REPO)),
        prior_validation_sha256=sha(PRIOR_PATH),
        preserved_compiled_modules=421,
        previous_milestone_inputs_preserved=1117,
        preserved_manuscript_artifacts=28,
        preserved_manuscript_verification_artifacts=155,
        preserved_scratch_artifacts=63,
        preserved_finalization_artifacts=16,
        previous_final_integrity=str(INTEGRITY_PATH.relative_to(REPO)),
        previous_final_integrity_sha256=sha(INTEGRITY_PATH),
        new_proof_modules=len(proofs),
        freshly_recompiled_modules=len(new),
        elapsed_seconds=elapsed,
        replay_batches=[{"modules": len(new), "elapsed_seconds": fresh_seconds}],
        preserved_baseline_replay_batches=PRIOR["replay_batches"],
        verification_kind="PRESERVED_G038_AND_FRESH_GENERAL_RATIONAL_DENSITY_CLASS_LIMIT_REPLAY",
        old_dynamic_generator_checked_against_frozen_snapshot=str(
            PB_SNAPSHOT.relative_to(REPO)
        ),
        old_dynamic_generator_sha256=sha(PB_SNAPSHOT),
        **{SCOPE_KEY: scope},
        remaining_obligations=scope["remaining_obligations"],
        general_true_integer_minimum_limit_proved=True,
        classwise_true_integer_minimum_limit_proved=True,
        unrestricted_cross_residue_limit_asserted=False,
        fcl075_full_claim_closed=False,
        fcl073_full_claim_closed=False,
        full_historical_arithmetic_claims_closed=False,
        goal_complete=False,
        manuscript_versions_0_2_through_0_14_preserved=True,
        manuscript_versions_0_2_through_0_15_preserved=True,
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
        "new_proof_modules": len(proofs),
        "new_theorems": len(names),
        "audited_declarations": len(found),
        "elapsed_seconds": elapsed,
        "sha256": sha(folder / "verification.json"),
    }, ensure_ascii=False))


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
    assert report[SCOPE_KEY] == scope
    assert report["remaining_obligations"] == scope["remaining_obligations"]
    assert set(report["builds"]) == set(modules)
    assert set(report["axiom_audit"]) == set(PRIOR["axiom_audit"]) | set(names)
    assert all(set(used) <= ALLOWED_AXIOMS for used in report["axiom_audit"].values())
    assert report["audited_declarations"] == 2681 + len(names)
    assert report["new_audited_declarations"] == len(names)
    assert report["new_proof_modules"] == len(proofs)
    assert report["freshly_recompiled_modules"] == len(new)
    assert len(report["builds"]) == 421 + len(new)
    assert report["preserved_compiled_modules"] == 421
    assert report["previous_milestone_inputs_preserved"] == 1117
    assert report["preserved_manuscript_artifacts"] == 28
    assert report["preserved_manuscript_verification_artifacts"] == 155
    assert report["preserved_scratch_artifacts"] == 63
    assert report["preserved_finalization_artifacts"] == 16
    assert report["registry_before_sha256"] == EXPECTED_REGISTRY_SHA256
    assert report["dependencies"] == PRIOR["dependencies"]
    assert report["lean"] == PRIOR["lean"]
    assert report["development_attempts"] == manifest["counts"]
    assert report["general_true_integer_minimum_limit_proved"] is True
    assert report["classwise_true_integer_minimum_limit_proved"] is True
    assert report["unrestricted_cross_residue_limit_asserted"] is False
    assert report["fcl075_full_claim_closed"] is False
    assert report["fcl073_full_claim_closed"] is False
    assert report["goal_complete"] is False
    assert report["verification_kind"] == (
        "PRESERVED_G038_AND_FRESH_GENERAL_RATIONAL_DENSITY_CLASS_LIMIT_REPLAY"
    )
    assert report["old_dynamic_generator_checked_against_frozen_snapshot"] == str(
        PB_SNAPSHOT.relative_to(REPO)
    )
    assert report["old_dynamic_generator_sha256"] == sha(PB_SNAPSHOT)
    assert report["generation"][PB_KEY]["command"] == [
        "python3", "-B", str(PB_SNAPSHOT), "--check"
    ]
    audit_key = "general_rational_density_class_limit_generate_audit"
    assert set(report["generation"]) == set(PRIOR["generation"]) | {audit_key}
    assert len(report["generation"]) == 46
    for name, data in PRIOR["generation"].items():
        if name != PB_KEY:
            assert report["generation"][name]["command"] == data["command"]
    assert report["generation"][audit_key]["command"] == [
        "python3", "-B", str(SESSION / "generate_audit.py"), "--check"
    ]
    found = {}
    for module in modules:
        found.update(axioms(
            (folder / (module.replace(".", "_") + ".log")).read_text()
        ))
    assert found == report["axiom_audit"]
    assert sum(batch["modules"] for batch in report["replay_batches"]) == len(new)
    artifacts(folder, report)
    print(json.dumps({
        "status": STATUS,
        "folder": folder.name,
        "modules": len(modules),
        "audited_declarations": report["audited_declarations"],
        "verification_sha256": sha(folder / "verification.json"),
    }, ensure_ascii=False))


if __name__ == "__main__":
    if sys.argv[1:] == ["--replay"]:
        generator.require_final_inventory()
        replay()
    else:
        assert len(sys.argv) == 3 and sys.argv[1] == "--check"
        generator.require_final_inventory()
        assert sys.argv[2] == VALIDATION_NAME
        check(GLOBAL / sys.argv[2])

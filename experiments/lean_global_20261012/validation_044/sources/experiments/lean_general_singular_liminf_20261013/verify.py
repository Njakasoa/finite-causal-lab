#!/usr/bin/env python3
"""Preserve G035 and replay the reviewed singular-IG liminf extension."""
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
SCOPE_PATH = SESSION / "scope.json"
MANIFEST_PATH = SESSION / "development_attempt_manifest.json"
VALIDATION_NAME = "validation_036"
read = lambda p: json.loads(p.read_text())
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
BASE = read(BASE_PATH)
PRIOR_PATH = REPO / BASE["previous_validation"]
PRIOR = read(PRIOR_PATH)
SCOPE = read(SCOPE_PATH)
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
STATUS = "PASS_LEAN_GENERAL_SINGULAR_IG_LIMINF"
G035_OPEN_OBLIGATIONS = {
    "FCL-073 general causal normal form, spectral/calendar attainment and identification with robust operational success",
    "Universal singular tangent expansion and singular liminf bounds for arbitrary tensor limits",
    "Unconditional existence of a natural seed A0 for every realizable IG profile",
    "Transport of canonical references to arbitrary high-label configurations and rational density in general constrained feasible classes",
    "Orientation-independent IG transport and all-class canonical period/increment realization",
    "General energy and integer-minimum limits beyond the exact conditional arithmetic ray",
    "FCL-071 historical EC.1 constants and threshold correspondence",
    "Earlier arithmetic, rigidity, Presburger, minimal-field, weighted-normalization and historical obligations",
    "External primary-literature audit and novelty assessment",
}
PB_KEY = "lean_global_20261012_generate_general_pb_return_audit"
PB_PRIOR_PATH = GLOBAL / "validation_028/verification.json"
PB_SNAPSHOT = (GLOBAL / "validation_028/sources/experiments/lean_global_20261012/"
               "generate_general_pb_return_audit.py")


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


generator = load_module("general_singular_ig_liminf_generator",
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
    assert sha(PRIOR_PATH) == BASE["previous_validation_sha256"]
    assert sha(SESSION / "registry_before.json") == BASE["registry_sha256"]
    assert len(PRIOR["source_sha256"]) == BASE["previous_inputs"] == 695
    assert len(PRIOR["builds"]) == BASE["preserved_compiled_modules"] == 381
    assert PRIOR["audited_declarations"] == BASE["audited_declarations"] == 2456
    assert len(PRIOR["generation"]) == 42
    assert len(BASE["preserved_manuscript_artifacts"]) == 20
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
    assert subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip() == BASE["base_commit"]
    pb_snapshot()


def prior_artifacts():
    assert len(PRIOR["builds"]) == 381
    assert PRIOR["audited_declarations"] == 2456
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
    expected_modules = set(NEW_PROOFS) | {"DegreeSix." + generator.AUDIT}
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
        if d["module"] in NEW_PROOFS and d["returncode"] == 0:
            module_path = ROOT / (d["module"].replace(".", "/") + ".lean")
            if sha(module_path) == d["source_sha256"]:
                latest[d["module"]] = (p, d)
    assert set(latest) == set(NEW_PROOFS), sorted(set(NEW_PROOFS) - set(latest))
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
        MANIFEST_PATH, PB_PRIOR_PATH, PB_SNAPSHOT,
    ])
    scope = read(SCOPE_PATH)
    assert scope["status"] == "SINGULAR_IG_LIMINF"
    assert scope["proof_modules"] == list(generator.PROOFS)
    assert scope["fcl073_full_claim_closed"] is False
    assert scope["fcl075_full_claim_closed"] is False
    assert scope["goal_complete"] is False
    assert G035_OPEN_OBLIGATIONS <= set(scope["remaining_obligations"])
    assert scope["finite_energy_upper_bound"] is False
    assert scope["full_singular_limit"] is False
    assert scope["universal_normalized_test_limit"] is True
    assert scope["finite_cluster_lower_bound"] is True
    assert scope["infinite_energy_divergence"] is True
    assert scope["gh_exact_raccord_completed"] is True
    assert scope["novelty_established"] is False
    assert scope["new_primary_literature_audit"] is False
    assert scope["external_publication"] is False
    assert scope["baseline"]["previous_inputs_preserved"] == 695
    assert scope["baseline"]["previous_compiled_modules_preserved"] == 381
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
    assert max(ids) == 35
    folder = GLOBAL / VALIDATION_NAME
    folder.mkdir()
    for p, h in frozen.items():
        dest = folder / "sources" / p
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO / p, dest)
        assert sha(dest) == h
    runner = load_module("followthrough_runner", ROOT / "verify.py")
    commands = {name: list(d["command"]) for name, d in PRIOR["generation"].items()}
    assert len(commands) == 42 and PB_KEY in commands
    commands[PB_KEY] = ["python3", "-B", str(PB_SNAPSHOT), "--check"]
    commands["general_singular_ig_liminf_generate_audit"] = [
        "python3", "-B", str(SESSION / "generate_audit.py"), "--check"
    ]
    assert len(commands) == 43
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
    print("PASS: 381 G035 modules and 695 prior inputs preserved", flush=True)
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
        preserved_compiled_modules=381,
        previous_milestone_inputs_preserved=695,
        freshly_recompiled_modules=len(NEW),
        elapsed_seconds=elapsed,
        replay_batches=[{"modules": len(NEW), "elapsed_seconds": fresh_seconds}],
        preserved_baseline_replay_batches=PRIOR["replay_batches"],
        verification_kind="PRESERVED_G035_AND_FRESH_SINGULAR_IG_LIMINF_REPLAY",
        old_dynamic_generator_checked_against_frozen_snapshot=str(
            PB_SNAPSHOT.relative_to(REPO)),
        old_dynamic_generator_sha256=sha(PB_SNAPSHOT),
        general_singular_ig_liminf_scope=scope,
        remaining_obligations=scope["remaining_obligations"],
        full_historical_arithmetic_claims_closed=False,
        goal_complete=False,
        manuscript_versions_0_2_through_0_11_preserved=True,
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
    assert report["source_sha256"] == inputs()
    scope = read(SCOPE_PATH)
    assert report["general_singular_ig_liminf_scope"] == scope
    assert report["remaining_obligations"] == scope["remaining_obligations"]
    assert set(report["builds"]) == set(MODULES)
    assert set(report["axiom_audit"]) == set(PRIOR["axiom_audit"]) | set(NAMES)
    assert all(set(a) <= ALLOWED for a in report["axiom_audit"].values())
    assert report["audited_declarations"] == 2456 + len(NAMES)
    assert report["new_audited_declarations"] == len(NAMES)
    assert report["freshly_recompiled_modules"] == len(NEW)
    assert report["preserved_compiled_modules"] == 381
    assert report["previous_milestone_inputs_preserved"] == 695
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
        set(PRIOR["generation"]) | {"general_singular_ig_liminf_generate_audit"})
    assert len(report["generation"]) == 43
    for name, d in PRIOR["generation"].items():
        if name != PB_KEY:
            assert report["generation"][name]["command"] == d["command"]
    assert report["generation"]["general_singular_ig_liminf_generate_audit"]["command"] == [
        "python3", "-B", str(SESSION / "generate_audit.py"), "--check"]
    found = {}
    for module in MODULES:
        found.update(axioms(
            (folder / (module.replace(".", "_") + ".log")).read_text()))
    assert found == report["axiom_audit"]
    assert sum(batch["modules"] for batch in report["replay_batches"]) == len(NEW)
    assert report["manuscript_versions_0_2_through_0_11_preserved"] is True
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


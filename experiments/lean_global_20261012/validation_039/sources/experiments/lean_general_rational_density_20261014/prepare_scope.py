#!/usr/bin/env python3
"""Prepare the G039 review scope after the owner authorizes the workflow.

The final source and review inventories are recorded below. Scope freezing
remains explicitly gated until the owner signals the next step.
"""
from pathlib import Path
import hashlib
import importlib.util
import json
import re

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
ROOT = REPO / "formal/degree_six"
GLOBAL = REPO / "experiments/lean_global_20261012"
BASE_PATH = SESSION / "baseline.json"
BASE = json.loads(BASE_PATH.read_text())
EXPECTED_BASELINE_SHA256 = "48dbe530a3142e85a3e8cd0974804ae6a602d8c23afd5ddccfd880e1ebe3ebbf"
EXPECTED_REGISTRY_SHA256 = "9bf789d46c39c8f88be1b90ca10ffbb7e390d5db7344858039818f5ea8b8e8b2"
PRIOR_PATH = REPO / BASE["previous_validation"]
INTEGRITY_PATH = REPO / BASE["previous_final_integrity"]
SCOPE_PATH = SESSION / "scope.json"
MANIFEST_PATH = SESSION / "development_attempt_manifest.json"

STATUS = "PASS_LEAN_GENERAL_RATIONAL_DENSITY_AND_CLASS_LIMIT"
SCOPE_KEY = "general_rational_density_class_limit_scope"

ANNOUNCED_NOTES = (
    "initial_rational_density_review.md",
    "rational_density_scope.md",
    "amgm_localization_scope.md",
    "ig_upper_scope.md",
    "positive_approximation_scope.md",
    "maximizer_norm_upper_scope.md",
    "class_upper_scope.md",
    "class_limit_scope.md",
    "class_limit_independent_review.md",
    "final_research_review.md",
)
FINAL_REVIEWED_NOTES = ANNOUNCED_NOTES
FINAL_REVIEWED_METADATA = (
    "reviewed_inventory.json",
    "service_incidents.json",
)
FINAL_CONSULTATION_ARTIFACTS = (
    "experiments/claude_general_maximizer_normalization_abstract_20261014/prepared_command.json",
    "experiments/claude_general_maximizer_normalization_abstract_20261014/prompt.txt",
    "experiments/claude_general_maximizer_normalization_abstract_20261014/response.md",
    "experiments/claude_general_maximizer_normalization_abstract_20261014/result.json",
    "experiments/claude_general_maximizer_normalization_abstract_20261014/root_review.md",
    "experiments/claude_general_maximizer_normalization_abstract_20261014/luna_review.md",
    "experiments/claude_general_maximizer_normalization_abstract_20261014/run.json",
    "experiments/claude_general_maximizer_normalization_abstract_20261014/stderr.log",
)
FINAL_REQUIRED_PUBLIC_DECLARATIONS = (
    "DegreeSix.RationalAffine.exists_retraction_sequence",
    "DegreeSix.RationalAffine.nonnegative_affine_fiber_sequence",
    "DegreeSix.GeneralTensor.gh_ig_rational_density_sequence",
    "DegreeSix.GeneralTensor.gh_ig_rational_density_relative_approx",
    "DegreeSix.GeneralTensor.gh_ig_rational_energy_density_sequence",
    "DegreeSix.GeneralTensor.gh_ig_positive_rational_energy_approx",
    "DegreeSix.GeneralTensor.gh_row_maximizer_q4_of_positive_limit",
    "DegreeSix.GeneralTensor.admissible_normalized_amplitude_representation",
    "DegreeSix.GeneralTensor.weighted_center_limit_centered",
    "DegreeSix.GeneralTensor.singular_ig_true_norm_eventual_upper",
    "DegreeSix.GeneralTensor.gh_norm_eventual_upper_from_positive_limit",
    "DegreeSix.GeneralTensor.gh_uniform_class_seed_rational_recovery",
    "DegreeSix.GeneralTensor.gh_global_class_variational_limit_regular",
    "DegreeSix.GeneralTensor.gh_global_class_variational_limit_exceptional",
    "DegreeSix.GeneralTensor.gh_global_class_variational_limit",
)
SCOPE_FREEZE_AUTHORIZED = True

sha = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
read = lambda path: json.loads(path.read_text())
write = lambda path, data: path.write_text(
    json.dumps(data, ensure_ascii=False, indent=2) + "\n"
)

spec = importlib.util.spec_from_file_location(
    "general_rational_density_class_limit_generator", SESSION / "generate_audit.py"
)
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)

PB_KEY = "lean_global_20261012_generate_general_pb_return_audit"
PB_PRIOR_PATH = GLOBAL / "validation_028/verification.json"
PB_SNAPSHOT = (
    GLOBAL / "validation_028/sources/experiments/lean_global_20261012/"
    "generate_general_pb_return_audit.py"
)


def require_final_scope_inventory():
    modules = g.require_final_inventory()
    assert len(FINAL_REVIEWED_NOTES) == len(set(FINAL_REVIEWED_NOTES))
    assert len(FINAL_REQUIRED_PUBLIC_DECLARATIONS) == len(
        set(FINAL_REQUIRED_PUBLIC_DECLARATIONS)
    )
    inventory = read(SESSION / "reviewed_inventory.json")
    assert tuple(inventory["proof_modules"]) == modules
    assert inventory["public_theorems"] == g.FINAL_PUBLIC_DECLARATION_COUNT == 80
    assert sum(inventory["counts"].values()) == 80
    assert len(inventory["declarations"]) == 80
    assert set(FINAL_REQUIRED_PUBLIC_DECLARATIONS) <= set(inventory["declarations"])
    assert set(g.names()) == set(inventory["declarations"])
    for path, digest in inventory["sources_sha256"].items():
        assert sha(REPO / path) == digest, path


def axioms(log):
    items = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", log)
    items += [(name, "") for name in
              re.findall(r"'([^']+)' does not depend on any axioms", log)]
    return {
        name: sorted(axiom.strip() for axiom in used.split(",") if axiom.strip())
        for name, used in items
    }


def check_attempts():
    require_final_scope_inventory()
    final_modules = set(g.require_final_inventory())
    allowed = {
        "DegreeSix." + module
        for module in set(g.ANNOUNCED_PROOFS)
        | set(g.CONDITIONAL_REVIEWED_PROOFS)
        | final_modules
    } | {"DegreeSix." + g.AUDIT}
    attempts = sorted(SESSION.glob("*_attempt_[0-9]*.json"))
    stems = {path.with_suffix("") for path in attempts}
    for suffix in (".lean", ".log"):
        companions = set(SESSION.glob(f"*_attempt_[0-9]*{suffix}"))
        assert companions == {path.with_suffix(suffix) for path in stems}, suffix

    files = {}
    latest = {}
    successes = 0
    attempt_records = []
    for path in attempts:
        data = read(path)
        stem = path.with_suffix("")
        source = stem.with_suffix(".lean")
        log = stem.with_suffix(".log")
        assert source.exists() and log.exists(), path.name
        assert sha(source) == data["source_sha256"], path.name
        assert sha(log) == data["log_sha256"], path.name
        assert data.get("source_unchanged_during_compilation") is True, path.name
        assert data["timeout_seconds"] == 540 and data["elapsed_seconds"] < 550
        assert data["module"] in allowed, (path.name, data.get("module"))
        snapshot = REPO / data["source_snapshot"]
        assert snapshot.resolve() == source.resolve(), path.name
        successes += data["returncode"] == 0
        for artifact in (path, source, log):
            files[str(artifact.relative_to(REPO))] = sha(artifact)
        attempt_records.append({
            "file": str(path.relative_to(REPO)),
            "module": data["module"],
            "returncode": data["returncode"],
            "elapsed_seconds": data["elapsed_seconds"],
            "timeout_seconds": data["timeout_seconds"],
            "source_sha256": data["source_sha256"],
            "source_snapshot": data["source_snapshot"],
            "source_unchanged_during_compilation":
                data["source_unchanged_during_compilation"],
            "log_sha256": data["log_sha256"],
        })
        active = ROOT / (data["module"].replace(".", "/") + ".lean")
        if data["returncode"] == 0 and active.exists() and sha(active) == data["source_sha256"]:
            latest[data["module"]] = (path, data)

    required_attempt_modules = {
        "DegreeSix." + module for module in final_modules
    } | {"DegreeSix." + g.AUDIT}
    assert required_attempt_modules <= set(latest), sorted(
        required_attempt_modules - set(latest)
    )
    for module in required_attempt_modules:
        path, data = latest[module]
        log = path.with_suffix(".log").read_text()
        assert data["source_unchanged_during_compilation"] is True
        assert data["returncode"] == 0
        assert "warning:" not in log and "error:" not in log, module

    manifest = {
        "status": "ALL_LOCAL_ATTEMPTS_ARCHIVED_SOURCE_UNCHANGED",
        "counts": {
            "attempts": len(attempts),
            "successes": successes,
            "failed_or_timed_out_attempts": len(attempts) - successes,
            "files": len(files),
        },
        "attempts": attempt_records,
        "files_sha256": files,
    }
    write(MANIFEST_PATH, manifest)
    return manifest


def preserve_baseline():
    assert sha(BASE_PATH) == EXPECTED_BASELINE_SHA256
    assert BASE["registry_sha256"] == EXPECTED_REGISTRY_SHA256
    assert sha(PRIOR_PATH) == BASE["previous_validation_sha256"]
    assert sha(INTEGRITY_PATH) == BASE["previous_final_integrity_sha256"]
    assert len(BASE["preserved_manuscript_artifacts"]) == 28
    assert len(BASE["preserved_manuscript_verification_artifacts"]) == 155
    assert len(BASE["preserved_scratch_artifacts"]) == 63
    assert len(BASE["preserved_finalization_artifacts"]) == 16

    prior = read(PRIOR_PATH)
    integrity = read(INTEGRITY_PATH)
    assert len(prior["source_sha256"]) == BASE["previous_inputs"] == 1117
    assert len(prior["builds"]) == BASE["preserved_compiled_modules"] == 421
    assert prior["audited_declarations"] == BASE["audited_declarations"] == 2681
    assert len(prior["generation"]) == BASE["prior_generators"] == 45
    assert integrity["math_validation_sha256"] == sha(PRIOR_PATH)
    assert integrity["goal_status"] == "active" and integrity["goal_complete"] is False
    assert integrity["fcl073_full_claim_closed"] is False
    assert integrity["fcl075_full_claim_closed"] is False
    prior_pb = read(PB_PRIOR_PATH)
    pb_source_rel = (
        "experiments/lean_global_20261012/generate_general_pb_return_audit.py"
    )
    assert sha(PB_SNAPSHOT) == prior_pb["source_sha256"][pb_source_rel]
    assert prior["generation"][PB_KEY]["command"] == [
        "python3", "-B", str(PB_SNAPSHOT), "--check"
    ]

    registry = read(SESSION / "registry_before.json")
    assert len(registry["formal_verifications"]) == 40
    assert sha(SESSION / "registry_before.json") == BASE["registry_sha256"]
    assert (REPO / "reports/claims.json").read_bytes() == (
        SESSION / "registry_before.json"
    ).read_bytes()
    for path, digest in prior["source_sha256"].items():
        assert sha(REPO / path) == digest, path
        assert sha(PRIOR_PATH.parent / "sources" / path) == digest, path
    for key in (
        "preserved_manuscript_artifacts",
        "preserved_manuscript_verification_artifacts",
        "preserved_scratch_artifacts",
        "preserved_finalization_artifacts",
    ):
        for path, digest in BASE[key].items():
            assert sha(REPO / path) == digest, path
    return prior, integrity


def main():
    require_final_scope_inventory()
    if not SCOPE_FREEZE_AUTHORIZED:
        raise RuntimeError(
            "G039 scope freeze remains gated pending the owner's signal."
        )
    prior, integrity = preserve_baseline()
    proof_modules = g.ordered_modules()
    declarations = set(g.names())
    assert len(declarations) == g.FINAL_PUBLIC_DECLARATION_COUNT
    assert set(FINAL_REQUIRED_PUBLIC_DECLARATIONS) <= declarations
    assert (ROOT / "DegreeSix" / (g.AUDIT + ".lean")).read_text() == g.source_text()

    manifest = check_attempts()
    required = [
        ROOT / "DegreeSix" / (module + ".lean") for module in proof_modules
    ] + [
        ROOT / "DegreeSix" / (g.AUDIT + ".lean"),
        SESSION / "baseline.json",
        SESSION / "registry_before.json",
        SESSION / "compile.py",
        SESSION / "generate_audit.py",
        SESSION / "prepare_scope.py",
        SESSION / "verify.py",
        PRIOR_PATH,
        INTEGRITY_PATH,
        PB_PRIOR_PATH,
        PB_SNAPSHOT,
        SESSION / MANIFEST_PATH.name,
    ] + [SESSION / name for name in FINAL_REVIEWED_NOTES]
    required += [SESSION / name for name in FINAL_REVIEWED_METADATA]
    required += [REPO / path for path in FINAL_CONSULTATION_ARTIFACTS]
    required += [REPO / path for path in manifest["files_sha256"]]
    missing = [str(path) for path in required if not path.exists()]
    assert not missing, missing

    reviewed = list(required)
    reviewed += [
        REPO / path
        for key in (
            "preserved_manuscript_artifacts",
            "preserved_manuscript_verification_artifacts",
            "preserved_scratch_artifacts",
            "preserved_finalization_artifacts",
        )
        for path in BASE[key]
    ]
    reviewed = sorted(set(reviewed))
    scope = {
        "status": STATUS,
        "scope_key": SCOPE_KEY,
        "date": "2026-10-14",
        "proof_modules": proof_modules,
        "audit_module": g.AUDIT,
        "required_public_declarations": sorted(FINAL_REQUIRED_PUBLIC_DECLARATIONS),
        "public_declaration_count": g.FINAL_PUBLIC_DECLARATION_COUNT,
        "reviewed_source_sha256": {
            str(path.relative_to(REPO)): sha(path) for path in reviewed
        },
        "reviewed_notes": [
            str((SESSION / name).relative_to(REPO))
            for name in FINAL_REVIEWED_NOTES
        ],
        "reviewed_metadata": [
            str((SESSION / name).relative_to(REPO))
            for name in FINAL_REVIEWED_METADATA
        ],
        "reviewed_consultation_artifacts": list(FINAL_CONSULTATION_ARTIFACTS),
        "baseline": {
            "previous_validation": str(PRIOR_PATH.relative_to(REPO)),
            "previous_validation_sha256": sha(PRIOR_PATH),
            "previous_final_integrity": str(INTEGRITY_PATH.relative_to(REPO)),
            "previous_final_integrity_sha256": sha(INTEGRITY_PATH),
            "previous_inputs_preserved": 1117,
            "previous_compiled_modules_preserved": 421,
            "previous_audited_declarations": 2681,
            "manuscript_artifacts_preserved": 28,
            "manuscript_verification_artifacts_preserved": 155,
            "scratch_artifacts_preserved": 63,
            "finalization_artifacts_preserved": 16,
            "prior_generator_count": 45,
            "registry_formal_verifications": 40,
            "registry_sha256": BASE["registry_sha256"],
        },
        "claims": {
            "rational_density_all_feasible_ig_fibers_formalized": True,
            "same_fiber_same_zero_support_preserved": True,
            "ereal_energy_convergence_for_all_feasible_targets_formalized": True,
            "regular_positive_localization_majorants_formalized": True,
            "general_true_integer_minimum_limit_proved": True,
            "classwise_true_integer_minimum_limit_proved": True,
            "class_upper_limit_included_without_compilation_and_review": False,
            "class_limit_included_after_compilation_and_independent_review": True,
            "unrestricted_cross_residue_limit_asserted": False,
            "fcl073_full_claim_closed": False,
            "fcl075_full_claim_closed": False,
            "goal_complete": False,
            "novelty_established": False,
            "external_publication": False,
        },
        "domain": (
            "The rational-density and extended-real energy-convergence theorems "
            "apply to every fixed feasible ghIGLimitFeasible fiber, preserving "
            "all rational affine constraints and the exact zero support. The "
            "regular maximizer majorants apply only under their stated uniform "
            "profile, positive dominant-support and central-activity hypotheses. "
            "The compiled ClassUpper/Limit theorems prove a true integer minimum "
            "gap limit along every divergent sequence eventually in any residue "
            "class of a common valid period; the limit values for different "
            "residues are not asserted equal. The scope does not claim universal "
            "finiteness of the IG energy, a limit across arbitrary alternating "
            "residues, or the complete FCL-075 claim."
        ),
        "remaining_obligations": [
            "FCL-075 complete kernel criterion and pseudoinverse construction remain open.",
            "Classification and positivity of obstructive classes, and limiting constants of inverse-power deficits, remain open; the previous inverse-power bounds remain preserved.",
            "The correspondences between D6 and general settings, and the operational consequences, remain open.",
            "FCL-073 causal normal form remains open.",
            "FCL-071 obligations remain open: EC1; NP53.2–6; height; Presburger; minimal field; and weighted requirements.",
            "Direct recovery for irrational targets may still be useful and remains distinct from the closed integer-gap limsup and class-limit result.",
            "Primary-source audit and novelty assessment remain open.",
        ],
        "attempt_manifest": {
            "path": str(MANIFEST_PATH.relative_to(REPO)),
            "counts": manifest["counts"],
        },
    }
    write(SCOPE_PATH, scope)
    print(json.dumps({
        "status": STATUS,
        "proof_modules": len(proof_modules),
        "public_declarations": len(declarations),
        "scope_key": SCOPE_KEY,
        "scope_sha256": sha(SCOPE_PATH),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()

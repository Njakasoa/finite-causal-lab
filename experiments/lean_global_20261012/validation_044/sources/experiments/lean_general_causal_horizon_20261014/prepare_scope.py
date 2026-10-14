#!/usr/bin/env python3
"""Prepare and freeze G041 only after owner acceptance of the final scope."""
from pathlib import Path
import hashlib
import importlib.util
import json
import re

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
FORMAL = REPO / "formal/degree_six"
BASELINE_SHA256 = "765d97f9b6133d773027f32f4d03e2e714d86fc3f372bbb0499597fa4adc7236"
SCOPE_FREEZE_AUTHORIZED = True
FINAL_INVENTORY_CONFIRMED = True
FINAL_SCOPE_CLAIMS_CONFIRMED = True
STATUS = "PASS_LEAN_GENERAL_CAUSAL_HORIZON_MINIMAX"
SCOPE_KEY = "general_causal_horizon_minimax_scope"
REQUIRED_PUBLIC_NAMES = None
FINAL_CLAIMS = {
    "finite_causal_machine_model_formalized": True,
    "general_causal_minimax_inverse_power_formula_formalized": True,
    "common_machine_attainment_for_all_priors_and_behavioral_policies_formalized": True,
    "supremum_over_all_preparation_laws_formalized": True,
    "calendar_spectral_attainment_and_integer_realization_formalized": True,
    "d6_tensor_minima_and_scalar_identification_formalized": True,
    "modular_class_limits_and_eventual_inverse_power_bounds_formalized": True,
    "general_kernel_rationalization_closed": False,
    "general_private_seed_reduction_closed": False,
    "general_history_and_antecedence_obligations_closed": False,
    "fcl073_full_claim_closed": False,
    "fcl075_full_claim_closed": False,
    "goal_complete": False,
    "novelty_established": False,
    "external_publication": False,
}
DOMAIN_DESCRIPTION = (
    "The finite causal machine model is defined for every natural horizon T: "
    "at each round the policy chooses an action before the joint observation/state "
    "transition, and the simulator has exactly Fin m states. The terminal "
    "operational minimax and spectral formula cover m>0, T≥2, and finite "
    "label/action sets with |L|=m*q+r>0 and 0≤r<m; the response L→A→L admits "
    "a neutral action a0 with response(i,a0)=i. This minimax takes the infimum "
    "over one common machine and the supremum over all preparation laws and "
    "behavioral adaptive policies; a separate theorem identifies this with the "
    "point-preparation supremum for each fixed machine. Controlled transcript "
    "domination already covers arbitrary finite observation spaces. The final "
    "bridge identifies the D6 tensor and scalar quantities and transfers the same "
    "classwise limits to the modular operational success problem."
)
REMAINING_OBLIGATIONS = (
    "G040 FCL-071 historical/antecedence obligations and the NP53.2–NP53.6 items remain open",
    "general stochastic-kernel rationalization and direct recovery for irrational kernels remain open",
    "reduction of general private persistent tester seeds to behavioral policies remains open",
    "additional history, memory, and precedence variants remain open",
    "height bounds, Presburger classification, and minimal-field questions remain open",
    "weighted requirements and historical correspondences of energy/profile notions remain open",
    "the machine model allows T=0 and T=1, but the terminal spectral identity and attainment cover only T≥2",
    "state budgets of at most m, including padding exact-state arguments, remain open",
    "minimax extensions beyond L-indexed observations or without a neutral action remain open; controlled domination for other finite observation spaces is already established",
    "primary-source priority audit before any novelty claim remains open",
)
VALIDATION_NAME = "validation_041"
PROTECTED_HISTORICAL_COUNT = 4976

# All reviews that establish this scope are frozen as inputs. The manuscript
# draft is pinned separately through its source-check preflight, without
# requiring the post-G041 root release.
REQUIRED_REVIEWS = (
    "experiments/lean_general_causal_horizon_20261014/reviews/luna_contract.md",
    "experiments/lean_general_causal_horizon_20261014/reviews/luna_claude.md",
    "experiments/lean_general_causal_horizon_20261014/reviews/root_research_review.md",
    "experiments/lean_general_causal_horizon_20261014/reviews/luna_final_research_review.md",
)
CONSULTATION_DIRECTORY = "experiments/claude_general_causal_normal_form_abstract_20261014"
MANUSCRIPT_DIRECTORY = "experiments/manuscript_general_causal_horizon_sync_20261014"
MANUSCRIPT_DRAFT = "manuscripts/degree_six/main_v0_18_draft.tex"
MANUSCRIPT_PREFLIGHT = MANUSCRIPT_DIRECTORY + "/draft_preflight.json"
MANUSCRIPT_ROOT_RELEASE = MANUSCRIPT_DIRECTORY + "/root_release.json"
MANUSCRIPT_PREFLIGHT_STATUS = "DRAFT_SOURCE_CHECKED_G041_RELEASE_PENDING"
FINAL_INVENTORY_ACCEPTANCE = HERE / "final_inventory_acceptance.json"
FINAL_INVENTORY_ACCEPTANCE_SHA256 = "66c13fef197b453bf713b2498590f03c4b4b041a6bb11a59cc5e82591b50a7c6"
MANDATORY_CONSULTATION_FILES = {
    "prompt.txt", "prepared_command.json", "result.json",
    "response.md", "stderr.log", "run.json", "root_review.md", "luna_review.md",
}
MUTABLE_SESSION_NOTES = {
    "experiments/lean_general_causal_horizon_20261014/notes/session.md",
    "experiments/lean_general_causal_horizon_20261014/notes/model_sol.md",
}

GENERATOR_SPEC = importlib.util.spec_from_file_location(
    "g041_scope_generator", HERE / "generate_audit.py"
)
generator = importlib.util.module_from_spec(GENERATOR_SPEC)
GENERATOR_SPEC.loader.exec_module(generator)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def manuscript_preflight_inputs():
    """Validate the pre-G041 draft pin without reading the later root release."""
    draft = REPO / MANUSCRIPT_DRAFT
    preflight_path = REPO / MANUSCRIPT_PREFLIGHT
    assert draft.is_file() and preflight_path.is_file(), (
        "The manuscript 0.18 draft and its recorded source preflight are required."
    )
    preflight = read(preflight_path)
    assert preflight["status"] == MANUSCRIPT_PREFLIGHT_STATUS
    assert preflight["draft"] == MANUSCRIPT_DRAFT
    assert preflight["draft_sha256"] == sha(draft)
    pipeline = preflight["pipeline_inputs_sha256"]
    assert isinstance(pipeline, dict) and pipeline
    assert MANUSCRIPT_ROOT_RELEASE not in pipeline
    assert all(Path(path).name != "root_release.json" for path in pipeline)
    for relative, digest in pipeline.items():
        source = REPO / relative
        try:
            source.resolve().relative_to(REPO.resolve())
        except ValueError as exc:
            raise AssertionError(f"manuscript pipeline input escapes repository: {relative}") from exc
        assert source.is_file() and sha(source) == digest, relative
    return {
        "draft": MANUSCRIPT_DRAFT,
        "draft_sha256": sha(draft),
        "preflight": MANUSCRIPT_PREFLIGHT,
        "preflight_sha256": sha(preflight_path),
        "pipeline_inputs_sha256": pipeline,
    }


def require_accepted_inventory(modules, declarations):
    assert FINAL_INVENTORY_ACCEPTANCE_SHA256 is not None, (
        "Pin the final root inventory receipt SHA-256 before preparing G041."
    )
    receipt_path = FINAL_INVENTORY_ACCEPTANCE
    assert receipt_path.is_file() and sha(receipt_path) == FINAL_INVENTORY_ACCEPTANCE_SHA256
    receipt = read(receipt_path)
    assert receipt["status"] == "ROOT_ACCEPTED_COMPILED_RESEARCH_INVENTORY_PENDING_INDEPENDENT_REVIEW_AND_G041"
    assert receipt["proof_modules"] == modules
    assert receipt["public_declarations"] == len(declarations)
    assert receipt["expected_global_modules"] == len(read(HERE / "baseline.json")["previous_builds"]) + len(modules) + 1
    assert receipt["expected_global_audited_declarations"] == (
        read(HERE / "baseline.json")["previous_audited_declarations"] + len(declarations)
    )
    assert receipt["expected_fresh_modules"] == len(modules) + 1
    assert receipt["goal_complete"] is False
    assert receipt["fcl073_full_claim_closed"] is False
    assert receipt["fcl075_full_claim_closed"] is False
    assert receipt["novelty_established"] is False
    assert receipt["external_publication"] is False
    provisional = receipt["previous_provisional_inventory"]
    assert provisional["path"] == "experiments/lean_general_causal_horizon_20261014/root_inventory_acceptance.json"
    assert sha(REPO / provisional["path"]) == provisional["sha256"]
    current_sources = {
        "formal/degree_six/DegreeSix/" + module + ".lean": sha(
            FORMAL / "DegreeSix" / (module + ".lean")
        )
        for module in modules
    }
    assert receipt["sources_sha256"] == current_sources
    actual_counts = {
        module: len(re.findall(
            r"^\s*(?:theorem|lemma)\s+",
            generator.strip_comments((FORMAL / "DegreeSix" / (module + ".lean")).read_text()),
            re.M,
        ))
        for module in modules
    }
    assert receipt["counts"] == actual_counts
    assert sum(actual_counts.values()) == len(declarations)
    assert set(receipt["clean_compile_records"]) == set(modules)
    empty_sha = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
    for module, record in receipt["clean_compile_records"].items():
        report_path = REPO / record["path"]
        assert sha(report_path) == record["sha256"]
        report = read(report_path)
        source_path = FORMAL / "DegreeSix" / (module + ".lean")
        snapshot = REPO / report["source_snapshot"]
        log_path = report_path.with_suffix(".log")
        log = log_path.read_text()
        assert report["module"] == "DegreeSix." + module
        assert report["returncode"] == 0 and report["source_unchanged_during_compilation"] is True
        assert report["source_sha256"] == current_sources[
            "formal/degree_six/DegreeSix/" + module + ".lean"
        ] == sha(source_path) == sha(snapshot)
        assert report["log_sha256"] == empty_sha == sha(log_path)
        assert "warning:" not in log and "error:" not in log


def require_final_scope_inputs():
    if not SCOPE_FREEZE_AUTHORIZED:
        raise RuntimeError("G041 scope freeze is owner-gated and currently disabled.")
    if not FINAL_INVENTORY_CONFIRMED or not FINAL_SCOPE_CLAIMS_CONFIRMED:
        raise RuntimeError("G041 inventory and scope claims are still provisional.")
    if any(value is None for value in (
        STATUS, SCOPE_KEY, FINAL_CLAIMS,
        DOMAIN_DESCRIPTION, REMAINING_OBLIGATIONS,
    )):
        raise RuntimeError("Fill all owner-approved G041 scope constants first.")
    generator.ordered_modules()
    generator.names()
    assert sha(HERE / "baseline.json") == BASELINE_SHA256
    assert not (HERE / "scope.json").exists(), "G041 scope is immutable after freeze"
    assert not (HERE / "development_attempt_manifest.json").exists()
    assert not (HERE / "reviewed_inventory.json").exists()
    base = read(HERE / "baseline.json")
    prior = REPO / base["previous_validation"]
    integrity = REPO / base["previous_final_integrity"]
    assert sha(prior) == base["previous_validation_sha256"]
    assert sha(integrity) == base["previous_final_integrity_sha256"]
    assert sha(HERE / "registry_before.json") == base["previous_registry_sha256"]
    assert (REPO / "reports/claims.json").read_bytes() == (HERE / "registry_before.json").read_bytes()
    for review in REQUIRED_REVIEWS:
        assert (REPO / review).is_file(), review
    return base


def source_inventory(base, modules, audit_module):
    expected_sources = {
        FORMAL / (module.replace(".", "/") + ".lean")
        for module in base["previous_builds"]
    }
    expected_sources.update(
        FORMAL / "DegreeSix" / (module + ".lean")
        for module in (*modules, audit_module)
    )
    actual_sources = set((FORMAL / "DegreeSix").rglob("*.lean")) | {
        FORMAL / "DegreeSix.lean"
    }
    assert actual_sources == expected_sources, {
        "missing": sorted(str(path) for path in expected_sources - actual_sources),
        "unexpected": sorted(str(path) for path in actual_sources - expected_sources),
    }
    return expected_sources


def archived_attempts(modules, audit_module):
    attempts = sorted(HERE.glob("*_attempt_[0-9]*.json"))
    files, latest, records = {}, {}, []
    allowed = {"DegreeSix." + module for module in (
        set(generator.ANNOUNCED_PROOFS)
        | set(generator.CONDITIONAL_REVIEWED_PROOFS)
        | set(modules)
    )}
    allowed.add("DegreeSix." + audit_module)
    for report_path in attempts:
        report = read(report_path)
        assert report["timeout_seconds"] == 540, report_path.name
        assert report["lean_threads"] == 2, report_path.name
        assert report["elapsed_seconds"] < 550, report_path.name
        assert report["source_unchanged_during_compilation"] is True, report_path.name
        source = report_path.with_suffix(".lean")
        log = report_path.with_suffix(".log")
        assert sha(source) == report["source_sha256"], report_path.name
        assert sha(log) == report["log_sha256"], report_path.name
        assert (REPO / report["source_snapshot"]).resolve() == source.resolve()
        assert report["module"] in allowed, (report_path.name, report.get("module"))
        for item in (report_path, source, log):
            files[str(item.relative_to(REPO))] = sha(item)
        active = FORMAL / (report["module"].replace(".", "/") + ".lean")
        if report["returncode"] == 0 and active.is_file() and sha(active) == report["source_sha256"]:
            latest[report["module"]] = report_path
        records.append(dict(file=str(report_path.relative_to(REPO)), **report))
    required = {"DegreeSix." + module for module in modules}
    required.add("DegreeSix." + audit_module)
    assert required <= set(latest), sorted(required - set(latest))
    for module in required:
        log = latest[module].with_suffix(".log").read_text()
        assert "warning:" not in log and "error:" not in log, module
    counts = {
        "attempts": len(attempts),
        "successes": sum(read(path)["returncode"] == 0 for path in attempts),
        "failed_or_timed_out_attempts": sum(read(path)["returncode"] != 0 for path in attempts),
        "files": len(files),
    }
    manifest = {
        "status": "ALL_LOCAL_ATTEMPTS_ARCHIVED_SOURCE_UNCHANGED",
        "counts": counts,
        "attempts": records,
        "files_sha256": files,
    }
    write(HERE / "development_attempt_manifest.json", manifest)
    return manifest, attempts, files


def main():
    base = require_final_scope_inputs()
    modules = generator.ordered_modules()
    declarations = generator.names()
    audit_module = generator.AUDIT_MODULE
    assert len(declarations) == generator.FINAL_PUBLIC_DECLARATION_COUNT
    require_accepted_inventory(modules, declarations)
    required_public_names = tuple(REQUIRED_PUBLIC_NAMES or declarations)
    assert set(required_public_names) <= set(declarations)
    source_inventory(base, modules, audit_module)

    for relative_path, digest in base["previous_inputs_sha256"].items():
        assert sha(REPO / relative_path) == digest, relative_path

    registry = read(HERE / "registry_before.json")
    assert len(registry["claims"]) == 262
    assert len(registry["formal_verifications"]) == 42

    attempt_manifest, attempts, attempt_files = archived_attempts(modules, audit_module)
    notes = sorted(
        path for path in HERE.rglob("*.md")
        if path.relative_to(REPO).as_posix() != base["session_notes"]
        and path.relative_to(REPO).as_posix() not in MUTABLE_SESSION_NOTES
    )
    for review in REQUIRED_REVIEWS:
        assert REPO / review in notes

    excluded_metadata = {
        "baseline.json", "registry_before.json", "scope.json",
        "development_attempt_manifest.json", "reviewed_inventory.json",
    }
    metadata = sorted(
        path for path in HERE.glob("*.json")
        if "_attempt_" not in path.name and path.name not in excluded_metadata
    )
    consultation_dir = REPO / CONSULTATION_DIRECTORY
    consultation = sorted(path for path in consultation_dir.rglob("*") if path.is_file())
    consultation_names = {path.relative_to(consultation_dir).as_posix() for path in consultation}
    assert MANDATORY_CONSULTATION_FILES <= consultation_names
    manuscript_inputs = manuscript_preflight_inputs()
    manuscript_paths = [
        REPO / manuscript_inputs["draft"],
        REPO / manuscript_inputs["preflight"],
        *(REPO / path for path in manuscript_inputs["pipeline_inputs_sha256"]),
    ]
    source_paths = [
        FORMAL / "DegreeSix" / (module + ".lean") for module in modules
    ]
    reviewed_paths = source_paths + notes + metadata + consultation + manuscript_paths
    reviewed = {str(path.relative_to(REPO)): sha(path) for path in reviewed_paths}
    assert MANUSCRIPT_ROOT_RELEASE not in reviewed

    public_counts = {
        module: len(re.findall(
            r"^\s*(?:theorem|lemma)\s+",
            generator.strip_comments((FORMAL / "DegreeSix" / (module + ".lean")).read_text()),
            re.M,
        ))
        for module in modules
    }
    assert sum(public_counts.values()) == len(declarations)
    inventory = {
        "proof_modules": modules,
        "public_declarations": len(declarations),
        "counts": public_counts,
        "declarations": declarations,
        "sources_sha256": {
            str((FORMAL / "DegreeSix" / (module + ".lean")).relative_to(REPO)):
            sha(FORMAL / "DegreeSix" / (module + ".lean"))
            for module in modules
        },
    }
    write(HERE / "reviewed_inventory.json", inventory)
    reviewed[str((HERE / "reviewed_inventory.json").relative_to(REPO))] = sha(
        HERE / "reviewed_inventory.json"
    )

    baseline_summary = {
        "previous_inputs_preserved": len(base["previous_inputs_sha256"]),
        "previous_compiled_modules_preserved": len(base["previous_builds"]),
        "previous_audited_declarations": base["previous_audited_declarations"],
        "prior_generator_count": len(base["previous_generation"]),
        "manuscript_artifacts_preserved": len(base["preserved_manuscript_artifacts"]),
        "manuscript_verification_artifacts_preserved": len(
            base["preserved_manuscript_verification_artifacts"]
        ),
        "scratch_artifacts_preserved": len(base["preserved_scratch_artifacts"]),
        "finalization_artifacts_preserved": len(base["preserved_finalization_artifacts"]),
        "protected_historical_files_preserved": PROTECTED_HISTORICAL_COUNT,
        "registry_claims": len(registry["claims"]),
        "registry_formal_verifications": len(registry["formal_verifications"]),
    }
    scope = {
        "status": STATUS,
        "scope_key": SCOPE_KEY,
        "date": "2026-10-14",
        "validation": VALIDATION_NAME,
        "proof_modules": modules,
        "audit_module": audit_module,
        "required_public_declarations": list(required_public_names),
        "public_declaration_count": len(declarations),
        "reviewed_source_sha256": reviewed,
        "reviewed_notes": [str(path.relative_to(REPO)) for path in notes],
        "reviewed_metadata": [str(path.relative_to(REPO)) for path in metadata],
        "reviewed_consultation_artifacts": [
            str(path.relative_to(REPO)) for path in consultation
        ],
        "manuscript_preflight": manuscript_inputs,
        "baseline": baseline_summary,
        "claims": FINAL_CLAIMS,
        "attempt_manifest": {
            "path": str((HERE / "development_attempt_manifest.json").relative_to(REPO)),
            "counts": attempt_manifest["counts"],
        },
        "domain": DOMAIN_DESCRIPTION,
        "remaining_obligations": list(REMAINING_OBLIGATIONS),
        "development_attempt_files": sorted(attempt_files),
    }
    write(HERE / "scope.json", scope)
    print(json.dumps({
        "status": "PASS_G041_SCOPE_PREPARED",
        "proof_modules": len(modules),
        "public_declarations": len(declarations),
        "attempts": attempt_manifest["counts"],
        "scope_sha256": sha(HERE / "scope.json"),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()

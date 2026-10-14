#!/usr/bin/env python3
"""Prepared G040 final audit and shared fail-closed checks; no import effects.

Do not execute before the G040 replay, its independent review, the four-script
Luna review, WSL manuscript 0.17 and its independent visual review are complete.
This script never generates proofs, replays Lean, or changes the shared goal.
"""
from pathlib import Path
import hashlib
import json
import subprocess

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
LOT = REPO / "experiments/lean_general_class_positivity_20261014"
GLOBAL = REPO / "experiments/lean_global_20261012"
FORMAL = REPO / "formal/degree_six"
CERT = GLOBAL / "validation_040/verification.json"
MANU = REPO / "experiments/manuscript_general_class_positivity_sync_20261014/verification.json"
REGISTRY = REPO / "reports/claims.json"
BASE = LOT / "baseline.json"
BEFORE = LOT / "registry_before.json"
STATUS = "PASS_LEAN_GENERAL_CLASS_POSITIVITY_INVERSE_POWER_AND_KERNEL"
SCOPE_KEY = "general_class_positivity_inverse_power_kernel_scope"
ENTRY_ID = "LEAN-GENERAL-CLASS-POSITIVITY-INVERSE-POWER-AND-KERNEL-20261014"
BASE_SHA = "79277acee7b6e0e9bb71becfc2de1e30c27818c570fa39cd78450b2bae801fb6"
REGISTRY_BEFORE_SHA = "2d2f09e2ac931cdb8b2a411edf5868cfc3c78cf28c1f5ce88aaeb1992f968f7c"
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
SCRIPTS = ("finalize_registry.py", "update_state.py", "finalize_manuscript.py", "verify_final.py")
STATE_DOCUMENTS = ("README.md", "STATE.md", "RESEARCH_QUESTION.md", "formal/degree_six/README.md")
MANUSCRIPT_PENDING_TEXT = (
    "Les 30 fichiers manuscrits 0.2–0.16 et 201 artefacts de vérification antérieurs sont préservés ; "
    "synchronisation 0.17 en attente du certificat WSL et de la revue visuelle indépendante."
)
PROOF_SHA256 = {
    "GeneralQuadraticEnergy": "89c0465da407db2a658e377c7d12c710c244fda405cd2e48bee84c4e796623a9",
    "GeneralQuadraticPseudoInverse": "4898c81723283b1f033f958bebf2dd29275d35177a20b9228fb461947ed10b52",
    "GeneralTensorIGKernelGeometry": "a953892f16217193eb3fef5e06a61a2463800a2a75607ccbe0029420cdbba8d5",
    "GeneralTensorIGKernelEnergy": "c77d8fe2a5245a466349034be0a7c5a5d4920542ef952c594ae70502ea437027",
    "GeneralTensorIGPseudoInverseEnergy": "6914e77b1006d235a4e24443ae6649d32fd0d0a7817c0fe1ce68c283d38a1bb0",
    "GeneralTensorIGEnergyPositivity": "77374e3499162d77bc0b179ebfd507fbcafc227537532c5382ac19a283e4222d",
    "GeneralTensorGHClassPositivity": "44c581f4e30a7a5b60ba6c3fbfee6445b6e01656514a01f280aabad4886a9ebf",
    "GeneralTensorGHClassZeroRecovery": "38db1286a0f8e56f700e25a74a49cbb8b7efeb502076c8f7242d4fbd4b76734f",
    "GeneralTensorInversePowerLimits": "0d859d04c0e03bff96711aae32da44ecbf756662a6ed7ead2f4f3d3a2bd30dcb",
    "GeneralTensorGHClassConsequences": "78d2c32e4aa4e90f58f39df1a1d87e2305ead0b696127253a2d5e7aa741e4ef7",
    "GeneralTensorGHClassAsymptotics": "20c31bed12444f7c733029d990286940e3f50c842e89e428dae18e9b811b668c",
}
REQUIRED_DECLARATIONS = {
    "DegreeSix.QuadraticEnergy.energy_ne_top_iff_kernel_annihilation",
    "DegreeSix.QuadraticEnergy.normal_pseudo_inverse_penrose",
    "DegreeSix.QuadraticEnergy.normal_pseudo_inverse_projection_products",
    "DegreeSix.QuadraticEnergy.normal_pseudo_inverse_adjoint_products",
    "DegreeSix.GeneralTensor.ig_incidence_zero_iff_support_equalities",
    "DegreeSix.GeneralTensor.ig_profile_energy_ne_top_iff_full_kernel",
    "DegreeSix.GeneralTensor.ig_pseudo_inverse_penrose",
    "DegreeSix.GeneralTensor.ig_profile_energy_pseudo_inverse_dichotomy",
    "DegreeSix.GeneralTensor.ig_profile_pseudo_inverse_maximizers",
    "DegreeSix.GeneralTensor.ig_profile_energy_eq_zero_iff",
    "DegreeSix.GeneralTensor.gh_class_variational_eq_zero_iff_integer_criterion",
    "DegreeSix.GeneralTensor.gh_class_variational_pos_iff_no_integer_criterion",
    "DegreeSix.GeneralTensor.gh_global_class_variational_limit_and_zero_recovery",
    "DegreeSix.GeneralTensor.finite_gh_minima_positive",
    "DegreeSix.GeneralTensor.finite_gh_minimum_inverse_power_limits",
    "DegreeSix.GeneralTensor.gh_global_class_asymptotics",
}
FALSE_CLAIMS = ("unrestricted_cross_residue_limit_asserted", "fcl073_full_claim_closed",
                "fcl075_full_claim_closed", "goal_complete", "novelty_established", "external_publication")
TRUE_SCOPE_CLAIMS = (
    "classwise_true_integer_minimum_limit_preserved", "classwise_inverse_power_constants_formalized",
    "zero_class_iff_actual_zero_seed_formalized", "zero_positive_class_arithmetic_criterion_formalized",
    "eventual_exact_attainment_iff_zero_class_formalized", "one_common_period_for_all_class_conclusions_formalized",
    "full_actual_centered_kernel_finiteness_criterion_formalized", "normal_solution_existence_derived_not_postulated",
    "linear_projected_pseudoinverse_four_penrose_identities_formalized",
    "physical_pseudoinverse_value_and_infinite_dichotomy_formalized",
)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def read(path):
    require(path.is_file(), f"Required evidence missing: {path}")
    return json.loads(path.read_text())


def sha(path):
    require(path.is_file(), f"Required artifact missing: {path}")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def repo_file(relative):
    path = (REPO / relative).resolve()
    require(path.is_relative_to(REPO.resolve()), f"Path outside repository: {relative}")
    return path


def hashes(mapping):
    require(isinstance(mapping, dict), "Expected an artifact hash mapping")
    for relative, digest in mapping.items():
        require(sha(repo_file(relative)) == digest, f"Artifact changed: {relative}")


def write_json(path, data, *, new=False):
    require(path.resolve().is_relative_to(REPO.resolve()), "Write outside repository")
    require(not new or not path.exists(), f"Immutable output already exists: {path}")
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def check_script_review():
    review = read(HERE / "review_finalization_scripts.json")
    require(review["status"] == "PASS_G040_FINALIZATION_SCRIPTS_REVIEW", "Script review not accepted")
    require(review["independent"] is True and "luna" in review["reviewer"].lower(), "Luna review required")
    actual = {str((HERE / name).relative_to(REPO)): sha(HERE / name) for name in SCRIPTS}
    require(review["scripts_sha256"] == actual, "Scripts differ from the independent review")
    note = HERE / "review_finalization_scripts.md"
    require(review["review_sha256"] == sha(note) and bool(note.read_text().strip()), "Script review text changed")
    require(review["blocking_findings"] == [], "Blocking script-review findings remain")
    return review


def check_math():
    require(sha(BASE) == BASE_SHA and sha(BEFORE) == REGISTRY_BEFORE_SHA, "G039 baseline changed")
    base, before, r = read(BASE), read(BEFORE), read(CERT)
    prior_path = repo_file(base["previous_validation"])
    final_path = repo_file(base["previous_final_integrity"])
    require(sha(prior_path) == base["previous_validation_sha256"], "G039 certificate changed")
    require(sha(final_path) == base["previous_final_integrity_sha256"], "G039 final integrity changed")
    prior, previous_final = read(prior_path), read(final_path)
    require(prior["status"] == "PASS_LEAN_GENERAL_RATIONAL_DENSITY_AND_CLASS_LIMIT", "Unexpected prior milestone")
    require(len(prior["builds"]) == 434 and prior["audited_declarations"] == 2761, "G039 counts differ")
    require(base["previous_inputs_sha256"] == prior["source_sha256"] and len(prior["source_sha256"]) == 1407, "G039 inputs differ")
    require(base["previous_builds"] == prior["builds"] and base["previous_generation"] == prior["generation"], "G039 objects/generators differ")
    require(previous_final["math_validation_sha256"] == sha(prior_path), "Broken G039 integrity link")
    require(sha(REPO / "experiments/lean_general_rational_density_20261014/notes/session.md") ==
            previous_final["session_notes_sha256"], "G039 session notes changed")
    require(len(before["claims"]) == 262 and len(before["formal_verifications"]) == 41, "Registry baseline differs")
    require(base["previous_registry_sha256"] == REGISTRY_BEFORE_SHA, "Registry baseline identity differs")
    for key, count in (("preserved_manuscript_artifacts", 30), ("preserved_manuscript_verification_artifacts", 201),
                       ("preserved_scratch_artifacts", 63), ("preserved_finalization_artifacts", 15)):
        require(len(base[key]) == count and r[key] == count, f"Preservation count differs: {key}")
        hashes(base[key])
    require(r["status"] == STATUS, "G040 replay not accepted")
    require(len(r["builds"]) == 446 and r["audited_declarations"] == 2830, "G040 inventory differs")
    require(r["new_audited_declarations"] == 69 and r["freshly_recompiled_modules"] == 12, "G040 new inventory differs")
    require(r["preserved_compiled_modules"] == 434 and r["previous_milestone_inputs_preserved"] == 1407, "G039 preservation differs")
    require(len(r["generation"]) == 47 and len(r["dependencies"]) == 9, "Generator/dependency inventory differs")
    require(r["prior_validation_sha256"] == sha(prior_path) and r["previous_final_integrity_sha256"] == sha(final_path), "G040 prior links differ")
    require(r["registry_before_sha256"] == REGISTRY_BEFORE_SHA, "G040 registry baseline differs")
    require(r["source_preservation"] is True and r["historical_files_preserved"] == 4976, "Historical preservation missing")
    require(len(r["source_sha256"]) > 1407, "New frozen inputs missing")
    scope = r[SCOPE_KEY]
    require(scope == read(LOT / "scope.json") and scope["status"] == STATUS, "Scope differs from replay")
    require(scope["scope_key"] == SCOPE_KEY and scope["proof_modules"] == list(PROOF_SHA256), "Proof-module scope differs")
    require(r["reviewed_new_claims"] == scope["claims"], "Reviewed claims differ from scope")
    for key in TRUE_SCOPE_CLAIMS:
        require(scope["claims"][key] is True, f"Required claim not proved: {key}")
    for key in FALSE_CLAIMS:
        require(scope["claims"][key] is False and r[key] is False, f"Open obligation was closed: {key}")
    for key in ("universal_energy_finiteness_asserted", "period_minimality_asserted", "causal_success_identity_general_formalized"):
        require(scope["claims"][key] is False, f"Scope exceeded: {key}")
    require(r["full_historical_arithmetic_claims_closed"] is False, "Historical scope must remain open")
    require(r["remaining_obligations"] == scope["remaining_obligations"] and bool(r["remaining_obligations"]), "Open obligations missing")
    require(len(r["axiom_audit"]) == 2830 and REQUIRED_DECLARATIONS <= set(r["axiom_audit"]), "Required proofs absent from axiom audit")
    require(all(set(used) <= ALLOWED_AXIOMS for used in r["axiom_audit"].values()), "Unexpected mathematical axiom")
    require(all(r["axiom_audit"].get(name) == used for name, used in prior["axiom_audit"].items()), "Prior axiom audit changed")
    require(all(r["source_sha256"].get(rel) == digest for rel, digest in prior["source_sha256"].items()), "Prior frozen inputs not retained")
    require(all(r["builds"].get(name) == dict(entry, preserved_from=str(prior_path.relative_to(REPO)), preserved_report_sha256=sha(prior_path)) for name, entry in prior["builds"].items()), "Prior compiled records changed")
    expected_new = {"DegreeSix." + name for name in PROOF_SHA256} | {"DegreeSix.GeneralClassPositivityKernelAudit"}
    require(set(r["builds"]) == set(prior["builds"]) | expected_new, "Unexpected or absent compiled modules")
    for name, digest in PROOF_SHA256.items():
        relative = f"formal/degree_six/DegreeSix/{name}.lean"
        require(r["source_sha256"].get(relative) == digest and sha(REPO / relative) == digest, f"Reviewed proof changed: {name}")
    for rel, digest in r["source_sha256"].items():
        require(sha(repo_file(rel)) == digest and sha(CERT.parent / "sources" / rel) == digest, f"Frozen source differs: {rel}")
    for module, data in r["builds"].items():
        relative = module.replace(".", "/") + ".olean"
        log = CERT.parent / (module.replace(".", "_") + ".log")
        require(data["returncode"] == 0, f"Build failed: {module}")
        require(sha(FORMAL / ".lake/build/lib/lean" / relative) == data["olean_sha256"], f"Local object differs: {module}")
        require(sha(CERT.parent / "compiled" / relative) == data["olean_sha256"], f"Archived object differs: {module}")
        require(sha(log) == data["log_sha256"] and "warning:" not in log.read_text() and "error:" not in log.read_text(), f"Build log differs: {module}")
    for name, data in r["generation"].items():
        require(data["returncode"] == 0 and sha(CERT.parent / (name + ".log")) == data["log_sha256"], f"Generator record differs: {name}")
    manifest = read(LOT / "development_attempt_manifest.json")
    require(manifest["counts"] == r["development_attempts"] == scope["attempt_manifest"]["counts"], "Attempt counts differ")
    counts = manifest["counts"]
    require(counts["files"] == 3*counts["attempts"] and counts["successes"] + counts["failed_or_timed_out_attempts"] == counts["attempts"], "Attempt accounting differs")
    hashes(manifest["files_sha256"])
    require(len(manifest["files_sha256"]) == counts["files"], "Attempt artifacts missing")
    protected = {rel: digest for rel, digest in read(GLOBAL / "baseline_sha256.json")["files"].items()
                 if rel not in {"AGENTS.md", *STATE_DOCUMENTS, "manuscripts/degree_six/README.md", "reports/claims.json"}}
    require(len(protected) == 4976, "Historical protected inventory differs")
    hashes(protected)
    require(r["dependencies"] == base["dependencies"] == prior["dependencies"], "Pinned dependencies differ")
    for package in read(FORMAL / "lake-manifest.json")["packages"]:
        revision = subprocess.check_output(["git", "-C", str(FORMAL / ".lake/packages" / package["name"]), "rev-parse", "HEAD"], text=True).strip()
        require(revision == package["rev"] == r["dependencies"][package["name"]], "Dependency checkout differs")
    require(subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip() == base["base_commit"] == r["base_commit"], "Base commit differs")
    review = read(HERE / "independent_global_review.json")
    require(review["verification_sha256"] == sha(CERT) and review["returncode"] == 0, "Independent G040 review missing or stale")
    require(bool((HERE / "independent_global_review.md").read_text().strip()), "Independent G040 review text missing")
    return base, before, r, scope


def check_manuscript(r):
    m = read(MANU)
    require(m["status"] == "PASS_WSL_MANUSCRIPT_V0_17_GENERAL_CLASS_POSITIVITY_SYNC" and m["version"] == "0.17-local", "WSL 0.17 certificate missing")
    require(m["lean_validation_sha256"] == sha(CERT) and m["lean_validation"] == str(CERT.relative_to(REPO)), "Manuscript linked to another Lean certificate")
    require(m["lean_modules"] == len(r["builds"]) and m["lean_audited_declarations"] == r["audited_declarations"], "Manuscript Lean inventory differs")
    require(m["lean_new_audited_declarations"] == r["new_audited_declarations"] and m["lean_freshly_recompiled_modules"] == r["freshly_recompiled_modules"], "Manuscript new inventory differs")
    previous_path = REPO / "experiments/manuscript_general_class_limit_sync_20261014/verification.json"
    previous = read(previous_path)
    require(m["previous_local_verification"] == str(previous_path.relative_to(REPO)) and m["previous_local_verification_sha256"] == sha(previous_path), "Manuscript provenance differs")
    for key in ("all_14_mathematical_statements_and_13_proofs_preserved", "all_15_bibliographic_entries_preserved",
                "all_154_previous_lean_identifiers_preserved", "previous_v0_2_through_v0_16_preserved"):
        require(m[key] is True, f"Manuscript preservation missing: {key}")
    for key, value in m.items():
        if key.endswith("artifacts_sha256"):
            hashes(value)
    identifiers = m["audited_lean_identifiers"]
    require(len(identifiers) == len(set(identifiers)) == 172 and set(previous["audited_lean_identifiers"]) <= set(identifiers), "Manuscript identifier inventory differs")
    require(set(identifiers) <= set(r["axiom_audit"]), "Unaudited manuscript identifiers")
    require(type(m["pages"]) is int and m["pages"] > 0, "Invalid real PDF page count")
    require(m["outside_page_text"] == [] and m["new_overfull_warnings"] == [], "New manuscript layout defect")
    require(m["unresolved_references"] is False and m["missing_characters"] is False, "Unresolved manuscript content")
    require(m["goal_complete"] is False and m["novelty_established"] is False, "Manuscript exceeds accepted scope")
    compilation = m["compilation"]
    require(compilation["returncode"] == 0 and compilation["source_unchanged_during_compilation"] is True, "Manuscript compilation did not succeed unchanged")
    require(compilation["only_cached"] is True and compilation["shell_escape_disabled"] is True, "Unexpected manuscript compiler mode")
    require(compilation["tool_sha256"] == previous["compilation"]["tool_sha256"] and compilation["toolchain"] == previous["compilation"]["toolchain"], "Pinned WSL compiler differs")
    require("wsl" in compilation["os_release"].lower() and compilation["timeout_seconds"] <= 600, "Unexpected manuscript compilation environment")
    require(compilation["document_uploaded"] is False and compilation["external_publication"] is False, "Manuscript was externally published")
    draft, output = m["registry_draft"], m["registry_output"]
    require(draft["version"] == output["version"] == "0.17-local", "Wrong registry manuscript version")
    require(draft["source"] == "manuscripts/degree_six/main_v0_17.tex" and output["path"] == "manuscripts/degree_six/main_v0_17.pdf", "Unexpected manuscript targets")
    require(sha(repo_file(draft["source"])) == draft["source_sha256"] == compilation["source_sha256"], "Manuscript source differs")
    require(sha(repo_file(output["path"])) == output["sha256"] == compilation["pdf_sha256"], "Manuscript PDF differs")
    require(output["pages"] == m["pages"] and output["verification"] == str(MANU.relative_to(REPO)), "Manuscript output metadata differs")
    require(m["artifacts_sha256"].get(draft["source"]) == draft["source_sha256"] and m["artifacts_sha256"].get(output["path"]) == output["sha256"], "Final manuscript artifacts not certified")
    visual = read(HERE / "manuscript_visual_review.json")
    require(visual["status"] == "PASS_G040_MANUSCRIPT_VISUAL_REVIEW" and visual["independent"] is True, "Independent visual review pending")
    require(visual["verification_sha256"] == sha(MANU) and visual["source_sha256"] == draft["source_sha256"] and visual["pdf_sha256"] == output["sha256"], "Visual review is stale")
    require(visual["pages"] == m["pages"] and visual["all_announced_modified_pages_reviewed"] is True, "Visual coverage not confirmed")
    required, reviewed = visual["required_pages"], visual["reviewed_pages"]
    require(required and reviewed and all(type(n) is int and 1 <= n <= m["pages"] for n in required + reviewed), "Invalid visual page coverage")
    require(set(required) <= set(reviewed) and visual["blocking_findings"] == [], "Modified pages not reviewed or blocking visual findings")
    note = HERE / "manuscript_independent_review.md"
    require(visual["review_sha256"] == sha(note) and bool(note.read_text().strip()), "Independent visual review text differs")
    return m, visual


def main():
    require(not (HERE / "final_integrity.json").exists(), "Final integrity report is immutable")
    check_script_review()
    base, before, r, scope = check_math()
    m, visual = check_manuscript(r)
    registry = read(REGISTRY)
    require(len(registry["claims"]) == 262 and len(registry["formal_verifications"]) == 42, "Final registry counts differ")
    require([a["id"] for a, b in zip(before["claims"], registry["claims"]) if a != b] == ["FCL-075"], "Another claim changed")
    require(registry["formal_verifications"][:-1] == before["formal_verifications"], "Prior formal milestones changed")
    require(registry["formal_verifications"][-1]["id"] == ENTRY_ID and registry["formal_verifications"][-1]["verification_sha256"] == sha(CERT), "New formal milestone differs")
    require(registry["manuscript_drafts"][:-1] == before["manuscript_drafts"] and registry["manuscript_outputs"][:-1] == before["manuscript_outputs"], "Prior manuscript records changed")
    require(registry["manuscript_drafts"][-1] == m["registry_draft"] and registry["manuscript_outputs"][-1] == m["registry_output"], "Manuscript records differ")
    for key in before:
        if key not in {"claims", "formal_verifications", "manuscript_drafts", "manuscript_outputs", "note", "audit_date"}:
            require(registry[key] == before[key], f"Another registry field changed: {key}")
    ri, si, mi = (read(HERE / name) for name in ("registry_integration.json", "state_integration.json", "manuscript_integration.json"))
    require(ri["verification_sha256"] == si["verification_sha256"] == mi["lean_verification_sha256"] == sha(CERT), "Integration Lean links differ")
    require(mi["verification_sha256"] == sha(MANU) and mi["registry_after_sha256"] == sha(REGISTRY), "Final manuscript integration differs")
    require(mi["visual_review_sha256"] == sha(HERE / "manuscript_visual_review.json"), "Visual attestation differs")
    require(mi["registry_before_sha256"] == ri["registry_after_sha256"], "Registry integration chain broken")
    for relative in STATE_DOCUMENTS:
        content = (REPO / relative).read_text()
        require(sha(REPO / relative) == mi["state_documents_after_sha256"][relative], "Integrated state document changed")
        require(content.count(mi["manuscript_sync_text"]) == 1, "Manuscript summary absent or duplicated")
        staged = content.replace(mi["manuscript_sync_text"], MANUSCRIPT_PENDING_TEXT, 1)
        require(hashlib.sha256(staged.encode()).hexdigest() == si["documents"][relative]["after_sha256"], "State/manuscript chain broken")
        inserted = "\n" + si["inserted_section"]
        require(staged.count(inserted) == 1, "State section absent or duplicated")
        original = staged.replace(inserted, "", 1)
        require(hashlib.sha256(original.encode()).hexdigest() == si["documents"][relative]["before_sha256"], "Historical document body changed")
    manu_readme = REPO / "manuscripts/degree_six/README.md"
    require(sha(manu_readme) == mi["manuscript_readme_after_sha256"], "Manuscript README changed after integration")
    chunk = "\n" + mi["manuscript_readme_section"]
    require(manu_readme.read_text().count(chunk) == 1, "Manuscript README section absent or duplicated")
    require(hashlib.sha256(manu_readme.read_text().replace(chunk, "", 1).encode()).hexdigest() == mi["manuscript_readme_before_sha256"], "Historical manuscript README changed")
    require(read(HERE / "goal_checkpoint.json")["goal"]["status"] == "active", "Goal completion was not authorized")
    require(bool((HERE / "next_goal_plan.md").read_text().strip()), "Remaining-work plan missing")
    result = {
        "status": "PASS_GENERAL_CLASS_POSITIVITY_INVERSE_POWER_KERNEL_FINALIZATION",
        "math_validation_sha256": sha(CERT), "manuscript_validation_sha256": sha(MANU),
        "previous_final_integrity_sha256": base["previous_final_integrity_sha256"],
        "frozen_inputs_preserved": len(r["source_sha256"]), "compiled_modules_preserved": len(r["builds"]),
        "audited_declarations": r["audited_declarations"], "new_audited_declarations": r["new_audited_declarations"],
        "freshly_recompiled_modules": r["freshly_recompiled_modules"], "generation_checks": len(r["generation"]),
        "development_attempts": r["development_attempts"], "protected_historical_files_preserved": 4976,
        "old_manuscript_artifacts_preserved": 30, "old_manuscript_verification_artifacts_preserved": 201,
        "old_scratch_artifacts_preserved": 63, "old_finalization_artifacts_preserved": 15,
        "registry_claims": 262, "registry_formal_verifications": 42, "registry_sha256": sha(REGISTRY),
        "source_sha256": m["registry_draft"]["source_sha256"], "pdf_sha256": m["registry_output"]["sha256"],
        "manuscript_pages": m["pages"], "audited_manuscript_identifiers": len(m["audited_lean_identifiers"]),
        "new_manuscript_artifacts_verified": len(m["artifacts_sha256"]), "base_commit": base["base_commit"],
        "finalization_scripts_sha256": {str((HERE / name).relative_to(REPO)): sha(HERE / name) for name in SCRIPTS},
        "finalization_artifacts_sha256": {str(path.relative_to(REPO)): sha(path) for path in HERE.iterdir() if path.is_file() and path.name != "final_integrity.json"},
        "state_documents_sha256": {relative: sha(REPO / relative) for relative in (*STATE_DOCUMENTS, "manuscripts/degree_six/README.md")},
        "session_notes_sha256": sha(LOT / "notes/session.md"),
        "session_notes": str((LOT / "notes/session.md").relative_to(REPO)),
        "goal_checkpoint_sha256": sha(HERE / "goal_checkpoint.json"),
        "next_work_plan_sha256": sha(HERE / "next_goal_plan.md"),
        "scope": scope, "full_kernel_pseudoinverse_closed": True, "obstructive_class_positivity_closed": True,
        "zero_class_eventual_exact_minimum_equality_closed": True, "classwise_inverse_power_constants_formalized": True,
        "goal_status": "active", "goal_complete": False, "fcl073_full_claim_closed": False,
        "fcl075_full_claim_closed": False, "d6_operational_bridge_closed": False,
        "full_historical_arithmetic_claims_closed": False, "novelty_established": False, "external_publication": False,
    }
    write_json(HERE / "final_integrity.json", result, new=True)
    print(json.dumps({"status": result["status"], "sha256": sha(HERE / "final_integrity.json"), "goal_complete": False}))


if __name__ == "__main__":
    main()

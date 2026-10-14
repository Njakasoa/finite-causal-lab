#!/usr/bin/env python3
"""G041 final audit and shared checks; importing this module performs no writes.

Execution requires the actual G041 replay, independent global review, Luna's
review of these four exact script hashes, and (for the final audit) the WSL
0.18 manuscript certificate plus its independent visual review. No Lean replay,
manuscript compilation, external publication or goal update occurs here.
"""
from pathlib import Path
import hashlib
import json
import re
import subprocess

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
LOT = REPO / "experiments/lean_general_causal_horizon_20261014"
GLOBAL = REPO / "experiments/lean_global_20261012"
FORMAL = REPO / "formal/degree_six"
CERT = GLOBAL / "validation_041/verification.json"
MANU = REPO / "experiments/manuscript_general_causal_horizon_sync_20261014/verification.json"
REGISTRY = REPO / "reports/claims.json"
BASE = LOT / "baseline.json"
BEFORE = LOT / "registry_before.json"
INVENTORY = LOT / "reviewed_inventory.json"
ACCEPTANCE = LOT / "final_inventory_acceptance.json"
ACCEPTANCE_SHA = "66c13fef197b453bf713b2498590f03c4b4b041a6bb11a59cc5e82591b50a7c6"
STATUS = "PASS_LEAN_GENERAL_CAUSAL_HORIZON_MINIMAX"
SCOPE_KEY = "general_causal_horizon_minimax_scope"
ENTRY_ID = "LEAN-GENERAL-CAUSAL-HORIZON-MINIMAX-20261014"
BASE_SHA = "765d97f9b6133d773027f32f4d03e2e714d86fc3f372bbb0499597fa4adc7236"
REGISTRY_BEFORE_SHA = "1aa4f96ebd0fcca7f47e85ffab6ee6f1b37b7d1c5a64b5a5b7c63f75c0ae0956"
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
SCRIPTS = ("finalize_registry.py", "update_state.py", "finalize_manuscript.py", "verify_final.py")
STATE_DOCUMENTS = ("README.md", "STATE.md", "RESEARCH_QUESTION.md", "formal/degree_six/README.md")
MANUSCRIPT_PENDING_TEXT = (
    "Les 32 fichiers manuscrits 0.2–0.17 et 254 artefacts de vérification antérieurs sont préservés ; "
    "synchronisation 0.18 en attente du certificat WSL et de la revue visuelle indépendante."
)
REQUIRED_DECLARATIONS = {
    "DegreeSix.GeneralCausal.constant_transcript_probability",
    "DegreeSix.GeneralCausal.exists_calendar_normal_form",
    "DegreeSix.GeneralCausal.calendar_spectral_optimality",
    "DegreeSix.GeneralCausal.integer_minimum_calendar_attainment",
    "DegreeSix.GeneralCausal.controlled_transcript_domination",
    "DegreeSix.GeneralCausal.controlled_calendar_error_le",
    "DegreeSix.GeneralCausal.minimax_spectral_formula",
    "DegreeSix.GeneralCausal.minimax_attained",
    "DegreeSix.GeneralCausal.preparation_worst_case_eq_point",
    "DegreeSix.GeneralCausal.preparation_minimax_spectral_formula",
    "DegreeSix.GeneralCausal.optimal_constant_success_spectral_formula",
    "DegreeSix.GeneralCausal.modular_minimax_spectral_formula",
    "DegreeSix.GeneralCausal.modular_success_spectral_formula",
    "DegreeSix.GeneralCausal.gh_modular_global_class_asymptotics",
    "DegreeSix.GeneralCausal.modular_eventual_inverse_power_deficit_bounds",
    "DegreeSix.GeneralCausal.d6_minimax_identification",
    "DegreeSix.GeneralTensor.d6_integer_minimum_identification",
    "DegreeSix.GeneralTensor.d6_relaxed_minimum_identification",
}
FALSE_CLAIMS = ("fcl073_full_claim_closed", "fcl075_full_claim_closed", "goal_complete",
                "novelty_established", "external_publication")
TRUE_SCOPE_CLAIMS = (
    "finite_causal_machine_model_formalized",
    "general_causal_minimax_inverse_power_formula_formalized",
    "common_machine_attainment_for_all_priors_and_behavioral_policies_formalized",
    "supremum_over_all_preparation_laws_formalized",
    "calendar_spectral_attainment_and_integer_realization_formalized",
    "d6_tensor_minima_and_scalar_identification_formalized",
    "modular_class_limits_and_eventual_inverse_power_bounds_formalized",
)
OPEN_SCOPE_CLAIMS = ("general_kernel_rationalization_closed", "general_private_seed_reduction_closed",
                     "general_history_and_antecedence_obligations_closed")
PRESERVED_COUNTS = {"preserved_manuscript_artifacts": 32,
                    "preserved_manuscript_verification_artifacts": 254,
                    "preserved_scratch_artifacts": 63, "preserved_finalization_artifacts": 16}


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
    require(isinstance(relative, str) and not Path(relative).is_absolute(), "Expected a repository-relative path")
    path = (REPO / relative).resolve()
    require(path.is_relative_to(REPO.resolve()), f"Path outside repository: {relative}")
    return path


def hashes(mapping):
    require(isinstance(mapping, dict) and bool(mapping), "Expected a nonempty artifact hash mapping")
    for relative, digest in mapping.items():
        require(isinstance(digest, str) and re.fullmatch(r"[0-9a-f]{64}", digest), f"Invalid hash: {relative}")
        require(sha(repo_file(relative)) == digest, f"Artifact changed: {relative}")


def write_json(path, data, *, new=False):
    require(path.resolve().is_relative_to(REPO.resolve()), "Write outside repository")
    require(not new or not path.exists(), f"Immutable output already exists: {path}")
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def check_script_review():
    review = read(HERE / "review_finalization_scripts.json")
    require(review["status"] == "PASS_G041_FINALIZATION_SCRIPTS_REVIEW", "Script review not accepted")
    require(review["independent"] is True and "luna" in review["reviewer"].lower(), "Explicit Luna review required")
    expected = {str((HERE / name).relative_to(REPO)): sha(HERE / name) for name in SCRIPTS}
    require(review["scripts_sha256"] == expected, "Scripts differ from the independent Luna review")
    note = HERE / "review_finalization_scripts.md"
    require(review["review_sha256"] == sha(note) and bool(note.read_text().strip()), "Script review text changed")
    require(review["blocking_findings"] == [], "Blocking script-review findings remain")
    return review


def check_math():
    require(sha(BASE) == BASE_SHA and sha(BEFORE) == REGISTRY_BEFORE_SHA, "G040 baseline changed")
    base, before, r = read(BASE), read(BEFORE), read(CERT)
    prior_path, final_path = repo_file(base["previous_validation"]), repo_file(base["previous_final_integrity"])
    require(sha(prior_path) == base["previous_validation_sha256"] and
            sha(final_path) == base["previous_final_integrity_sha256"], "G040 certificates changed")
    prior, previous_final = read(prior_path), read(final_path)
    require(prior["status"] == "PASS_LEAN_GENERAL_CLASS_POSITIVITY_INVERSE_POWER_AND_KERNEL", "Unexpected prior milestone")
    require(len(prior["builds"]) == 446 and prior["audited_declarations"] == 2830 and
            len(prior["source_sha256"]) == 1603 and len(prior["generation"]) == 47, "G040 counts differ")
    require(base["previous_inputs_sha256"] == prior["source_sha256"] and base["previous_builds"] == prior["builds"] and
            base["previous_generation"] == prior["generation"], "G040 frozen inventory differs")
    require(previous_final["math_validation_sha256"] == sha(prior_path) and
            sha(repo_file(base["session_notes"])) == base["session_notes_sha256"] == previous_final["session_notes_sha256"],
            "G040 final/session provenance changed")
    require(len(before["claims"]) == 262 and len(before["formal_verifications"]) == 42 and
            base["previous_registry_sha256"] == REGISTRY_BEFORE_SHA, "Registry baseline differs")
    for key, count in PRESERVED_COUNTS.items():
        require(len(base[key]) == count and r[key] == count, f"Preservation count differs: {key}")
        hashes(base[key])
    require(r["status"] == STATUS and len(r["builds"]) == 470 and r["audited_declarations"] == 2996,
            "G041 replay or final inventory not accepted")
    require(r["new_audited_declarations"] == 166 and r["new_proof_modules"] == 23 and
            r["freshly_recompiled_modules"] == 24, "G041 new inventory differs")
    require(r["preserved_compiled_modules"] == 446 and r["previous_milestone_inputs_preserved"] == 1603,
            "G040 preservation differs")
    require(len(r["generation"]) == 48 and len(r["dependencies"]) == 9, "Generator/dependency counts differ")
    require(r["prior_validation_sha256"] == sha(prior_path) and r["previous_final_integrity_sha256"] == sha(final_path) and
            r["registry_before_sha256"] == REGISTRY_BEFORE_SHA, "G041 prior links differ")
    require(r["source_preservation"] is True and r["historical_files_preserved"] == 4976 and
            len(r["source_sha256"]) > 1603, "Historical preservation or frozen inputs missing")
    scope, inventory = read(LOT / "scope.json"), read(INVENTORY)
    require(sha(ACCEPTANCE) == ACCEPTANCE_SHA, "Final root inventory acceptance changed")
    accepted = read(ACCEPTANCE)
    require(accepted["status"] == "ROOT_ACCEPTED_COMPILED_RESEARCH_INVENTORY_PENDING_INDEPENDENT_REVIEW_AND_G041" and
            accepted["supremum_over_all_preparation_laws_formalized"] is True, "Root final inventory not accepted")
    require(r[SCOPE_KEY] == scope and scope["status"] == STATUS and scope["scope_key"] == SCOPE_KEY,
            "Scope differs from actual G041 replay")
    for path in (LOT / "scope.json", INVENTORY, ACCEPTANCE):
        relative = str(path.relative_to(REPO))
        require(r["source_sha256"].get(relative) == sha(path), f"Root inventory not frozen in G041: {relative}")
    modules, names = inventory["proof_modules"], inventory["declarations"]
    require(modules == scope["proof_modules"] == accepted["proof_modules"] and len(modules) == len(set(modules)) == 23, "Proof modules differ")
    declared_counts = [inventory[key] for key in ("public_declarations", "public_theorems") if key in inventory]
    require(declared_counts and all(count == 166 for count in declared_counts) and accepted["public_declarations"] == 166 and
            len(names) == len(set(names)) == 166 and inventory["counts"] == accepted["counts"] and
            set(inventory["counts"]) == set(modules) and sum(inventory["counts"].values()) == 166,
            "Reviewed declaration inventory differs")
    require(accepted["audit_module"] == scope["audit_module"] and accepted["expected_global_modules"] == len(r["builds"]) and
            accepted["expected_global_audited_declarations"] == r["audited_declarations"] and
            accepted["expected_fresh_modules"] == r["freshly_recompiled_modules"], "Root global counts differ")
    require(REQUIRED_DECLARATIONS <= set(names) and set(scope["required_public_declarations"]) <= set(names), "Required terminal absent")
    expected_sources = {f"formal/degree_six/DegreeSix/{name}.lean" for name in modules}
    require(set(inventory["sources_sha256"]) == expected_sources and inventory["sources_sha256"] == accepted["sources_sha256"],
            "Reviewed proof-source inventory differs")
    require(set(accepted["clean_compile_records"]) == set(modules), "Accepted clean records differ")
    for item in accepted["clean_compile_records"].values():
        require(sha(repo_file(item["path"])) == item["sha256"] and r["source_sha256"].get(item["path"]) == item["sha256"],
                "Accepted clean compile record changed")
    hashes(inventory["sources_sha256"])
    require(all(r["source_sha256"].get(path) == digest == scope["reviewed_source_sha256"].get(path)
                for path, digest in inventory["sources_sha256"].items()), "Root proof hash differs from G041")
    require(r["reviewed_new_claims"] == scope["claims"], "Reviewed scope claims differ")
    for key in FALSE_CLAIMS:
        require(scope["claims"][key] is False and r[key] is False, f"Open integral obligation was closed: {key}")
    for key in TRUE_SCOPE_CLAIMS:
        require(scope["claims"][key] is True and r[key] is True, f"Required scope claim not compiled: {key}")
    for key in OPEN_SCOPE_CLAIMS:
        require(scope["claims"][key] is False and r[key] is False, f"General variant was closed: {key}")
    require(r["full_historical_arithmetic_claims_closed"] is False, "Historical scope must remain open")
    require(r["remaining_obligations"] == scope["remaining_obligations"] and bool(r["remaining_obligations"]), "Remaining obligations absent")
    for key, value in scope["claims"].items():
        require(type(value) is bool and r[key] is value, f"Claim is not preserved exactly: {key}")
    require(len(r["axiom_audit"]) == 2996 and set(r["axiom_audit"]) == set(prior["axiom_audit"]) | set(names), "Axiom audit inventory differs")
    require(all(set(used) <= ALLOWED_AXIOMS for used in r["axiom_audit"].values()), "Unexpected mathematical axiom")
    require(all(r["axiom_audit"].get(name) == used for name, used in prior["axiom_audit"].items()), "Old axiom audit changed")
    require(all(r["source_sha256"].get(path) == digest for path, digest in prior["source_sha256"].items()), "Old frozen input changed")
    require(all(r["builds"].get(name) == dict(item, preserved_from=str(prior_path.relative_to(REPO)),
                preserved_report_sha256=sha(prior_path)) for name, item in prior["builds"].items()), "Old compiled record changed")
    require(set(r["builds"]) == set(prior["builds"]) | {"DegreeSix." + name for name in modules} |
            {"DegreeSix." + scope["audit_module"]}, "Unexpected or absent compiled module")
    for path, digest in r["source_sha256"].items():
        require(sha(repo_file(path)) == digest and sha(CERT.parent / "sources" / path) == digest, f"Frozen source changed: {path}")
    for module, item in r["builds"].items():
        relative = module.replace(".", "/") + ".olean"
        log = CERT.parent / (module.replace(".", "_") + ".log")
        require(item["returncode"] == 0 and sha(FORMAL / ".lake/build/lib/lean" / relative) == item["olean_sha256"] and
                sha(CERT.parent / "compiled" / relative) == item["olean_sha256"], f"Compiled object differs: {module}")
        require(sha(log) == item["log_sha256"] and "warning:" not in log.read_text() and "error:" not in log.read_text(), f"Build log differs: {module}")
    for name, item in r["generation"].items():
        require(item["returncode"] == 0 and sha(CERT.parent / (name + ".log")) == item["log_sha256"], f"Generator differs: {name}")
    manifest = read(LOT / "development_attempt_manifest.json")
    require(manifest["counts"] == r["development_attempts"] == scope["attempt_manifest"]["counts"], "Attempt counts differ")
    counts = manifest["counts"]
    require(counts["files"] == 3*counts["attempts"] and counts["successes"] + counts["failed_or_timed_out_attempts"] == counts["attempts"], "Attempt accounting differs")
    hashes(manifest["files_sha256"])
    require(len(manifest["files_sha256"]) == counts["files"], "Attempt traces absent")
    protected = {path: digest for path, digest in read(GLOBAL / "baseline_sha256.json")["files"].items()
                 if path not in {"AGENTS.md", *STATE_DOCUMENTS, "manuscripts/degree_six/README.md", "reports/claims.json"}}
    require(len(protected) == 4976, "Protected historical inventory differs")
    hashes(protected)
    require(r["dependencies"] == base["dependencies"] == prior["dependencies"], "Pinned dependencies differ")
    for package in read(FORMAL / "lake-manifest.json")["packages"]:
        revision = subprocess.check_output(["git", "-C", str(FORMAL / ".lake/packages" / package["name"]), "rev-parse", "HEAD"], text=True).strip()
        require(revision == package["rev"] == r["dependencies"][package["name"]], "Dependency checkout differs")
    require(subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip() == base["base_commit"] == r["base_commit"], "Base commit differs")
    review = read(HERE / "independent_global_review.json")
    require(review["status"] == "PASS_G041_INDEPENDENT_GLOBAL_REVIEW" and review["independent"] is True and
            "luna" in review["reviewer"].lower() and review["returncode"] == 0 and
            review["verification_sha256"] == sha(CERT) and review["verification_status"] == STATUS,
            "Independent G041 review missing or stale")
    for key, expected in {"modules": 470, "audited_declarations": 2996, "new_audited_declarations": 166,
                          "freshly_recompiled_modules": 24, "generation_checks": 48,
                          "frozen_inputs": len(r["source_sha256"])}.items():
        require(review["counts"][key] == expected, f"Independent review count differs: {key}")
    require(review["performed_before_registry_mutation"] is True and bool((HERE / "independent_global_review.md").read_text().strip()),
            "Independent pre-mutation review text absent")
    return base, before, r, scope


def check_manuscript(r):
    base = read(BASE)
    m, previous = read(MANU), read(repo_file(base["previous_manuscript_validation"]))
    require(m["status"] == "PASS_WSL_MANUSCRIPT_V0_18_GENERAL_CAUSAL_HORIZON_SYNC" and m["version"] == "0.18-local", "WSL 0.18 certificate absent")
    require(m["lean_validation_sha256"] == sha(CERT) and m["lean_validation"] == str(CERT.relative_to(REPO)), "Manuscript Lean link differs")
    for key, expected in {"lean_modules": len(r["builds"]), "lean_audited_declarations": r["audited_declarations"],
                          "lean_new_audited_declarations": r["new_audited_declarations"],
                          "lean_freshly_recompiled_modules": r["freshly_recompiled_modules"]}.items():
        require(m[key] == expected, f"Manuscript Lean inventory differs: {key}")
    require(sha(repo_file(base["previous_manuscript_validation"])) == base["previous_manuscript_validation_sha256"] and
            m["previous_local_verification"] == base["previous_manuscript_validation"] and
            m["previous_local_verification_sha256"] == base["previous_manuscript_validation_sha256"], "Manuscript provenance differs")
    for key in ("all_14_mathematical_statements_and_13_proofs_preserved", "all_15_bibliographic_entries_preserved",
                "all_172_previous_lean_identifiers_preserved", "previous_v0_2_through_v0_17_preserved"):
        require(m[key] is True, f"Manuscript preservation absent: {key}")
    for key, value in m.items():
        if key.endswith("artifacts_sha256"):
            hashes(value)
    identifiers = m["audited_lean_identifiers"]
    require(len(identifiers) == len(set(identifiers)) and len(identifiers) >= 172 and
            set(previous["audited_lean_identifiers"]) <= set(identifiers) <= set(r["axiom_audit"]), "Manuscript identifiers differ")
    require({"DegreeSix.GeneralCausal.minimax_spectral_formula", "DegreeSix.GeneralCausal.gh_modular_global_class_asymptotics"} <= set(identifiers),
            "Manuscript lacks the causal minimax and shared-class terminal")
    require(type(m["pages"]) is int and m["pages"] > 0 and m["outside_page_text"] == [] and
            m["new_overfull_warnings"] == [] and m["unresolved_references"] is False and m["missing_characters"] is False, "Manuscript layout/content defect")
    require(m["goal_complete"] is False and m["novelty_established"] is False and m["external_publication"] is False, "Manuscript exceeds scope")
    compilation = m["compilation"]
    require(compilation["returncode"] == 0 and compilation["source_unchanged_during_compilation"] is True and
            compilation["only_cached"] is True and compilation["shell_escape_disabled"] is True, "WSL compiler mode/result differs")
    require(compilation["tool_sha256"] == previous["compilation"]["tool_sha256"] and compilation["toolchain"] == previous["compilation"]["toolchain"], "Pinned compiler differs")
    require("wsl" in compilation["os_release"].lower() and compilation["timeout_seconds"] <= 600 and
            compilation["document_uploaded"] is False and compilation["external_publication"] is False, "Compilation environment/publication differs")
    draft, output = m["registry_draft"], m["registry_output"]
    require(draft["version"] == output["version"] == "0.18-local" and draft["source"] == "manuscripts/degree_six/main_v0_18.tex" and
            output["path"] == "manuscripts/degree_six/main_v0_18.pdf", "Unexpected manuscript targets")
    require(sha(repo_file(draft["source"])) == draft["source_sha256"] == compilation["source_sha256"] and
            sha(repo_file(output["path"])) == output["sha256"] == compilation["pdf_sha256"], "Manuscript source/PDF differs")
    require(output["pages"] == m["pages"] and output["verification"] == str(MANU.relative_to(REPO)) and
            m["artifacts_sha256"].get(draft["source"]) == draft["source_sha256"] and
            m["artifacts_sha256"].get(output["path"]) == output["sha256"], "Manuscript metadata not certified")
    visual = read(HERE / "manuscript_visual_review.json")
    require(visual["status"] == "PASS_G041_MANUSCRIPT_VISUAL_REVIEW" and visual["independent"] is True and
            visual["verification_sha256"] == sha(MANU) and visual["source_sha256"] == draft["source_sha256"] and
            visual["pdf_sha256"] == output["sha256"] and visual["pages"] == m["pages"], "Independent visual review absent or stale")
    required, reviewed = visual["required_pages"], visual["reviewed_pages"]
    require(visual["all_announced_modified_pages_reviewed"] is True and required and reviewed and
            all(type(n) is int and 1 <= n <= m["pages"] for n in required + reviewed) and
            set(required) <= set(reviewed) and visual["blocking_findings"] == [], "Visual review coverage/defect differs")
    note = HERE / "manuscript_independent_review.md"
    require(visual["review_sha256"] == sha(note) and bool(note.read_text().strip()), "Visual review note differs")
    return m, visual


def main():
    require(not (HERE / "final_integrity.json").exists(), "Final report is immutable")
    check_script_review()
    base, before, r, scope = check_math()
    m, _visual = check_manuscript(r)
    registry = read(REGISTRY)
    require(len(registry["claims"]) == 262 and len(registry["formal_verifications"]) == 43, "Final registry counts differ")
    require([a["id"] for a, b in zip(before["claims"], registry["claims"]) if a != b] == ["FCL-073", "FCL-075"], "Another claim changed")
    for old, new in zip(before["claims"], registry["claims"]):
        require(set(old) == set(new), "Claim schema changed")
        for key in old:
            if old["id"] not in {"FCL-073", "FCL-075"} or key not in {"status", "evidence"}:
                require(old[key] == new[key], f"Unauthorized claim field changed: {old['id']}.{key}")
    require(registry["formal_verifications"][:-1] == before["formal_verifications"] and
            registry["formal_verifications"][-1]["id"] == ENTRY_ID and
            registry["formal_verifications"][-1]["verification_sha256"] == sha(CERT), "Formal milestones differ")
    require(registry["manuscript_drafts"][:-1] == before["manuscript_drafts"] and registry["manuscript_outputs"][:-1] == before["manuscript_outputs"] and
            registry["manuscript_drafts"][-1] == m["registry_draft"] and registry["manuscript_outputs"][-1] == m["registry_output"], "Manuscript registry differs")
    for key in before:
        if key not in {"claims", "formal_verifications", "manuscript_drafts", "manuscript_outputs", "note", "audit_date"}:
            require(registry[key] == before[key], f"Unrelated registry field changed: {key}")
    ri, si, mi = (read(HERE / name) for name in ("registry_integration.json", "state_integration.json", "manuscript_integration.json"))
    require(ri["verification_sha256"] == si["verification_sha256"] == mi["lean_verification_sha256"] == sha(CERT) and
            mi["verification_sha256"] == sha(MANU) and mi["registry_after_sha256"] == sha(REGISTRY) and
            mi["registry_before_sha256"] == ri["registry_after_sha256"] == si["registry_sha256"], "Integration hash chain broken")
    require(mi["visual_review_sha256"] == sha(HERE / "manuscript_visual_review.json"), "Visual attestation changed")
    for relative in STATE_DOCUMENTS:
        content = repo_file(relative).read_text()
        require(sha(repo_file(relative)) == mi["state_documents_after_sha256"][relative] and content.count(mi["manuscript_sync_text"]) == 1, "Final state document differs")
        staged = content.replace(mi["manuscript_sync_text"], MANUSCRIPT_PENDING_TEXT, 1)
        require(hashlib.sha256(staged.encode()).hexdigest() == si["documents"][relative]["after_sha256"], "State/manuscript chain broken")
        chunk = "\n" + si["inserted_section"]
        require(staged.count(chunk) == 1 and hashlib.sha256(staged.replace(chunk, "", 1).encode()).hexdigest() ==
                si["documents"][relative]["before_sha256"], "Historical document body changed")
    manu_readme = REPO / "manuscripts/degree_six/README.md"
    chunk = "\n" + mi["manuscript_readme_section"]
    require(sha(manu_readme) == mi["manuscript_readme_after_sha256"] and manu_readme.read_text().count(chunk) == 1 and
            hashlib.sha256(manu_readme.read_text().replace(chunk, "", 1).encode()).hexdigest() == mi["manuscript_readme_before_sha256"], "Historical manuscript README changed")
    require(read(HERE / "goal_checkpoint.json")["goal"]["status"] == "active" and bool((HERE / "next_goal_plan.md").read_text().strip()), "Integral goal/work plan must remain active")
    result = {
        "status": "PASS_GENERAL_CAUSAL_HORIZON_MINIMAX_FINALIZATION", "math_validation_sha256": sha(CERT),
        "manuscript_validation_sha256": sha(MANU), "previous_final_integrity_sha256": base["previous_final_integrity_sha256"],
        "frozen_inputs_preserved": len(r["source_sha256"]), "compiled_modules_preserved": len(r["builds"]),
        "audited_declarations": r["audited_declarations"], "new_audited_declarations": r["new_audited_declarations"],
        "freshly_recompiled_modules": r["freshly_recompiled_modules"], "generation_checks": len(r["generation"]),
        "development_attempts": r["development_attempts"], "protected_historical_files_preserved": 4976,
        "old_manuscript_artifacts_preserved": 32, "old_manuscript_verification_artifacts_preserved": 254,
        "old_scratch_artifacts_preserved": 63, "old_finalization_artifacts_preserved": 16,
        "registry_claims": 262, "registry_formal_verifications": 43, "registry_sha256": sha(REGISTRY),
        "source_sha256": m["registry_draft"]["source_sha256"], "pdf_sha256": m["registry_output"]["sha256"],
        "manuscript_pages": m["pages"], "audited_manuscript_identifiers": len(m["audited_lean_identifiers"]),
        "new_manuscript_artifacts_verified": len(m["artifacts_sha256"]), "base_commit": base["base_commit"],
        "finalization_scripts_sha256": {str((HERE / name).relative_to(REPO)): sha(HERE / name) for name in SCRIPTS},
        "finalization_artifacts_sha256": {str(path.relative_to(REPO)): sha(path) for path in HERE.iterdir() if path.is_file() and path.name != "final_integrity.json"},
        "state_documents_sha256": {relative: sha(repo_file(relative)) for relative in (*STATE_DOCUMENTS, "manuscripts/degree_six/README.md")},
        "session_notes_sha256": sha(LOT / "notes/session.md"), "session_notes": str((LOT / "notes/session.md").relative_to(REPO)),
        "goal_checkpoint_sha256": sha(HERE / "goal_checkpoint.json"), "next_work_plan_sha256": sha(HERE / "next_goal_plan.md"),
        "scope": scope, "goal_status": "active", "goal_complete": False, "fcl073_full_claim_closed": False,
        "fcl075_full_claim_closed": False, "full_historical_arithmetic_claims_closed": False,
        "novelty_established": False, "external_publication": False,
    }
    write_json(HERE / "final_integrity.json", result, new=True)
    print(json.dumps({"status": result["status"], "sha256": sha(HERE / "final_integrity.json"), "goal_complete": False}))


if __name__ == "__main__":
    main()

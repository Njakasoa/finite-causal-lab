#!/usr/bin/env python3
"""Freeze the root-reviewed local sources and documentary evidence for rendering."""
import json
import shutil
from pathlib import Path
import common


def main():
    common.frozen_baseline()
    s = common.SESSION
    root = common.read(s / "reviews/root_scientific_review.json")
    assert root["status"] == "PASS_ROOT_LAB_REVIEW_SOURCES"
    assert root["blocking_findings"] == []
    for kind, source in common.DOCUMENTS.items():
        assert root["sources_sha256"][kind] == common.sha(source)
    files = [s / name for name in (
        "baseline.json", "registry_before.json", "catalogue.json", "scope/inventory_sol.json",
        "scope/inventory_sol.md", "examples/certificate.json", "examples/check.py",
        "examples/applications.tex", "examples/applications.md", "figures/figures.py",
        "figures/figures.tex", "figures/checkcertificate.json", "references_review.tex",
        "main_claim_map.json", "create_main.py", "create_supplement.py", "finalization.py",
        "make_contact_sheets.py", "make_review_bundle.py", "prepare_release.py",
        "claude_consultation_manifest.json", "claude_independent_consultation_manifest.json",
        "literature/primary_audit_sol.md",
        "literature/primary_audit_sol.json", "literature/primary_audit_root.json",
        "reviews/root_scientific_review.json", "reviews/claude_editorial_root.json",
        "reviews/claude_scientific_review.md", "reviews/claude_scientific_review.json",
        "reviews/supplement_scientific_luna.md", "reviews/supplement_scientific_luna.json",
        "reviews/main_scientific_luna.md", "reviews/main_scientific_luna.json",
        "reviews/figures_scientific_luna.md", "reviews/figures_scientific_luna.json",
        "notes/main_sol.md", "notes/supplement_sol.md",
        "source_validation_english.json", "catalogue_english.json",
        "create_main_english.py", "create_supplement_english.py", "main_claim_map_english.json",
        "figures/figures_english.tex", "notes/supplement_english_sol.md",
        "notes/supplement_english_integrity_sol.json", "english_supplement_build.json",
        "notes/english_scope_correction.json", "drafts/supplement_body_english002.tex",
        "reviews/english_scientific_luna.md", "reviews/english_scientific_luna.json",
        "reviews/catalogue_translation_luna.md", "reviews/catalogue_translation_luna.json",
        "apply_independent_corrections.py", "drafts/main_english003.tex",
        "drafts/supplement_english006.tex", "drafts/supplement_english007.tex", "drafts/supplement_english008.tex", "drafts/figures_english002.tex",
        "drafts/degree32_proof_english001.tex", "drafts/three_round_degree_proof_english001.tex",
        "reviews/claude_degree32_adjudication_sol.md", "reviews/claude_degree32_adjudication_sol.json",
        "reviews/claude_t3_degree_adjudication_sol.md", "reviews/claude_t3_degree_adjudication_sol.json",
        "reviews/claude_english_independent_root.md",
        "reviews/independent_review_source_delta_luna.md", "reviews/independent_review_source_delta_luna.json",
        "reviews/independent_workflow_luna.md", "reviews/independent_workflow_luna.json",
        "notes/independent_corrections_draft.json", "notes/review_bundle_evidence_audit_sol.md",
        "notes/review_bundle_evidence_audit_sol.json", "history/pre_independent_review/archive.json",
        "figures/english_layout_delta.json", "notes/independent_preflight_failures.json",
    )]
    files.extend(p for p in (s / "english").rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    manifest = s / "claude_consultation_manifest.json"
    cl = common.read(manifest)
    for key in ("terminal_run", "prompt_authorization", "editorial_response", "accepted_root_review"):
        files.append(common.file(cl[key]))
    files.append(common.REPO / "experiments/claude_lab_review_20261014/prompt.txt")
    independent_manifest = s / "claude_independent_consultation_manifest.json"
    independent = common.read(independent_manifest)
    for key in ("prompt", "payload_scope", "direct_user_request",
                "approval_review_initial_rejection", "prompt_authorization",
                "prepared_command", "terminal_run", "raw_result", "stderr_log",
                "response", "accepted_root_review"):
        files.append(common.file(independent[key]))
    if independent.get("source_delta") is not None:
        files.append(common.file(independent["source_delta"]))
    workflow_archive = s / "history/workflow_before_independent_review"
    files.extend(workflow_archive / name for name in
                 ("archive.json", "common.py", "prepare_release.py", "finalization.py"))
    assert all(p.is_file() for p in files)
    release = {
        "status": "ROOT_RELEASE_LAB_REVIEW_0_1",
        "language": "en",
        "baseline_sha256": common.BASELINE_SHA256,
        "math_validation_sha256": common.MATH_REPORT_SHA256,
        "prior_verification_sha256": common.PRIOR_VERIFICATION_SHA256,
        "prior_final_integrity_sha256": common.PRIOR_FINAL_SHA256,
        "prior_goal_receipt_sha256": common.PRIOR_GOAL_SHA256,
        "sources": {k: {"path": common.relative(p), "sha256": common.sha(p)}
                    for k, p in common.DOCUMENTS.items()},
        "catalogue": common.relative(s / "scope/inventory_sol.json"),
        "catalogue_sha256": common.sha(s / "scope/inventory_sol.json"),
        "claude_manifest": common.relative(manifest), "claude_manifest_sha256": common.sha(manifest),
        "claude_independent_manifest": common.relative(independent_manifest),
        "claude_independent_manifest_sha256": common.sha(independent_manifest),
        "workflow_scripts_sha256": {common.relative(s / n): common.sha(s / n) for n in common.WORKFLOW},
        "evidence_sha256": {common.relative(p): common.sha(p) for p in sorted(set(files))},
        "allow_candidate_render": True, "allow_installation": True,
        "new_mathematical_claims_authorized": False, "external_publication": False,
    }
    # Fail before replacing an earlier release if the second consultation is
    # incomplete, lacks exact authorization, or has unresolved findings.
    common.check_independent_review(release)
    if common.RELEASE.exists():
        old = s / "history" / f"root_release_{len(list((s / 'history').glob('root_release_*.json'))) + 1:03d}.json"
        old.parent.mkdir(exist_ok=True)
        shutil.copyfile(common.RELEASE, old)
        common.RELEASE.unlink()
    common.write_once(common.RELEASE, release)
    _, _, checked = common.check_release("allow_candidate_render")
    print(json.dumps({"status": "PASS_REVIEW_RELEASE_FROZEN", "release_sha256": common.sha(common.RELEASE),
                      "sources": {k: v["sha256"] for k, v in checked.items()},
                      "evidence_files": len(release["evidence_sha256"])}))


if __name__ == "__main__":
    main()

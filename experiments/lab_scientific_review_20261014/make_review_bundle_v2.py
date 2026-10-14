#!/usr/bin/env python3
"""Package local first-party review material; no upload and no dependencies copied."""
import hashlib
import json
import zipfile
from pathlib import Path

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    final = SESSION / "final_integrity.json"
    data = json.loads(final.read_text())
    assert data["external_publication"] is False
    independent = data["claude_independent_consultation"]
    assert independent["status"] == "TERMINAL_OK"
    independent_path = REPO / independent["manifest"]
    assert sha(independent_path) == independent["manifest_sha256"]
    target = REPO / "manuscripts/lab_review/review_material_v0_1.zip"
    assert not target.exists()
    paths = {p for p in (REPO / "proofs").rglob("*")
             if p.is_file() and p.suffix in (".md", ".tex", ".py", ".json", ".txt")}
    paths.update(p for p in (REPO / "literature").rglob("*")
                 if p.is_file() and p.suffix in (".md", ".json", ".txt"))
    formal = REPO / "formal/degree_six"
    paths.update(p for p in formal.rglob("*.lean") if ".lake" not in p.relative_to(formal).parts)
    for name in ("lakefile.lean", "lakefile.toml", "lean-toolchain", "lake-manifest.json", "README.md", "FORMALIZATION_PLAN.md"):
        p = formal / name
        if p.is_file():
            paths.add(p)
    for folder in ("examples", "figures", "scope", "literature", "english"):
        paths.update(p for p in (SESSION / folder).rglob("*")
                     if p.is_file() and "__pycache__" not in p.parts and p.suffix in (".py", ".md", ".json", ".tex"))
    paths.update(p for p in (REPO / "manuscripts/lab_review").iterdir()
                 if p.is_file() and p.suffix in (".tex", ".pdf", ".md"))
    for name in ("reports/claims.json", "README.md", "STATE.md", "RESEARCH_QUESTION.md",
                 "manuscripts/degree_six/main_v0_19.tex", "manuscripts/degree_six/prior_art_audit.md",
                 "manuscripts/degree_six/prior_art_audit.json"):
        paths.add(REPO / name)
    for name in ("baseline.json", "registry_before.json", "catalogue.json", "main_claim_map.json", "verification.json", "final_integrity.json",
                 "create_main.py", "create_supplement.py", "references_review.tex", "catalogue_english.json",
                 "create_main_english.py", "create_supplement_english.py", "main_claim_map_english.json",
                 "source_validation_english.json"):
        paths.add(SESSION / name)
    # Explicit cited-file allowlist: no recursive closure of large Lean manifests.
    audit_path = SESSION / "notes/review_bundle_evidence_audit_sol.json"
    audit = json.loads(audit_path.read_text())
    for record in audit["files"]:
        p = REPO / record["path"]
        assert p.is_file() and not p.is_symlink()
        assert p.resolve().is_relative_to(REPO.resolve())
        if record["path"] == "reports/claims.json":
            # Only documentary entries are appended at finalization; both
            # the exact old registry and the certified final registry travel.
            assert record["sha256"] == sha(SESSION / "registry_before.json")
            assert sha(p) == data["registry_after_sha256"]
        elif record["path"] == "experiments/lab_scientific_review_20261014/figures/figures_english.tex":
            # The inventory predates the accepted English layout correction.
            # Match its exact old bytes and the certified final bytes separately.
            assert record["sha256"] == sha(SESSION / "history/pre_independent_review/figures_english.tex")
            assert sha(p) == data["frozen_installed_artifacts_sha256"][record["path"]]
            layout = json.loads((SESSION / "figures/english_layout_delta.json").read_text())
            assert layout["status"] == "PASS_ENGLISH_FIGURE_LAYOUT_DELTA"
            assert layout["english_before_sha256"] == record["sha256"]
            assert layout["english_final_sha256"] == sha(p)
            assert layout["numerical_data_changed"] is False
        else:
            assert sha(p) == record["sha256"], record["path"]
        assert not any(part in (".git", ".lake", "__pycache__", "compiled") for part in p.parts)
        assert p.suffix not in (".olean", ".ilean", ".o", ".so")
        paths.add(p)
    # First-party local imports used by the exact verifiers.
    for folder in ("certificates", "tests", "src/finite_causal"):
        paths.update(p for p in (REPO / folder).rglob("*")
                     if p.is_file() and "__pycache__" not in p.parts
                     and p.suffix in (".py", ".json", ".md", ".txt"))
    # Only flat text/build receipts of G044, not caches or compiled snapshots.
    validation = REPO / "experiments/lean_global_20261012/validation_044"
    paths.update(p for p in validation.iterdir()
                 if p.is_file() and p.suffix in (".log", ".json", ".txt", ".py", ".lean"))
    for folder in ("experiments/manuscript_degree_six_20261012",
                   "experiments/manuscript_stability_20261012"):
        paths.update(p for p in (REPO / folder).iterdir()
                     if p.is_file() and p.suffix in (".py", ".json", ".txt"))
    for name in ("root_release.json", "claude_consultation_manifest.json",
                 "claude_independent_consultation_manifest.json",
                 "reviews/claude_english_independent_root.json",
                 "reviews/claude_english_independent_root.md",
                 "reviews/independent_review_source_delta.json",
                 "reviews/independent_review_source_delta_luna.json",
                 "reviews/independent_review_source_delta_luna.md",
                 "notes/review_bundle_evidence_audit_sol.json",
                 "notes/review_bundle_evidence_audit_sol.md",
                 "drafts/degree32_proof_english001.tex",
                 "drafts/three_round_degree_proof_english001.tex",
                 "drafts/main_english003.tex", "drafts/supplement_english008.tex",
                 "apply_independent_corrections.py"):
        paths.add(SESSION / name)
    manifest_review = json.loads(independent_path.read_text())
    for key in ("response", "accepted_root_review", "prompt_authorization", "payload_scope", "terminal_run"):
        p = REPO / manifest_review[key]
        assert sha(p) == manifest_review[key + "_sha256"]
        paths.add(p)
    # The exact transmitted prompt and the raw service JSON remain in the lab;
    # the local review archive carries the final critique and provenance receipt.
    paths.add(Path(__file__).resolve())
    paths.add(SESSION / "make_review_bundle.py")
    assert all(p.is_file() and p.resolve().is_relative_to(REPO.resolve()) for p in paths)
    assert not any(".git" in p.parts or ".lake" in p.parts for p in paths)
    manifest = {"status": "LOCAL_FIRST_PARTY_REVIEW_MATERIAL", "date": "2026-10-14",
                "scope": "PDFs, sources, all local proof notes and first-party Lean source; not a preconfigured Lean environment",
                "dependencies_bundled": False, "external_publication": False,
                "cited_file_allowlist": str(audit_path.relative_to(REPO)),
                "cited_file_allowlist_sha256": sha(audit_path),
                "all_explicit_cited_evidence_files_bundled": True,
                "recursive_manifest_dependency_closure": False,
                "final_integrity_sha256": sha(final),
                "files_sha256": {str(p.relative_to(REPO)): sha(p) for p in sorted(paths)}}
    readme = """Local material for scientific review

Read manuscripts/lab_review/main_v0_1.pdf and supplement_v0_1.pdf.
Both scientific documents, their figures and the claim catalogue are in English.
The original archived proof notes are in proofs/; the catalogue and claim map
are in experiments/lab_scientific_review_20261014/.
Analytic proofs, exact finite checks and compiled Lean scopes remain distinct.

First-party Lean sources and configuration files are supplied.
Every explicit evidence file in the catalogue and claim map, and the additional
certificate/validation files inventoried from the supplement, is bundled under
its original path. The manifest records each member's exact SHA-256. The final
independent Claude critique and its local adjudication are included separately;
they do not certify the mathematics. Its exact transmitted prompt and raw
service JSON remain in the original laboratory, not this review archive.

Third-party dependencies, caches, compiled objects and external programs
are not bundled. This archive provides access to the cited material;
it is not a preconfigured Lean environment. The PDF certificates retain their
complete provenance in the original repository; not all process archives
are recopied here. Original research records and archival proof notes retain
their source language; they have not been overwritten by the English edition.

This archive has not been sent or published. It includes provenance notes
and is not a blind submission archive. Novelty and priority remain unestablished.
"""
    with zipfile.ZipFile(target, "x", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        archive.writestr("REVIEW_README.txt", readme)
        archive.writestr("bundle_manifest.json", json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
        for p in sorted(paths):
            archive.write(p, str(p.relative_to(REPO)))
    with zipfile.ZipFile(target) as archive:
        assert archive.testzip() is None
        for name, digest in manifest["files_sha256"].items():
            assert hashlib.sha256(archive.read(name)).hexdigest() == digest
    receipt = {"status": "PASS_LOCAL_REVIEW_BUNDLE", "path": str(target.relative_to(REPO)),
               "sha256": sha(target), "files": len(paths), "bytes": target.stat().st_size,
               "all_member_hashes_checked": True, "external_publication": False}
    output = SESSION / "review_bundle_receipt.json"
    assert not output.exists()
    output.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(receipt))


if __name__ == "__main__":
    main()

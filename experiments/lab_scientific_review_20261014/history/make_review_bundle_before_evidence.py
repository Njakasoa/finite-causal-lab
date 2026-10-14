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
    assert all(p.is_file() and p.resolve().is_relative_to(REPO.resolve()) for p in paths)
    assert not any(".git" in p.parts or ".lake" in p.parts for p in paths)
    manifest = {"status": "LOCAL_FIRST_PARTY_REVIEW_MATERIAL", "date": "2026-10-14",
                "scope": "PDFs, sources, all local proof notes and first-party Lean source; not a preconfigured Lean environment",
                "dependencies_bundled": False, "external_publication": False,
                "final_integrity_sha256": sha(final),
                "files_sha256": {str(p.relative_to(REPO)): sha(p) for p in sorted(paths)}}
    readme = """Local material for scientific review

Read manuscripts/lab_review/main_v0_1.pdf and supplement_v0_1.pdf.
Both scientific documents, their figures and the claim catalogue are in English.
The original archived proof notes are in proofs/; the catalogue and claim map
are in experiments/lab_scientific_review_20261014/.
Analytic proofs, exact finite checks and compiled Lean scopes remain distinct.

First-party Lean sources and configuration files are supplied.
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

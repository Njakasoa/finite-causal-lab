#!/usr/bin/env python3
"""Verify and install local 0.17 PDF only after G040 release and final review.

No registry, state, goal or earlier manuscript artifact is modified.
"""
from pathlib import Path
import json
import re
import shutil
import sys

from prepare import (DRAFT, DRAFT_PREFLIGHT, G039, KEY, MANUSCRIPT_STATUS,
                     NEW_NAMES, OLD, OLD_VERIFICATION, OLD_VERIFICATION_SHA256,
                     RELEASE, REPO, REPORT, SESSION, TARGET, accepted_report,
                     audit_render, frozen_baseline, read, render, sha, write)
from compile_wsl import EXPECTED_TOOL_SHA256, TOOLCHAIN, latest_preparation

PDF = TARGET.with_suffix(".pdf")


def latest_attempt():
    folders = sorted(SESSION.glob("attempt[0-9][0-9][0-9]"))
    assert folders, "No archived 0.17 PDF compilation attempt"
    return folders[-1]


def check_pdf(path, names):
    # Use the same already-present PDF library as the accepted 0.16 pipeline;
    # importing it is deferred until after the root/certificate gates.
    import fitz
    with fitz.open(OLD.with_suffix(".pdf")) as previous:
        minimum_pages = len(previous)
    with fitz.open(path) as document:
        text = "\n".join(page.get_text() for page in document)
        assert len(document) >= minimum_pages
        assert "??" not in text and "\ufffd" not in text
        assert "0.17-local" in document[0].get_text()
        for token in ("G040", "FCL-073", "FCL-075", "Penrose"):
            assert token in text, token
        normalized = re.sub(r"\s+", "", text)
        for name in names:
            assert name in normalized, name
        outside = []
        for index, page in enumerate(document, 1):
            assert page.get_text().strip(), index
            for block in page.get_text("dict")["blocks"]:
                for line in block.get("lines", []):
                    for span in line["spans"]:
                        x0, y0, x1, y1 = span["bbox"]
                        if x0 < -1 or y0 < -1 or x1 > page.rect.width+1 or y1 > page.rect.height+1:
                            outside.append([index, span["text"], span["bbox"]])
        assert not outside, outside
        return len(document), outside


def overfull_signatures(log):
    return set(re.findall(r"Overfull \\hbox \([^)]+\)", log))


def main():
    assert sys.argv[1:] == [KEY], "Accepted G040 and explicit root release required"
    previous_report, prior, manuscripts, old_artifacts = frozen_baseline()
    report = accepted_report(previous_report)
    source, previous = TARGET.read_text(), OLD.read_text()
    assert source == render(previous, report), "0.17 must reproduce from the frozen reviewed draft"
    names = audit_render(source, previous, report)
    assert len(names) == 154 + len(NEW_NAMES) == 172
    assert not (SESSION / "verification.json").exists(), "Existing 0.17 certificate is immutable"
    folder = latest_attempt()
    compilation = read(folder / "compilation.json")
    assert compilation["returncode"] == 0
    assert compilation["source_unchanged_during_compilation"] is True
    assert compilation["only_cached"] is True and compilation["shell_escape_disabled"] is True
    assert compilation["document_uploaded"] is False and compilation["external_publication"] is False
    assert compilation["timeout_seconds"] == 540 and compilation["elapsed_seconds"] < 550
    assert compilation["root_release_sha256"] == sha(RELEASE)
    assert "WSL2" in compilation["os_release"]
    toolchain = read(TOOLCHAIN)
    assert toolchain["release"] == "tectonic@0.17.0"
    assert toolchain["executable_sha256"] == EXPECTED_TOOL_SHA256
    assert compilation["tool_sha256"] == EXPECTED_TOOL_SHA256
    assert compilation["toolchain"] == toolchain["release"]
    assert compilation["command"][1:3] == ["--untrusted", "--only-cached"]
    assert compilation["cache_environment"] == toolchain["cache_environment"]
    snapshot = folder / TARGET.name
    output = folder / PDF.name
    console = folder / "console.log"
    tex_log = folder / TARGET.with_suffix(".log").name
    assert compilation["command"][-1] == str(snapshot)
    assert sha(TARGET) == sha(snapshot) == compilation["source_sha256"]
    assert sha(output) == compilation["pdf_sha256"]
    assert sha(console) == compilation["console_sha256"]
    assert sha(tex_log) == compilation["tex_log_sha256"]
    log = console.read_text() + tex_log.read_text()
    assert not re.search(r"Missing character|undefined references|undefined control sequence", log, re.I)
    pages, outside = check_pdf(output, names)
    old_folder = (REPO / prior["compilation"]["source_snapshot"]).parent
    old_log = (old_folder / "console.log").read_text() + (old_folder / OLD.with_suffix(".log").name).read_text()
    assert overfull_signatures(log) <= overfull_signatures(old_log), "New overfull warning"
    review = SESSION / "internal_review.md"
    assert review.is_file()
    review_text = review.read_text()
    for marker in ("REVUE_FINALE_G040_MANUSCRIT_ACHEVEE",
                   "REVUE_VISUELLE_ROOT_G040_MANUSCRIT_ACHEVEE",
                   "REVUE_VISUELLE_LUNA_G040_MANUSCRIT_ACHEVEE"):
        assert marker in review_text, marker
    for digest in (sha(TARGET), sha(output), sha(REPORT)):
        assert digest in review_text, digest
    scope, progress = SESSION / "scope.md", SESSION / "progress_and_remaining.md"
    assert scope.exists() and progress.exists()
    preparation = latest_preparation()
    preparation_meta = read(preparation / "preparation.json")
    assert preparation_meta["source_sha256"] == sha(TARGET)
    assert preparation_meta["lean_validation_sha256"] == sha(REPORT)
    assert sha(preparation / TARGET.name) == sha(TARGET)
    if PDF.exists():
        assert sha(PDF) == sha(output), "Existing 0.17 PDF differs from checked build"
    shutil.copyfile(output, PDF)
    frozen_baseline()
    paths = [TARGET, PDF]
    paths.extend(path for path in SESSION.rglob("*") if path.is_file()
                 and path.name != "verification.json" and path.suffix != ".pyc"
                 and "__pycache__" not in path.parts)
    artifacts = {str(path.relative_to(REPO)): sha(path) for path in paths}
    assert len(manuscripts) == 30 and len(old_artifacts) == 201
    result = {
        "status": MANUSCRIPT_STATUS, "date": "2026-10-14", "version": "0.17-local", "pages": pages,
        "audited_lean_identifiers": names,
        "new_lean_identifiers_checked_against_actual_G040_audit": list(NEW_NAMES),
        "lean_validation": str(REPORT.relative_to(REPO)), "lean_validation_sha256": sha(REPORT),
        "root_release": str(RELEASE.relative_to(REPO)), "root_release_sha256": sha(RELEASE),
        "reviewed_draft": str(DRAFT.relative_to(REPO)), "reviewed_draft_sha256": sha(DRAFT),
        "reviewed_draft_preflight_sha256": sha(DRAFT_PREFLIGHT),
        "previous_local_verification": str(OLD_VERIFICATION.relative_to(REPO)),
        "previous_local_verification_sha256": OLD_VERIFICATION_SHA256,
        "lean_modules": len(report["builds"]), "lean_audited_declarations": report["audited_declarations"],
        "lean_new_audited_declarations": report["new_audited_declarations"],
        "lean_freshly_recompiled_modules": report["freshly_recompiled_modules"],
        "all_14_mathematical_statements_and_13_proofs_preserved": True,
        "all_15_bibliographic_entries_preserved": True,
        "all_154_previous_lean_identifiers_preserved": True,
        "previous_v0_2_through_v0_16_preserved": True,
        "frozen_previous_manuscript_artifacts_sha256": manuscripts,
        "frozen_previous_verification_artifacts_sha256": old_artifacts,
        "preserved_previous_manuscript_artifact_count": 30,
        "preserved_previous_verification_artifact_count": 201,
        "outside_page_text": outside, "unresolved_references": False, "missing_characters": False,
        "compilation": compilation,
        "typographic_warnings": [line for line in log.splitlines() if "Overfull" in line or "Underfull" in line],
        "new_overfull_warnings": [],
        "author_internal_review": str(review.relative_to(REPO)),
        "novelty_established": False, "goal_complete": False, "external_publication": False,
        "artifacts_sha256": artifacts,
        "registry_draft": {
            "date": "2026-10-14", "version": "0.17-local",
            "source": str(TARGET.relative_to(REPO)), "source_sha256": sha(TARGET),
            "status": "G040 synchronisé : noyau complet, pseudo-inverse construite, classes zéro/positif, égalité exacte éventuelle et constantes inverse-puissance à période commune. Raccord causal général, correspondances D6/générales/opérationnelles et antériorité ouverts ; non soumis."},
        "registry_output": {
            "date": "2026-10-14", "version": "0.17-local", "pages": pages,
            "path": str(PDF.relative_to(REPO)), "sha256": sha(PDF),
            "verification": str((SESSION / "verification.json").relative_to(REPO)),
            "status": "Compilation WSL Tectonic épinglée réussie ; 172 noms Lean audités, références résolues, aucun nouvel overfull ni texte hors page ; non publié."},
    }
    write(SESSION / "verification.json", result)
    print(json.dumps({"status": result["status"], "pages": pages, "pdf_sha256": sha(PDF),
        "source_sha256": sha(TARGET), "lean_validation_sha256": sha(REPORT)}, ensure_ascii=False))


if __name__ == "__main__":
    main()

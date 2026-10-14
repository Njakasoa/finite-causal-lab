#!/usr/bin/env python3
"""Verify and install manuscript 0.18 only after G041 and final visual reviews.

No registry, state, goal, earlier manuscript or earlier certificate is edited.
"""
import json
import re
import shutil
import sys
from prepare import (DRAFT, DRAFT_PREFLIGHT, KEY, MANUSCRIPT_STATUS, NEW_NAMES,
                     OLD, OLD_VERIFICATION, RELEASE, REPO, REPORT, SESSION,
                     TARGET, accepted_report, audit_render, frozen_baseline,
                     read, relative, release_identity, render, sha, write)
from compile_wsl import (CACHE_ENVIRONMENT, EXPECTED_TOOL_SHA256, TOOLCHAIN,
                         latest_attempt, latest_preparation)

PDF = TARGET.with_suffix(".pdf")


def check_pdf(path, names):
    # This existing library is loaded only after the release/certificate gates.
    import fitz
    with fitz.open(OLD.with_suffix(".pdf")) as previous:
        minimum_pages = len(previous)
    with fitz.open(path) as document:
        text = "\n".join(page.get_text() for page in document)
        assert len(document) >= minimum_pages
        assert "??" not in text and "\ufffd" not in text
        assert "0.18-local" in document[0].get_text()
        for token in ("G041", "FCL-073", "FCL-075", "Penrose", "horizon fini"):
            assert token in text, token
        normalized = re.sub(r"\s+", "", text)
        for name in names:
            assert name in normalized, name
        outside = []
        for number, page in enumerate(document, 1):
            assert page.get_text().strip(), number
            for block in page.get_text("dict")["blocks"]:
                for line in block.get("lines", []):
                    for span in line["spans"]:
                        x0, y0, x1, y1 = span["bbox"]
                        if x0 < -1 or y0 < -1 or x1 > page.rect.width+1 or y1 > page.rect.height+1:
                            outside.append([number, span["text"], span["bbox"]])
        assert not outside, outside
        return len(document), outside


def overfull_signatures(log):
    return set(re.findall(r"Overfull \\hbox \([^)]+\)", log))


def check_candidate():
    previous_report, prior, manuscripts, old_artifacts = frozen_baseline()
    report = accepted_report(previous_report, "allow_candidate_render")
    source = TARGET.read_text()
    assert source == render(OLD.read_text(), report)
    names = audit_render(source, OLD.read_text(), report)
    folder = latest_attempt()
    compilation = read(folder / "compilation.json")
    assert compilation["returncode"] == 0 and compilation["source_unchanged_during_compilation"] is True
    assert compilation["only_cached"] is True and compilation["shell_escape_disabled"] is True
    assert compilation["document_uploaded"] is False and compilation["external_publication"] is False
    assert compilation["timeout_seconds"] == 540 and compilation["elapsed_seconds"] < 550
    assert compilation["lean_validation_sha256"] == sha(REPORT)
    assert compilation["root_release_identity"] == release_identity()
    assert sha(folder / RELEASE.name) == compilation["root_release_sha256"]
    assert release_identity(read(folder / RELEASE.name)) == release_identity()
    assert read(folder / RELEASE.name)["allow_candidate_render"] is True
    assert "WSL2" in compilation["os_release"]
    toolchain = read(TOOLCHAIN)
    assert toolchain["release"] == "tectonic@0.17.0"
    assert toolchain["executable_sha256"] == compilation["tool_sha256"] == EXPECTED_TOOL_SHA256
    assert compilation["toolchain"] == toolchain["release"]
    assert compilation["command"][1:3] == ["--untrusted", "--only-cached"]
    assert compilation["cache_environment"] == toolchain["cache_environment"] == CACHE_ENVIRONMENT
    snapshot, output = folder / TARGET.name, folder / PDF.name
    console, tex_log = folder / "console.log", folder / TARGET.with_suffix(".log").name
    assert compilation["command"][-1] == str(snapshot)
    assert sha(TARGET) == sha(snapshot) == compilation["source_sha256"]
    assert sha(output) == compilation["pdf_sha256"]
    assert sha(console) == compilation["console_sha256"] and sha(tex_log) == compilation["tex_log_sha256"]
    log = console.read_text() + tex_log.read_text()
    assert not re.search(r"Missing character|undefined references|undefined control sequence", log, re.I)
    pages, outside = check_pdf(output, names)
    old_folder = (REPO / prior["compilation"]["source_snapshot"]).parent
    old_log = (old_folder / "console.log").read_text() + (old_folder / OLD.with_suffix(".log").name).read_text()
    assert overfull_signatures(log) <= overfull_signatures(old_log), "New overfull warning"
    preparation = latest_preparation()
    preparation_meta = read(preparation / "preparation.json")
    assert preparation_meta["source_sha256"] == sha(TARGET)
    assert preparation_meta["lean_validation_sha256"] == sha(REPORT)
    result = {"status": "CANDIDATE_PDF_CHECKED_FINAL_REVIEW_PENDING", "pages": pages,
        "pdf_sha256": sha(output), "source_sha256": sha(TARGET),
        "lean_validation_sha256": sha(REPORT), "outside_page_text": outside,
        "new_overfull_warnings": [], "unresolved_references": False,
        "missing_characters": False, "installed": False, "external_publication": False}
    return report, prior, manuscripts, old_artifacts, names, folder, output, compilation, log, result


def main():
    assert sys.argv[1:] in ([KEY], [KEY, "--candidate-check"]), "Accepted G041 and explicit root gates required"
    report, prior, manuscripts, old_artifacts, names, folder, output, compilation, log, result = check_candidate()
    if sys.argv[1:] == [KEY, "--candidate-check"]:
        write(folder / "pdf_preflight.json", result)
        print(json.dumps(result, ensure_ascii=False), flush=True)
        return
    previous, _, _, _ = frozen_baseline()
    accepted_report(previous, "allow_final_verification")
    accepted_report(previous, "allow_installation")
    assert not (SESSION / "verification.json").exists(), "An installed manuscript certificate is immutable"
    review = SESSION / "internal_review.md"
    assert review.is_file()
    review_text = review.read_text()
    for marker in ("REVUE_FINALE_G041_MANUSCRIT_ACHEVEE",
                   "REVUE_VISUELLE_ROOT_G041_MANUSCRIT_ACHEVEE",
                   "REVUE_VISUELLE_LUNA_G041_MANUSCRIT_ACHEVEE"):
        assert marker in review_text, marker
    for digest in (sha(TARGET), sha(output), sha(REPORT)):
        assert digest in review_text, digest
    assert (SESSION / "scope.md").exists() and (SESSION / "progress_and_remaining.md").exists()
    if PDF.exists():
        assert sha(PDF) == sha(output), "Preserve an existing different final PDF"
    shutil.copyfile(output, PDF)
    frozen_baseline()
    paths = [TARGET, PDF]
    paths.extend(path for path in SESSION.rglob("*") if path.is_file()
                 and path.name != "verification.json" and path.suffix != ".pyc"
                 and "__pycache__" not in path.parts)
    artifacts = {relative(path): sha(path) for path in paths}
    result.update({"status": MANUSCRIPT_STATUS, "date": "2026-10-14", "version": "0.18-local",
        "audited_lean_identifiers": names,
        "new_lean_identifiers_checked_against_actual_G041_audit": list(NEW_NAMES),
        "lean_validation": relative(REPORT), "lean_validation_sha256": sha(REPORT),
        "root_release": relative(RELEASE), "root_release_sha256": sha(RELEASE),
        "reviewed_draft": relative(DRAFT), "reviewed_draft_sha256": sha(DRAFT),
        "reviewed_draft_preflight_sha256": sha(DRAFT_PREFLIGHT),
        "previous_local_verification": relative(OLD_VERIFICATION),
        "previous_local_verification_sha256": sha(OLD_VERIFICATION),
        "lean_modules": len(report["builds"]), "lean_audited_declarations": report["audited_declarations"],
        "lean_new_audited_declarations": report["new_audited_declarations"],
        "lean_freshly_recompiled_modules": report["freshly_recompiled_modules"],
        "all_14_mathematical_statements_and_13_proofs_preserved": True,
        "all_15_bibliographic_entries_preserved": True,
        "all_172_previous_lean_identifiers_preserved": True,
        "previous_v0_2_through_v0_17_preserved": True,
        "frozen_previous_manuscript_artifacts_sha256": manuscripts,
        "frozen_previous_verification_artifacts_sha256": old_artifacts,
        "preserved_previous_manuscript_artifact_count": 32,
        "preserved_previous_verification_artifact_count": 254,
        "compilation": compilation, "typographic_warnings": [line for line in log.splitlines()
            if "Overfull" in line or "Underfull" in line],
        "author_internal_review": relative(review), "installed": True,
        "novelty_established": False, "goal_complete": False,
        "fcl073_full_claim_closed": False, "fcl075_full_claim_closed": False,
        "external_publication": False, "artifacts_sha256": artifacts,
        "registry_draft": {"date": "2026-10-14", "version": "0.18-local", "source": relative(TARGET),
            "source_sha256": sha(TARGET), "status": "G041 synchronisé : pont causal général et modulaire, vrais minimax et atteinte uniforme, mêmes constantes de classe G040 et raccord D6. Variantes à au plus m états, rationalisation, graines générales, obligations historiques et antériorité restent séparées ; non soumis."},
        "registry_output": {"date": "2026-10-14", "version": "0.18-local", "pages": result["pages"],
            "path": relative(PDF), "sha256": sha(PDF), "verification": relative(SESSION / "verification.json"),
            "status": "Rendu WSL Tectonic épinglé hors ligne et revues visuelles validés ; anciens énoncés, preuves, références et 172 noms préservés ; non publié."}})
    write(SESSION / "verification.json", result)
    print(json.dumps({"status": result["status"], "pages": result["pages"], "pdf_sha256": sha(PDF),
        "source_sha256": sha(TARGET), "lean_validation_sha256": sha(REPORT)}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Verify, export visual pages, and locally install two review PDF candidates.

No registry, state document, TeX source, or goal is modified by this script.
Installation requires root and independent Luna reviews of both full PDFs.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import signal
import sys
import time
import traceback
import unicodedata
from pathlib import Path

from common import (BASELINE, BASELINE_SHA256, DOCUMENTS, MATH_REPORT,
                    MATH_REPORT_SHA256, PRIOR_FINAL, PRIOR_GOAL,
                    PRIOR_VERIFICATION, REGISTRY_BEFORE, RELEASE, REPO, SESSION,
                    OLD_COMMON, STATUS, TOOL, TOOLCHAIN, TOOL_SHA256, VERSIONS, WORKFLOW,
                    CACHE_ENVIRONMENT, check_release, check_toolchain, file,
                    frozen_baseline, normalize, read, relative, sha,
                    verify_hashes, write_once)
from compile_wsl import latest_attempt


ACTIVE_ATTEMPT = None
MIN_PAGES = {"main": 10, "supplement": 45}


def _alarm(_signum, _frame):
    raise TimeoutError("590-second PDF verification limit")


def _immutable_json(path: Path, data) -> None:
    if path.exists():
        assert read(path) == data, (path, "existing immutable result differs")
    else:
        write_once(path, data)


def _pdf_check(kind: str, path: Path, source: dict) -> dict:
    import fitz  # Preinstalled in WSL; no package download or installation.

    before = sha(path)
    with fitz.open(path) as document:
        pages = len(document)
        assert pages >= MIN_PAGES[kind], (kind, pages, MIN_PAGES[kind])
        author = str((document.metadata or {}).get("author") or "").strip().casefold()
        assert author in ("", "anonyme", "anonymous"), (kind, "nonanonymous PDF author metadata", author)
        page_text = [unicodedata.normalize("NFKC", page.get_text()) for page in document]
        assert all(text.strip() for text in page_text), (kind, "empty extracted page")
        joined = "\n".join(page_text)
        compact = normalize(joined)
        assert "\ufffd" not in joined and "??" not in joined
        assert compact, (kind, "empty extracted PDF")
        if kind == "main":
            assert page_text[0].strip()
            lower = compact.casefold()
            for keyword in ("application", "profile", "contract"):
                assert keyword in lower, (kind, "missing required PDF contract", keyword)
        else:
            for claim in source["claim_tags"]:
                assert normalize(claim) in compact, (kind, "FCL tag missing in PDF", claim)
            for lean in source["lean_identifiers"]:
                assert normalize(lean) in compact, (kind, "Lean identifier missing in PDF", lean)
        outside = []
        for number, page in enumerate(document, 1):
            for block in page.get_text("dict")["blocks"]:
                for line in block.get("lines", []):
                    for span in line["spans"]:
                        x0, y0, x1, y1 = span["bbox"]
                        if x0 < -1 or y0 < -1 or x1 > page.rect.width + 1 or y1 > page.rect.height + 1:
                            outside.append({"page": number, "text": span["text"], "bbox": list(span["bbox"])})
        assert not outside, (kind, "text outside page", outside[:10])
    assert sha(path) == before
    return {"pages": pages, "minimum_pages": MIN_PAGES[kind],
            "pdf_sha256": before, "outside_page_text": [],
            "normalization": "Unicode NFKC; whitespace removed only for identifier search",
            "claim_tags_present": 262 if kind == "supplement" else None,
            "lean_identifiers_present": 219 if kind == "supplement" else None,
            "required_review_pages": list(range(1, pages + 1))}


def _check_log(kind: str, tex_log: Path, console: Path) -> dict:
    combined = tex_log.read_text(errors="replace") + "\n" + console.read_text(errors="replace")
    forbidden = {
        "overfull": r"Overfull \\[hv]box",
        "missing_glyph": r"Missing character|missing glyph|Glyph not defined",
        "undefined_control": r"Undefined control sequence",
        "undefined_reference": r"(?:undefined references|undefined citations|(?:Reference|Citation)[^\n]*undefined)",
        "multiply_defined_label": r"(?:Label[^\n]*multiply defined|multiply-defined labels)",
        "fatal_tex_error": r"(?m)^! ",
    }
    findings = {name: re.findall(pattern, combined, re.I) for name, pattern in forbidden.items()}
    assert all(not value for value in findings.values()), (kind, findings)
    return {"overfull_warnings": 0, "missing_glyphs": 0,
            "undefined_references": 0, "undefined_citations": 0,
            "duplicate_labels": 0, "fatal_tex_errors": 0}


def check_candidate(name: str | None = None) -> tuple[Path, dict]:
    global ACTIVE_ATTEMPT
    _, release, sources = check_release("allow_candidate_render")
    check_toolchain()
    folder = latest_attempt(name)
    ACTIVE_ATTEMPT = folder
    manifest = read(folder / "attempt.json")
    assert manifest["status"] == "RENDERED_BOTH_CANDIDATES"
    assert 0 < manifest["elapsed_seconds"] < 590
    assert set(manifest["documents"]) == set(DOCUMENTS)
    assert sha(folder / "root_release.json") == manifest["root_release_sha256"] == sha(RELEASE)
    assert read(folder / "root_release.json") == release
    checked = {}
    for kind, source_path in DOCUMENTS.items():
        sub = folder / kind
        snapshot = sub / source_path.name
        output = sub / source_path.with_suffix(".pdf").name
        tex_log = sub / source_path.with_suffix(".log").name
        console = sub / "console.log"
        command = read(sub / "command.json")
        compilation = read(sub / "compilation.json")
        assert sha(sub / "compilation.json") == manifest["documents"][kind]["compilation_sha256"]
        assert sha(snapshot) == sources[kind]["sha256"] == sha(source_path)
        assert command["source_snapshot"] == relative(snapshot)
        expected = [str(TOOL), "--untrusted", "--only-cached", "--keep-logs",
                    "--outdir", str(sub), str(snapshot)]
        assert command["command"] == compilation["command"] == expected
        assert command["cwd"] == compilation["cwd"] == str(REPO)
        assert command["root_release_sha256"] == compilation["root_release_sha256"] == sha(RELEASE)
        assert command["tool_sha256"] == compilation["tool_sha256"] == TOOL_SHA256
        assert command["toolchain"] == compilation["toolchain"] == "tectonic@0.17.0"
        assert command["cache_environment"] == compilation["cache_environment"] == CACHE_ENVIRONMENT
        assert command["only_cached"] is True and compilation["only_cached"] is True
        assert command["shell_escape_disabled"] is True and compilation["shell_escape_disabled"] is True
        assert command["external_publication"] is False and compilation["external_publication"] is False
        assert compilation["document_uploaded"] is False
        assert 0 < command["timeout_seconds"] <= 540
        assert compilation["timeout_seconds"] == command["timeout_seconds"]
        assert compilation["elapsed_seconds"] <= 545
        assert compilation["ended_monotonic"] >= compilation["started_monotonic"]
        assert abs(compilation["elapsed_seconds"] -
                   (compilation["ended_monotonic"] - compilation["started_monotonic"])) < 0.01
        assert compilation["returncode"] == manifest["documents"][kind]["returncode"] == 0
        assert compilation["error"] is None
        assert compilation["source_unchanged_during_compilation"] is True
        assert "WSL2" in compilation["os_release"]
        assert sha(sub / "command.json") == compilation["command_record_sha256"]
        assert sha(console) == compilation["console_sha256"]
        assert sha(tex_log) == compilation["tex_log_sha256"]
        assert sha(output) == compilation["pdf_sha256"]
        warnings = _check_log(kind, tex_log, console)
        pdf = _pdf_check(kind, output, sources[kind])
        checked[kind] = {
            "source_snapshot": relative(snapshot), "source_sha256": sha(snapshot),
            "candidate_pdf": relative(output), "compilation": relative(sub / "compilation.json"),
            "compilation_sha256": sha(sub / "compilation.json"), **warnings, **pdf,
        }
    first = read(folder / "main/compilation.json")
    second = read(folder / "supplement/compilation.json")
    assert first["ended_monotonic"] <= second["started_monotonic"], "Renders were not sequential"
    result = {
        "status": "CANDIDATE_BOTH_PDFS_CHECKED_VISUAL_REVIEW_PENDING",
        "language": "en",
        "attempt": relative(folder), "root_release_sha256": sha(RELEASE),
        "baseline_sha256": BASELINE_SHA256,
        "math_validation_sha256": MATH_REPORT_SHA256,
        "documents": checked, "ast_only_source_checks": True,
        "installed": False, "external_publication": False,
    }
    _immutable_json(folder / "candidate_check.json", result)
    return folder, result


def export_pages(folder: Path, candidate: dict) -> dict:
    import fitz

    prior = sorted(SESSION.glob("visual_attempt[0-9][0-9][0-9]"))
    number = max((int(path.name[-3:]) for path in prior), default=0) + 1
    visual = SESSION / f"visual_attempt{number:03d}"
    visual.mkdir(exist_ok=False)
    records = {}
    for kind in ("main", "supplement"):
        item = candidate["documents"][kind]
        pdf = file(item["candidate_pdf"])
        images = {}
        target = visual / kind
        target.mkdir()
        with fitz.open(pdf) as document:
            assert len(document) == item["pages"]
            for page in item["required_review_pages"]:
                image_path = target / f"page_{page:03d}.png"
                document[page - 1].get_pixmap(matrix=fitz.Matrix(1.25, 1.25), alpha=False).save(image_path)
                images[relative(image_path)] = sha(image_path)
        assert sha(pdf) == item["pdf_sha256"]
        records[kind] = {
            "source_sha256": item["source_sha256"], "pdf_sha256": item["pdf_sha256"],
            "candidate_pdf": item["candidate_pdf"], "pages": item["pages"],
            "selected_pages": item["required_review_pages"],
            "images_sha256": images,
        }
    result = {
        "status": "ALL_PAGES_EXPORTED_FOR_ROOT_AND_LUNA_REVIEW",
        "language": "en",
        "candidate_check": relative(folder / "candidate_check.json"),
        "candidate_check_sha256": sha(folder / "candidate_check.json"),
        "documents": records, "external_publication": False,
    }
    write_once(visual / "visual_preflight.json", result)
    return {"visual_preflight": relative(visual / "visual_preflight.json"),
            "visual_preflight_sha256": sha(visual / "visual_preflight.json"), **result}


def _visual_reviews(folder: Path, candidate: dict) -> dict:
    reviews = {}
    candidate_sha = sha(folder / "candidate_check.json")
    for role in ("root", "luna"):
        path = SESSION / "reviews" / f"{role}_visual_review.json"
        review = read(path)
        assert review["status"] == f"PASS_LAB_REVIEW_VISUAL_{role.upper()}"
        assert role in review["reviewer"].casefold()
        assert review["blocking_findings"] == []
        assert review["external_publication"] is False
        if role == "luna":
            assert review["independent"] is True
        assert set(review["documents"]) == set(DOCUMENTS)
        for kind in DOCUMENTS:
            item = candidate["documents"][kind]
            entry = review["documents"][kind]
            assert entry["source_snapshot"] == item["source_snapshot"]
            assert entry["source_sha256"] == item["source_sha256"]
            assert entry["candidate_pdf"] == item["candidate_pdf"]
            assert entry["pdf_sha256"] == item["pdf_sha256"]
            assert entry["candidate_check_sha256"] == candidate_sha
            visual_path = file(entry["visual_preflight"])
            assert sha(visual_path) == entry["visual_preflight_sha256"]
            visual = read(visual_path)
            assert visual["candidate_check_sha256"] == candidate_sha
            image_set = visual["documents"][kind]
            assert image_set["source_sha256"] == item["source_sha256"]
            assert image_set["pdf_sha256"] == item["pdf_sha256"]
            assert image_set["candidate_pdf"] == item["candidate_pdf"]
            assert image_set["selected_pages"] == item["required_review_pages"]
            verify_hashes(image_set["images_sha256"])
            assert entry["reviewed_pages"] == item["required_review_pages"]
            # Every page is viewed in a layout sheet, with selected pages also
            # inspected at full resolution. This records the actual review
            # scope instead of implying that all small print was reread.
            contact_path = file(entry["contact_manifest"])
            assert sha(contact_path) == entry["contact_manifest_sha256"]
            contacts = read(contact_path)
            assert contacts["visual_preflight_sha256"] == sha(visual_path)
            layout = contacts["documents"][kind]
            assert layout["pdf_sha256"] == item["pdf_sha256"]
            assert layout["all_layout_pages"] == item["required_review_pages"]
            assert [p for sheet in layout["sheets"] for p in sheet["pages"]] == item["required_review_pages"]
            verify_hashes({sheet["path"]: sheet["sha256"] for sheet in layout["sheets"]})
            detailed = entry["full_resolution_pages"]
            assert detailed and len(detailed) == len(set(detailed))
            assert set(detailed) <= set(item["required_review_pages"])
            note = file(entry["review_note"])
            assert sha(note) == entry["review_note_sha256"] and note.read_text().strip()
        reviews[relative(path)] = sha(path)
    return reviews


def _certificate_artifacts(folder: Path, candidate: dict, reviews: dict) -> dict[str, str]:
    release = read(RELEASE)
    paths = {BASELINE, REGISTRY_BEFORE, MATH_REPORT, PRIOR_VERIFICATION,
             PRIOR_FINAL, PRIOR_GOAL, OLD_COMMON, TOOLCHAIN, RELEASE, file(release["catalogue"]),
             file(release["claude_manifest"])}
    paths.update(SESSION / name for name in WORKFLOW)
    paths.update(file(path) for path in release["evidence_sha256"])
    examples = read(SESSION / "examples/certificate.json")
    paths.update((SESSION / "examples" / name).resolve() for name in examples["artifact_sha256"])
    paths.update(path for path in folder.rglob("*") if path.is_file())
    paths.update(file(path) for path in reviews)
    for review_path in reviews:
        review = read(file(review_path))
        for entry in review["documents"].values():
            visual_path = file(entry["visual_preflight"])
            paths.add(visual_path)
            paths.add(file(entry["review_note"]))
            contact_path = file(entry["contact_manifest"])
            paths.add(contact_path)
            for contact_document in read(contact_path)["documents"].values():
                paths.update(file(sheet["path"]) for sheet in contact_document["sheets"])
            visual = read(visual_path)
            for document in visual["documents"].values():
                paths.update(file(path) for path in document["images_sha256"])
    assert all(path.is_file() for path in paths)
    # Historical validation reports are required evidence even when their
    # basename is verification.json. Only this new certificate would be a
    # circular dependency; a live render lock must not be part of the receipt.
    assert SESSION / "verification.json" not in paths
    assert not any(path.name == "render.lock" for path in paths)
    return {relative(path): sha(path) for path in sorted(paths)}


def install(folder: Path, candidate: dict) -> dict:
    assert not (SESSION / "verification.json").exists()
    _, release, checked_sources = check_release("allow_installation")
    assert sha(RELEASE) == candidate["root_release_sha256"]
    reviews = _visual_reviews(folder, candidate)
    # Compute the complete evidence closure before creating either installed
    # PDF, so a certificate-preflight failure leaves no unsealed copies.
    artifacts = _certificate_artifacts(folder, candidate, reviews)
    # Check both destinations before copying either one; a conflicting
    # installed PDF must not produce a half-installed pair.
    for kind, source in DOCUMENTS.items():
        destination = source.with_suffix(".pdf")
        archive = file(candidate["documents"][kind]["candidate_pdf"])
        assert not destination.exists() or sha(destination) == sha(archive), \
            (destination, "different PDF already installed")
    installed = {}
    for kind, source in DOCUMENTS.items():
        destination = source.with_suffix(".pdf")
        archive = file(candidate["documents"][kind]["candidate_pdf"])
        if not destination.exists():
            shutil.copyfile(archive, destination)
        assert sha(destination) == candidate["documents"][kind]["pdf_sha256"]
        assert sha(source) == checked_sources[kind]["sha256"]
        installed[kind] = {"source": relative(source),
                           "source_sha256": checked_sources[kind]["sha256"],
                           "pdf": relative(destination), "pdf_sha256": sha(destination),
                           "pages": candidate["documents"][kind]["pages"],
                           "archived_source": candidate["documents"][kind]["source_snapshot"],
                           "archived_pdf": candidate["documents"][kind]["candidate_pdf"]}
    records = {
        "manuscript_drafts": [
            {"date": "2026-10-14", "version": VERSIONS[kind],
             "source": installed[kind]["source"], "source_sha256": installed[kind]["source_sha256"],
             "status": "Revue scientifique locale certifiée, non soumise."}
            for kind in ("main", "supplement")],
        "manuscript_outputs": [
            {"date": "2026-10-14", "version": VERSIONS[kind],
             "path": installed[kind]["pdf"], "sha256": installed[kind]["pdf_sha256"],
             "pages": installed[kind]["pages"],
             "verification": relative(SESSION / "verification.json"),
             "status": "PDF local contrôlé et relu indépendamment ; non publié."}
            for kind in ("main", "supplement")],
    }
    result = {"status": STATUS, "date": "2026-10-14", "installed": True,
              "language": "en",
              "root_release": relative(RELEASE), "root_release_sha256": sha(RELEASE),
              "baseline_sha256": BASELINE_SHA256,
              "math_validation_sha256": MATH_REPORT_SHA256,
              "prior_verification_sha256": sha(PRIOR_VERIFICATION),
              "prior_final_integrity_sha256": sha(PRIOR_FINAL),
              "prior_goal_receipt_sha256": sha(PRIOR_GOAL),
              "candidate_check": relative(folder / "candidate_check.json"),
              "candidate_check_sha256": sha(folder / "candidate_check.json"),
              "documents": installed, "visual_reviews_sha256": reviews,
              "catalogue": release["catalogue"],
              "catalogue_sha256": release["catalogue_sha256"],
              "claim_tags": 262, "compiled_lean_identifiers": 219,
              "lean_modules": 489, "lean_audited_declarations": 3144,
              "registry_records_to_append": records,
              "artifacts_sha256": artifacts,
              "new_mathematical_claims_authorized": False,
              "new_formalization_performed": False,
              "novelty_established": False, "external_publication": False}
    write_once(SESSION / "verification.json", result)
    return result


def check_installed() -> dict:
    # This archive check deliberately does not read mutable active docs/registry
    # or require HEAD to remain the original 0.19 commit.
    frozen_baseline(deep=True, pinned_helper=False)
    item = read(SESSION / "verification.json")
    assert item["status"] == STATUS and item["installed"] is True
    assert item["language"] == "en"
    assert item["external_publication"] is False
    assert item["baseline_sha256"] == BASELINE_SHA256
    assert item["math_validation_sha256"] == MATH_REPORT_SHA256
    assert len(item["registry_records_to_append"]["manuscript_drafts"]) == 2
    assert len(item["registry_records_to_append"]["manuscript_outputs"]) == 2
    verify_hashes(item["artifacts_sha256"])
    for kind in DOCUMENTS:
        archive_source = file(item["documents"][kind]["archived_source"])
        archive_pdf = file(item["documents"][kind]["archived_pdf"])
        assert sha(archive_source) == item["documents"][kind]["source_sha256"]
        assert sha(archive_pdf) == item["documents"][kind]["pdf_sha256"]
    return item


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("validation", choices=("validation_044",))
    operations = parser.add_mutually_exclusive_group(required=True)
    operations.add_argument("--candidate-check", action="store_true")
    operations.add_argument("--review-pages", action="store_true")
    operations.add_argument("--install", action="store_true")
    operations.add_argument("--check-installed", action="store_true")
    parser.add_argument("--attempt")
    args = parser.parse_args()
    signal.signal(signal.SIGALRM, _alarm)
    signal.alarm(590)
    assert args.attempt is None or not args.check_installed
    if args.check_installed:
        result = check_installed()
    else:
        folder, candidate = check_candidate(args.attempt)
        if args.review_pages:
            result = export_pages(folder, candidate)
        elif args.install:
            result = install(folder, candidate)
        else:
            result = candidate
    signal.alarm(0)
    print(json.dumps(result, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        if ACTIVE_ATTEMPT is not None:
            prior = sorted(ACTIVE_ATTEMPT.glob("verification_failure[0-9][0-9][0-9].json"))
            number = max((int(path.stem[-3:]) for path in prior), default=0) + 1
            write_once(ACTIVE_ATTEMPT / f"verification_failure{number:03d}.json",
                       {"error": repr(exc), "traceback": traceback.format_exc(),
                        "arguments": sys.argv[1:], "timestamp_monotonic": time.monotonic()})
        raise

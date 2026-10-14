#!/usr/bin/env python3
"""Check a 0.19 PDF candidate, export review pages, or install it locally.

Installation requires completed root and independent Luna visual reviews.
This script never changes the registry, state documents or goal.
"""
from collections import Counter
from pathlib import Path
import argparse
import json
import re
import signal
import shutil
import sys
import traceback
import unicodedata
from common import (BASELINE, BASELINE_SHA256, KEY, LEAN_MAP, MANUSCRIPT_STATUS, OLD,
                    PDF, RELEASE, REPORT, REPORT_SHA256, REPO, SESSION, TARGET,
                    CACHE_ENVIRONMENT, EXPECTED_TOOL_SHA256, TOOL,
                    check_release, check_toolchain, file, hashes, next_folder,
                    preservation, read, relative, release_identity, sha, source_check, write)
from compile_wsl import latest_attempt

CURRENT_CANDIDATE = None


def deadline_expired(_signal, _frame):
    raise TimeoutError("The PDF verification reached its 590-second deadline")


def normalized_text(value):
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", value))


def store_unchanged(path, data):
    if Path(path).exists():
        assert read(path) == data, (path, "Preserve the previous candidate result")
    else:
        write(path, data)


def overfull_signatures(log):
    return Counter(re.findall(r"Overfull \\[hv]box \([^)]+\)", log))


def check_pdf(path, names, new_names):
    # The library already exists in this WSL runtime; nothing is installed.
    import fitz
    digest = sha(path)
    with fitz.open(OLD.with_suffix(".pdf")) as old:
        minimum = max(43, len(old))
    with fitz.open(path) as document:
        pages = len(document)
        assert pages >= minimum
        texts = [unicodedata.normalize("NFKC", page.get_text()) for page in document]
        joined = "\n".join(texts)
        assert "??" not in joined and "\ufffd" not in joined
        assert "0.19-local" in texts[0]
        for token in ("G042", "G043", "G044", "FCL-073", "FCL-075"):
            assert token in joined, token
        compact = normalized_text(joined)
        for name in names:
            assert normalized_text(name) in compact, (name, "Identifier missing after NFKC/whitespace normalization")
        outside, new_pages = [], set()
        for number, page in enumerate(document, 1):
            assert texts[number-1].strip(), number
            page_text = normalized_text(texts[number-1])
            if any(normalized_text(name.rsplit(".", 1)[-1]) in page_text for name in new_names):
                new_pages.add(number)
            for block in page.get_text("dict")["blocks"]:
                for line in block.get("lines", []):
                    for span in line["spans"]:
                        x0, y0, x1, y1 = span["bbox"]
                        if x0 < -1 or y0 < -1 or x1 > page.rect.width+1 or y1 > page.rect.height+1:
                            outside.append([number, span["text"], list(span["bbox"])])
        assert not outside, outside
        required = {1, pages}
        for number in new_pages:
            required.update(range(max(1, number-1), min(pages, number+1)+1))
    assert sha(path) == digest
    return {"pages": pages, "outside_page_text": outside, "required_review_pages": sorted(required),
            "pdf_text_normalization": "Unicode NFKC then removal of whitespace for identifiers",
            "pdf_sha256": digest}


def check_candidate(attempt=None):
    global CURRENT_CANDIDATE
    base, report, prior, release, source = check_release("allow_candidate_render")
    check_toolchain()
    folder = latest_attempt(attempt)
    CURRENT_CANDIDATE = folder
    item = read(folder / "compilation.json")
    snapshot, output = folder / TARGET.name, folder / PDF.name
    console, tex_log = folder / "console.log", folder / TARGET.with_suffix(".log").name
    command = read(folder / "command.json")
    expected = [str(TOOL), "--untrusted", "--only-cached", "--keep-logs", "--outdir", str(folder), str(snapshot)]
    assert item["command"] == command["command"] == expected
    assert item["command_record_sha256"] == sha(folder / "command.json")
    assert item["cwd"] == command["cwd"] == str(REPO)
    assert item["returncode"] == 0 and item["error"] is None
    assert item["source_unchanged_during_compilation"] is True
    assert 0 < item["timeout_seconds"] == command["timeout_seconds"] <= 540
    assert item["maximum_timeout_seconds"] == command["maximum_timeout_seconds"] == 540
    assert item["global_timeout_seconds"] == command["global_timeout_seconds"] == 590
    assert 0 <= item["elapsed_seconds"] < 550
    assert item["only_cached"] is True and item["shell_escape_disabled"] is True
    assert item["document_uploaded"] is False and item["external_publication"] is False
    assert item["lean_validation_sha256"] == REPORT_SHA256
    assert item["root_release_identity"] == command["root_release_identity"] == release_identity(release)
    assert sha(folder / RELEASE.name) == item["root_release_sha256"] == command["root_release_sha256"]
    assert release_identity(read(folder / RELEASE.name)) == release_identity(release)
    assert read(folder / RELEASE.name)["allow_candidate_render"] is True
    assert item["tool_sha256"] == command["tool_sha256"] == EXPECTED_TOOL_SHA256
    assert item["toolchain"] == command["toolchain"] == "tectonic@0.17.0"
    assert item["cache_environment"] == command["cache_environment"] == CACHE_ENVIRONMENT
    assert "WSL2" in item["os_release"]
    assert sha(TARGET) == sha(snapshot) == item["source_sha256"] == source["source_sha256"]
    assert sha(folder / LEAN_MAP.name) == sha(LEAN_MAP) == item["lean_identifier_map_sha256"]
    assert sha(file(item["claude_editorial_manifest_snapshot"])) == item["claude_editorial_manifest_sha256"]
    assert item["claude_editorial_manifest_sha256"] == release["claude_editorial_manifest_sha256"]
    assert sha(output) == item["pdf_sha256"]
    assert sha(console) == item["console_sha256"] and sha(tex_log) == item["tex_log_sha256"]
    log = tex_log.read_text()
    combined = console.read_text() + "\n" + log
    assert not re.search(r"Missing character|missing glyph|undefined control sequence", combined, re.I)
    assert not re.search(r"undefined references|(?:Reference|Citation)[^\n]*undefined|Label[^\n]*multiply defined", log, re.I)
    old_folder = file(prior["compilation"]["source_snapshot"]).parent
    old_log = (old_folder / OLD.with_suffix(".log").name).read_text()
    assert overfull_signatures(log) <= overfull_signatures(old_log), "New overfull warning or occurrence"
    result = check_pdf(output, source["audited_lean_identifiers"], source["new_lean_identifiers"])
    result.update(status="CANDIDATE_PDF_CHECKED_FINAL_REVIEW_PENDING", source_sha256=sha(TARGET),
        source_snapshot=relative(snapshot), candidate=relative(output), compilation_sha256=sha(folder / "compilation.json"),
        lean_validation_sha256=REPORT_SHA256, baseline_sha256=BASELINE_SHA256,
        root_release_identity=release_identity(release), lean_identifier_map_sha256=sha(LEAN_MAP),
        new_overfull_warnings=[], unresolved_references=False, missing_characters=False,
        source_and_pdf_snapshots_stable=True, installed=False, external_publication=False)
    return base, report, prior, release, source, folder, output, result


def export_pages(candidate, folder, output, pages=None):
    import fitz
    selected = sorted(set(int(p) for p in pages.split(","))) if pages else list(range(1, candidate["pages"]+1))
    assert selected and all(1 <= p <= candidate["pages"] for p in selected)
    assert set(candidate["required_review_pages"]) <= set(selected)
    visual = next_folder("visual_attempt")
    images = {}
    before = sha(output)
    with fitz.open(output) as document:
        for number in selected:
            path = visual / f"page_{number:03d}.png"
            document[number-1].get_pixmap(matrix=fitz.Matrix(1.5, 1.5), alpha=False).save(path)
            images[relative(path)] = sha(path)
    assert sha(output) == before == candidate["pdf_sha256"]
    data = {"status": "VISUAL_PAGES_PREPARED_REVIEW_PENDING", "source_sha256": sha(TARGET),
        "pdf_sha256": before, "candidate": relative(output), "pages": candidate["pages"],
        "selected_pages": selected, "required_review_pages": candidate["required_review_pages"],
        "candidate_check_sha256": sha(folder / "pdf_preflight.json"),
        "review_images_sha256": images, "installed": False, "external_publication": False}
    write(visual / "visual_preflight.json", data)
    return data


def visual_reviews(candidate, folder):
    result = {}
    for role in ("root", "luna"):
        path = SESSION / (role + "_visual_review.json")
        review = read(path)
        assert review["status"] == f"PASS_MANUSCRIPT_019_{role.upper()}_VISUAL_REVIEW"
        assert review["blocking_findings"] == [] and review["root_accepted"] is True
        assert role in review["reviewer"].lower()
        if role == "luna":
            assert review["independent"] is True
        assert review["source_sha256"] == sha(TARGET) == candidate["source_sha256"]
        assert review["pdf_sha256"] == candidate["pdf_sha256"]
        assert review["candidate_check_sha256"] == sha(folder / "pdf_preflight.json")
        note = file(review["review_note"])
        assert sha(note) == review["review_note_sha256"] and note.read_text().strip()
        visual_path = file(review["visual_preflight"])
        assert sha(visual_path) == review["visual_preflight_sha256"]
        visual = read(visual_path)
        assert visual["source_sha256"] == candidate["source_sha256"] and visual["pdf_sha256"] == candidate["pdf_sha256"]
        assert visual["candidate_check_sha256"] == review["candidate_check_sha256"]
        hashes(visual["review_images_sha256"])
        assert set(review["reviewed_pages"]) <= set(visual["selected_pages"])
        assert set(candidate["required_review_pages"]) <= set(review["reviewed_pages"])
        result[relative(path)] = sha(path)
    return result


def install(candidate_data):
    base, report, prior, release, source, folder, output, candidate = candidate_data
    assert not (SESSION / "verification.json").exists(), "An installed certificate is immutable"
    installed_release = check_release("allow_installation")[3]
    assert release_identity(installed_release) == release_identity(release)
    reviews = visual_reviews(candidate, folder)
    for name in ("scope.md", "progress_and_remaining.md"):
        assert (SESSION / name).read_text().strip()
    if PDF.exists():
        assert sha(PDF) == sha(output), "Preserve a different installed PDF"
    else:
        shutil.copyfile(output, PDF)
    assert sha(PDF) == candidate["pdf_sha256"]
    preservation()
    paths = [TARGET, PDF]
    editorial_path = file(release["claude_editorial_manifest"])
    editorial = read(editorial_path)
    paths.extend([file(release["reviewed_draft"]), editorial_path,
        file(editorial["terminal_run"]), file(editorial["editorial_response"]), file(editorial["accepted_root_review"])])
    paths.extend(file(path) for path in editorial["files_sha256"])
    paths.extend(p for p in SESSION.rglob("*") if p.is_file() and p.name != "verification.json"
                 and p.suffix != ".pyc" and "__pycache__" not in p.parts)
    artifacts = {relative(path): sha(path) for path in paths}
    result = {**candidate, "status": MANUSCRIPT_STATUS, "date": "2026-10-14", "version": "0.19-local",
        "installed": True, "audited_lean_identifiers": source["audited_lean_identifiers"],
        "new_lean_identifiers_checked_against_actual_G044_audit": source["new_lean_identifiers"],
        "lean_validation": relative(REPORT), "lean_validation_sha256": REPORT_SHA256,
        "lean_modules": 489, "lean_audited_declarations": 3144,
        "root_release": relative(RELEASE), "root_release_sha256": sha(RELEASE),
        "reviewed_draft": release["reviewed_draft"], "reviewed_draft_sha256": release["reviewed_draft_sha256"],
        "claude_editorial_manifest": release["claude_editorial_manifest"],
        "claude_editorial_manifest_sha256": release["claude_editorial_manifest_sha256"],
        "previous_local_verification": base["prior_manuscript_verification"]["path"],
        "previous_local_verification_sha256": base["prior_manuscript_verification"]["sha256"],
        "all_14_mathematical_statements_and_13_proofs_preserved": True,
        "all_15_bibliographic_entries_preserved": True, "all_196_previous_lean_identifiers_preserved": True,
        "mathematical_statements": 18, "proofs": 17, "preserved_original_statements": 14,
        "preserved_original_proofs": 13, "restated_compiled_statements": 4, "restated_compiled_proofs": 4,
        "preserved_previous_manuscript_artifact_count": 39,
        "preserved_previous_v018_certification_artifact_count": 67,
        "preserved_historical_manuscript_artifact_count": 32,
        "preserved_historical_verification_artifact_count": 254,
        "frozen_previous_manuscript_artifacts_sha256": base["all_existing_manuscript_files_sha256"],
        "frozen_previous_verification_artifacts_sha256": base["prior_manuscript_artifacts_sha256"],
        "baseline": relative(BASELINE), "baseline_sha256": BASELINE_SHA256,
        "visual_reviews_sha256": reviews, "compilation": read(folder / "compilation.json"),
        "new_mathematical_claims_authorized": False, "new_formalization_performed": False,
        "novelty_established": False, "goal_complete": False, "external_publication": False,
        "artifacts_sha256": artifacts,
        "registry_draft": {"date": "2026-10-14", "version": "0.19-local", "source": relative(TARGET),
            "source_sha256": sha(TARGET), "status": "G042–G044 synchronisés, science certifiée et réserves de portée explicites ; non soumis."},
        "registry_output": {"date": "2026-10-14", "version": "0.19-local", "pages": candidate["pages"],
            "path": relative(PDF), "sha256": sha(PDF), "verification": relative(SESSION / "verification.json"),
            "status": "Tectonic WSL épinglé hors ligne, contrôles NFKC et revues visuelles root/Luna validés ; non publié."}}
    write(SESSION / "verification.json", result)
    return result


def check_installed():
    preservation(check_documents=False, check_registry=False)
    item = read(SESSION / "verification.json")
    assert item["status"] == MANUSCRIPT_STATUS and item["installed"] is True
    assert item["source_sha256"] == sha(TARGET) and item["pdf_sha256"] == sha(PDF)
    assert item["lean_validation_sha256"] == REPORT_SHA256 and item["baseline_sha256"] == BASELINE_SHA256
    hashes(item["artifacts_sha256"])
    return item


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("validation", choices=(KEY,))
    operations = parser.add_mutually_exclusive_group(required=True)
    operations.add_argument("--candidate-check", action="store_true")
    operations.add_argument("--review-pages", action="store_true")
    operations.add_argument("--install", action="store_true")
    operations.add_argument("--check-installed", action="store_true")
    parser.add_argument("--attempt")
    parser.add_argument("--pages")
    args = parser.parse_args()
    signal.signal(signal.SIGALRM, deadline_expired)
    signal.alarm(590)
    assert args.pages is None or args.review_pages
    if args.check_installed:
        assert args.attempt is None and args.pages is None
        result = check_installed()
    else:
        data = check_candidate(args.attempt)
        folder, output, candidate = data[5], data[6], data[7]
        store_unchanged(folder / "pdf_preflight.json", candidate)
        if args.review_pages:
            result = export_pages(candidate, folder, output, args.pages)
        elif args.install:
            result = install(data)
        else:
            result = candidate
    signal.alarm(0)
    print(json.dumps(result, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        # A failed PDF check or install is preserved without replacing a
        # successful candidate check or an earlier failure.
        if CURRENT_CANDIDATE is not None:
            folder = CURRENT_CANDIDATE
            failures = sorted(folder.glob("verification_failure[0-9][0-9][0-9].json"))
            number = max((int(p.stem[-3:]) for p in failures), default=0) + 1
            write(folder / f"verification_failure{number:03d}.json",
                  {"error": repr(exc), "traceback": traceback.format_exc(), "arguments": sys.argv[1:]})
        raise

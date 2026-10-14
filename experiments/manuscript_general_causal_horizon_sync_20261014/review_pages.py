#!/usr/bin/env python3
"""Prepare candidate PDF checks and selected review pages after G041 release."""
import argparse
import json
from prepare import (KEY, OLD, RELEASE, REPORT, SESSION, TARGET, accepted_report,
                     audit_render, frozen_baseline, next_folder, read,
                     relative, release_identity, sha, write)
from compile_wsl import latest_attempt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("validation", choices=(KEY,))
    parser.add_argument("--pages", help="Comma-separated one-based pages; default selects the new section and neighbors")
    args = parser.parse_args()
    previous, _, _, _ = frozen_baseline()
    report = accepted_report(previous, "allow_candidate_render")
    names = audit_render(TARGET.read_text(), OLD.read_text(), report)
    attempt = latest_attempt()
    info = read(attempt / "compilation.json")
    assert info["returncode"] == 0 and info["root_release_identity"] == release_identity()
    pdf = attempt / TARGET.with_suffix(".pdf").name
    assert sha(pdf) == info["pdf_sha256"] and sha(TARGET) == info["source_sha256"]
    # Reuse the already-present PDF library; no dependency is downloaded.
    import fitz
    from verify import check_pdf
    pages, outside = check_pdf(pdf, names)
    folder = next_folder("visual_attempt")
    with fitz.open(pdf) as document:
        if args.pages:
            selected = sorted(set(int(page) for page in args.pages.split(",")))
        else:
            selected = {1, pages}
            for index, page in enumerate(document, 1):
                text = page.get_text()
                if any(token in text for token in ("Pont causal à horizon fini", "GeneralCausal", "GeneralTensor.d6_")):
                    selected.update(range(max(1, index-1), min(pages, index+1)+1))
            selected = sorted(selected)
        assert selected and all(1 <= page <= pages for page in selected)
        outputs = {}
        for number in selected:
            output = folder / f"page_{number:03d}.png"
            document[number-1].get_pixmap(matrix=fitz.Matrix(1.5, 1.5), alpha=False).save(output)
            outputs[relative(output)] = sha(output)
    result = {"status": "VISUAL_PAGES_PREPARED_REVIEW_PENDING", "source_sha256": sha(TARGET),
        "pdf_sha256": sha(pdf), "lean_validation_sha256": sha(REPORT),
        "candidate": relative(pdf), "pages": pages, "selected_pages": selected,
        "outside_page_text": outside, "review_images_sha256": outputs,
        "final_review_complete": False, "installed": False, "external_publication": False}
    write(folder / "visual_preflight.json", result)
    write(attempt / "pdf_preflight.json", result)
    print(json.dumps(result, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()

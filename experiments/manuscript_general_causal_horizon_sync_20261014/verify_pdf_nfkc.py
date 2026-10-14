#!/usr/bin/env python3
"""Reviewed post-freeze overlay: normalize only PDF extracted text with NFKC.

The eleven G041 inputs, candidate PDF and frozen main functions stay intact.
This wrapper requires a real independent overlay review before either entry
point. Installation remains subject to every gate in the frozen verify.main.
"""
from pathlib import Path
import hashlib
import importlib.util
import inspect
import json
import sys
import unicodedata

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
SELF = Path(__file__).resolve()
KEY = "validation_041"
CERT = REPO / "experiments/lean_global_20261012/validation_041/verification.json"
CERT_SHA256 = "e79e85d73199d4cf75e258b8473d1820270d1797d3f5cbfcbbd97c1c11350685"
PREFLIGHT = SESSION / "draft_preflight.json"
FROZEN_VERIFY = SESSION / "verify.py"
FROZEN_VERIFY_SHA256 = "5a753aaa4b48e114e9d998fcdc65e15557f34f029fb3f8e46b235d69b275ca93"
FROZEN_REVIEW_PAGES = SESSION / "review_pages.py"
REVIEW = SESSION / "nfkc_overlay_independent_review.json"
REVIEW_STATUS = "PASS_G041_MANUSCRIPT_NFKC_OVERLAY_REVIEW"
REVIEW_PAGE_LIST = "1,18,35,36,37,38,39,40,41,42,43"
OLD_LINE = '        text = "\\n".join(page.get_text() for page in document)'
NEW_LINE = '        text = unicodedata.normalize("NFKC", "\\n".join(page.get_text() for page in document))'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text_sha(source):
    return hashlib.sha256(source.encode()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def relative(path):
    return str(path.relative_to(REPO))


def check_frozen_inputs():
    assert sha(CERT) == CERT_SHA256, "Accepted G041 differs"
    report, preflight = read(CERT), read(PREFLIGHT)
    assert report["status"] == "PASS_LEAN_GENERAL_CAUSAL_HORIZON_MINIMAX"
    assert report["source_sha256"][relative(PREFLIGHT)] == sha(PREFLIGHT)
    inputs = preflight["pipeline_inputs_sha256"]
    assert len(inputs) == 11
    for path, digest in inputs.items():
        assert report["source_sha256"][path] == sha(REPO / path) == digest, path
    draft = REPO / preflight["draft"]
    assert sha(draft) == preflight["draft_sha256"] == report["source_sha256"][relative(draft)]
    assert sha(FROZEN_VERIFY) == FROZEN_VERIFY_SHA256 == report["source_sha256"][relative(FROZEN_VERIFY)]
    assert relative(FROZEN_REVIEW_PAGES) in inputs
    return dict(inputs)


def check_independent_review():
    review = read(REVIEW)
    assert review["status"] == REVIEW_STATUS
    assert review["independent"] is True and "luna" in review["reviewer"].lower()
    assert review["root_accepted"] is True and review["blocking_findings"] == []
    assert review["overlay_sha256"] == sha(SELF)
    assert review["frozen_verify_sha256"] == FROZEN_VERIFY_SHA256
    note = (REPO / review["review_note"]).resolve()
    assert note.is_relative_to(REPO.resolve())
    assert sha(note) == review["review_note_sha256"] and note.read_text().strip()
    return review


def load_frozen_module(name, path):
    report = read(CERT)
    assert sha(path) == report["source_sha256"][relative(path)]
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def install_nfkc(module):
    original = inspect.getsource(module.check_pdf)
    assert original.count(OLD_LINE) == 1, "Expected one exact frozen text aggregation line"
    transformed = original.replace(OLD_LINE, NEW_LINE, 1)
    assert transformed.count(NEW_LINE) == 1 and OLD_LINE not in transformed
    module.__dict__["unicodedata"] = unicodedata
    exec(compile(transformed, "<reviewed-check_pdf-NFKC-overlay>", "exec"), module.__dict__)
    return {"original_check_pdf_source_sha256": text_sha(original),
            "transformed_check_pdf_source_sha256": text_sha(transformed),
            "exact_text_replacements": 1}


def provenance(entrypoint, transformation):
    return {"normalization": "Unicode NFKC on aggregated PDF extracted text only",
        "entrypoint": entrypoint, "overlay": relative(SELF), "overlay_sha256": sha(SELF),
        "frozen_verify": relative(FROZEN_VERIFY), "frozen_verify_sha256": FROZEN_VERIFY_SHA256,
        "independent_review": relative(REVIEW), "independent_review_sha256": sha(REVIEW),
        "independent_review_note_sha256": read(REVIEW)["review_note_sha256"],
        "lean_validation_sha256": CERT_SHA256, "frozen_pipeline_input_count": 11,
        "frozen_inputs_unchanged": True, "pdf_bytes_modified": False, **transformation}


def add_provenance_to_writes(module, metadata):
    original_write = module.write

    def write_with_overlay_metadata(path, data):
        check_frozen_inputs()
        if path.name in ("pdf_preflight.json", "visual_preflight.json", "verification.json"):
            data["pdf_text_normalization_overlay"] = dict(metadata)
        original_write(path, data)

    module.write = write_with_overlay_metadata


def main():
    args = sys.argv[1:]
    review_pages_mode = args[:1] == ["--review-pages"]
    if review_pages_mode:
        assert args[1:] == [KEY, "--pages", REVIEW_PAGE_LIST]
    else:
        assert args in ([KEY], [KEY, "--candidate-check"])
    before = check_frozen_inputs()
    check_independent_review()
    frozen = load_frozen_module("verify", FROZEN_VERIFY)
    transformation = install_nfkc(frozen)
    original_argv = sys.argv
    try:
        if review_pages_mode:
            attempt = frozen.latest_attempt()
            preserved = attempt / "pdf_preflight_nfkc_candidate.json"
            candidate = read(preserved)
            assert candidate["status"] == "CANDIDATE_PDF_CHECKED_FINAL_REVIEW_PENDING"
            assert candidate["source_sha256"] == sha(frozen.TARGET)
            assert candidate["pdf_sha256"] == sha(attempt / frozen.PDF.name)
            assert candidate["pdf_text_normalization_overlay"]["overlay_sha256"] == sha(SELF)
            pages = load_frozen_module("fcl_frozen_review_pages", FROZEN_REVIEW_PAGES)
            metadata = provenance("frozen review_pages.main", transformation)
            add_provenance_to_writes(pages, metadata)
            # The original review_pages.main imports verify.check_pdf by its
            # canonical name, which resolves to the single patched function.
            sys.argv = [str(FROZEN_REVIEW_PAGES), *args[1:]]
            pages.main()
        else:
            metadata = provenance("frozen verify.main", transformation)
            add_provenance_to_writes(frozen, metadata)
            sys.argv = [str(FROZEN_VERIFY), *args]
            frozen.main()
            if args == [KEY, "--candidate-check"]:
                attempt = frozen.latest_attempt()
                current = attempt / "pdf_preflight.json"
                preserved = attempt / "pdf_preflight_nfkc_candidate.json"
                if preserved.exists():
                    assert preserved.read_bytes() == current.read_bytes(), "Preserve the previous successful candidate check"
                else:
                    preserved.write_bytes(current.read_bytes())
    finally:
        sys.argv = original_argv
        assert check_frozen_inputs() == before


if __name__ == "__main__":
    main()

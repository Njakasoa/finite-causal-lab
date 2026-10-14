#!/usr/bin/env python3
"""Pinned, read-only inputs and structural TeX checks for the 0.1 review PDFs.

Importing this file performs no IO beyond Python's import machinery.  The
0.19/G044 preservation checks run only when explicitly requested.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import unicodedata
from pathlib import Path


SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
BASELINE = SESSION / "baseline.json"
BASELINE_SHA256 = "a8b95c09c85ef5c71591203bdc1e3f5efef1e32add4c24e7f9ddee859efcc1a4"
REGISTRY_BEFORE = SESSION / "registry_before.json"
OLD_SESSION = REPO / "experiments/manuscript_general_robustness_d6_sync_20261014"
OLD_COMMON = OLD_SESSION / "common.py"
OLD_COMMON_SHA256 = "d1d783a42cd834c3742dbf99348ba29619f0dab4a51d0154c0071f9ab7467a64"
PRIOR_VERIFICATION = OLD_SESSION / "verification.json"
PRIOR_VERIFICATION_SHA256 = "cfeb55c3a63647999908c41e63337b4ceda792879515e49b23d74e4525a45a52"
PRIOR_FINAL = OLD_SESSION / "final_integrity.json"
PRIOR_FINAL_SHA256 = "e0fe40be41eb2a63b828ed35810412697147509b5b6f2f661f950b8e1f18c0fb"
PRIOR_GOAL = OLD_SESSION / "goal_completion.json"
PRIOR_GOAL_SHA256 = "8b9df725df5d8c82231043085e10087aa47c7bf4b8fa342343feb10fe4a343dd"
MATH_REPORT = REPO / "experiments/lean_global_20261012/validation_044/verification.json"
MATH_REPORT_SHA256 = "3443bcc7bd2ea2a109035a1a2c6e7685c88d029624682d29d16293d4ac55644b"
RELEASE = SESSION / "root_release.json"
CATALOGUE_ENGLISH = SESSION / "catalogue_english.json"
SOURCE_VALIDATION_ENGLISH = SESSION / "source_validation_english.json"
INDEPENDENT_DIR = REPO / "experiments/claude_english_independent_review_20261014"
INDEPENDENT_MANIFEST = SESSION / "claude_independent_consultation_manifest.json"
INDEPENDENT_ADJUDICATION = SESSION / "reviews/claude_english_independent_root.json"
DOCUMENTS = {
    "main": REPO / "manuscripts/lab_review/main_v0_1.tex",
    "supplement": REPO / "manuscripts/lab_review/supplement_v0_1.tex",
}
VERSIONS = {"main": "0.1-review-main", "supplement": "0.1-review-supplement"}
STATUS = "PASS_LAB_SCIENTIFIC_REVIEW_0_1_LOCAL_PDFS"
TOOL = Path("/tmp/finite-causal-tex-wsl/tectonic")
TOOLCHAIN = REPO / "experiments/manuscript_pdf_wsl_20261012/toolchain.json"
TOOLCHAIN_SHA256 = "0319c081d9a18d85c3cf7e1bc225d61d4d554ed80798404f079dadaf3702e3f8"
TOOL_SHA256 = "a98aa59ad5c1df39a6c9e56cbfc5088f2b11d6c179c0130b97998e4bd46a46da"
CACHE_ENVIRONMENT = {
    "XDG_CACHE_HOME": "/tmp/finite-causal-tex-cache",
    "XDG_CONFIG_HOME": "/tmp/finite-causal-tex-config",
    "TECTONIC_CACHE_DIR": "/tmp/finite-causal-tex-cache/tectonic",
}
WORKFLOW = ("common.py", "compile_wsl.py", "verify_pdf.py", "notes/workflow_sol.md")


def sha(path: Path) -> str:
    path = Path(path)
    assert path.is_file(), path
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path: Path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_once(path: Path, obj) -> None:
    path = Path(path)
    assert not path.exists(), (path, "immutable artifact exists")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def relative(path: Path) -> str:
    return str(Path(path).resolve().relative_to(REPO.resolve()))


def file(value: str) -> Path:
    assert isinstance(value, str) and value and not Path(value).is_absolute(), value
    path = (REPO / value).resolve()
    assert path.is_relative_to(REPO.resolve()) and path.is_file(), value
    return path


def verify_hashes(items: dict[str, str]) -> None:
    assert isinstance(items, dict)
    for name, digest in items.items():
        assert re.fullmatch(r"[0-9a-f]{64}", digest), name
        assert sha(file(name)) == digest, name


def frozen_baseline(*, deep: bool = True, pinned_helper: bool = True) -> dict:
    """Check the frozen snapshot; omit mutable active docs/registry deliberately."""
    assert sha(BASELINE) == BASELINE_SHA256
    base = read(BASELINE)
    assert base["status"] == "PASS_LAB_REVIEW_BASELINE_READY"
    assert base["external_publication"] is False
    assert base["new_research_claims_authorized"] is False
    assert base["registry_counts"] == {
        "claims": 262, "formal_verifications": 46,
        "manuscript_drafts": 19, "manuscript_outputs": 18,
    }
    assert len(base["prior_manuscript_session_sha256"]) == 125
    assert len(base["all_existing_manuscripts_sha256"]) == 42
    for path, expected in (
        (OLD_COMMON, OLD_COMMON_SHA256),
        (PRIOR_VERIFICATION, PRIOR_VERIFICATION_SHA256),
        (PRIOR_FINAL, PRIOR_FINAL_SHA256),
        (PRIOR_GOAL, PRIOR_GOAL_SHA256),
    ):
        assert sha(path) == expected == base["prior_manuscript_session_sha256"][relative(path)]
    assert sha(REGISTRY_BEFORE) == base["registry_before_sha256"]
    assert sha(MATH_REPORT) == MATH_REPORT_SHA256 == base["math_validation_sha256"]
    assert base["prior_manuscript_verification"] == relative(PRIOR_VERIFICATION)
    assert base["math_validation"] == relative(MATH_REPORT)
    if deep:
        verify_hashes(base["prior_manuscript_session_sha256"])
        verify_hashes(base["all_existing_manuscripts_sha256"])
    if pinned_helper:
        spec = importlib.util.spec_from_file_location("fcl_pinned_019_common", OLD_COMMON)
        assert spec and spec.loader
        old = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(old)
        old.preservation(check_documents=False, check_registry=False)
    return base


def check_toolchain() -> dict:
    assert sha(TOOLCHAIN) == TOOLCHAIN_SHA256
    data = read(TOOLCHAIN)
    assert data["release"] == "tectonic@0.17.0"
    assert data["executable"] == str(TOOL)
    assert data["executable_sha256"] == sha(TOOL) == TOOL_SHA256
    assert data["cache_environment"] == CACHE_ENVIRONMENT
    assert data["shell_escape_disabled"] is True
    return data


def normalize(value: str) -> str:
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", value))


def _group(source: str, start: int, left: str, right: str) -> tuple[str, int]:
    assert source[start] == left
    level, index, chunks = 1, start + 1, []
    while index < len(source):
        char = source[index]
        if char == "\\" and index + 1 < len(source):
            chunks.extend((char, source[index + 1]))
            index += 2
            continue
        if char == left:
            level += 1
        elif char == right:
            level -= 1
            if level == 0:
                return "".join(chunks), index + 1
        chunks.append(char)
        index += 1
    raise AssertionError(("unclosed TeX group", source[start:start + 40]))


def tex_ast(source: str) -> list[tuple[str, str | None]]:
    """Small lexical TeX AST: commands and first mandatory arguments.

    Ignore comments and verbatim-like environments; keep nested brace structure.
    This is a structural check of the authored macros, not a TeX expansion.
    """
    result, index, verbatim = [], 0, None
    while index < len(source):
        if verbatim:
            marker = "\\end{" + verbatim + "}"
            end = source.find(marker, index)
            assert end >= 0, ("unclosed verbatim environment", verbatim)
            index = end + len(marker)
            verbatim = None
            continue
        if source[index] == "%" and (index == 0 or source[index - 1] != "\\"):
            end = source.find("\n", index)
            index = len(source) if end < 0 else end + 1
            continue
        if source[index] != "\\":
            index += 1
            continue
        index += 1
        if index >= len(source):
            break
        if source[index].isalpha() or source[index] == "@":
            start = index
            while index < len(source) and (source[index].isalpha() or source[index] == "@"):
                index += 1
            command = source[start:index]
        else:
            command = source[index]
            index += 1
        if command == "verb":
            if index < len(source) and source[index] == "*":
                index += 1
            assert index < len(source)
            delimiter = source[index]
            end = source.find(delimiter, index + 1)
            assert end >= 0
            index = end + 1
            continue
        if index < len(source) and source[index] == "*":
            index += 1
        cursor = index
        while cursor < len(source) and source[cursor].isspace():
            cursor += 1
        while cursor < len(source) and source[cursor] == "[":
            _, cursor = _group(source, cursor, "[", "]")
            while cursor < len(source) and source[cursor].isspace():
                cursor += 1
        argument = None
        if cursor < len(source) and source[cursor] == "{":
            argument, index = _group(source, cursor, "{", "}")
        result.append((command, argument))
        if argument is not None and "\\" in argument:
            result.extend(tex_ast(argument))
        if command == "begin" and argument in ("verbatim", "Verbatim", "lstlisting", "minted"):
            verbatim = argument
    return result


def catalogue_claim_ids(catalogue: dict) -> list[str]:
    claims = catalogue["claims"]
    assert isinstance(claims, list) and all(isinstance(item, dict) for item in claims)
    ids = [item["id"] for item in claims]
    assert len(ids) == len(set(ids)) == 262
    assert set(ids) == {f"FCL-{n:03d}" for n in range(1, 263)}
    frozen = read(REGISTRY_BEFORE)["claims"]
    for number, (item, original) in enumerate(zip(claims, frozen)):
        for key in ("id", "statement", "hypotheses", "dependencies", "status", "evidence", "novelty"):
            assert item[key] == original[key], (number, key)
        assert item["registry_pointer"] == f"/claims/{number}"
        assert item["family"] and item["statement"], number
    return ids


def source_check(kind: str, path: Path, claim_ids: list[str] | None = None) -> dict:
    assert kind in DOCUMENTS and path == DOCUMENTS[kind]
    source = path.read_text(encoding="utf-8")
    assert "\ufffd" not in source and "\t" not in source
    ast = tex_ast(source)
    values = lambda command: [value for name, value in ast if name == command and value is not None]
    forbidden = {"input", "include", "subfile", "bibliography", "addbibresource", "includegraphics"}
    assert not (forbidden & {name for name, _ in ast}), "Source must be monolithic"
    labels = values("label")
    assert len(labels) == len(set(labels))
    refs = [name.strip() for command in ("ref", "eqref", "autoref", "cref", "Cref", "pageref")
            for value in values(command) for name in value.split(",") if "#" not in name]
    assert set(refs) <= set(labels), sorted(set(refs) - set(labels))
    if kind == "main":
        titles = values("title")
        assert len(titles) == 1 and normalize(titles[0])
        authors = values("author")
        assert len(authors) <= 1
        assert not authors or normalize(authors[0]).casefold() in ("", "anonyme", "anonymous")
        assert any(name == "maketitle" for name, _ in ast)
        headings = [normalize(v).casefold() for name, v in ast if name in
                    ("part", "chapter", "section", "subsection", "subsubsection") and v]
        for keyword in ("application", "profile", "contract"):
            assert any(keyword in heading for heading in headings), ("missing structural heading", keyword)
        return {"path": relative(path), "sha256": sha(path), "title": titles[0],
                "heading_contract": ["application", "profile", "contract"],
                "labels": len(labels), "ast_only": True}
    assert claim_ids is not None
    displayed = values("path") + values("texttt") + values("claimtag")
    tags = [value for value in displayed if re.fullmatch(r"FCL-[0-9]{3}", value)]
    assert len(tags) == len(set(tags)) == 262 and set(tags) == set(claim_ids)
    prior = read(PRIOR_VERIFICATION)
    lean_ids = prior["audited_lean_identifiers"]
    assert len(lean_ids) == len(set(lean_ids)) == 219
    lean = [value for value in displayed if value.startswith("DegreeSix.")]
    assert len(lean) == len(set(lean)) == 219 and set(lean) == set(lean_ids)
    report = read(MATH_REPORT)
    assert set(lean) <= set(report["axiom_audit"])
    return {"path": relative(path), "sha256": sha(path), "claim_tags": tags,
            "lean_identifiers": lean, "labels": len(labels), "ast_only": True}


def _release_file_entry(release: dict, key: str) -> Path:
    path = file(release[key])
    assert sha(path) == release[key + "_sha256"]
    return path


def check_independent_review(release: dict, *, artifacts: dict[str, str] | None = None) -> dict:
    """Check the second, source-bound critique without replacing the first one."""
    evidence = release["evidence_sha256"]
    manifest_path = _release_file_entry(release, "claude_independent_manifest")
    assert manifest_path == INDEPENDENT_MANIFEST
    assert evidence[relative(manifest_path)] == sha(manifest_path)
    if artifacts is not None:
        assert artifacts[relative(manifest_path)] == sha(manifest_path)
    manifest = read(manifest_path)
    assert manifest["consultation_status"] == "TERMINAL_OK"
    assert manifest["review_type"] == "independent_english_document_review"
    assert manifest["language"] == "en"
    assert manifest["external_publication"] is False

    names = {
        "prompt": INDEPENDENT_DIR / "prompt.txt",
        "payload_scope": INDEPENDENT_DIR / "payload_scope.json",
        "direct_user_request": INDEPENDENT_DIR / "direct_user_request.json",
        "approval_review_initial_rejection": INDEPENDENT_DIR / "approval_review_initial_rejection.json",
        "prompt_authorization": INDEPENDENT_DIR / "explicit_user_authorization.json",
        "prepared_command": INDEPENDENT_DIR / "prepared_command.json",
        "terminal_run": INDEPENDENT_DIR / "run.json",
        "raw_result": INDEPENDENT_DIR / "result.json",
        "stderr_log": INDEPENDENT_DIR / "stderr.log",
        "response": INDEPENDENT_DIR / "response.md",
        "accepted_root_review": INDEPENDENT_ADJUDICATION,
    }
    paths = {}
    for stem, expected in names.items():
        path = file(manifest[stem])
        assert path == expected
        assert sha(path) == manifest[stem + "_sha256"] == evidence[relative(path)]
        if artifacts is not None:
            assert artifacts[relative(path)] == sha(path)
        if stem not in ("stderr_log",):
            assert path.stat().st_size > 0, stem
        paths[stem] = path

    prompt_sha = sha(paths["prompt"])
    assert prompt_sha == "bf3fb49073729c876f8d269ed432893858c27fc165e7963c9e8464fa79305679"
    auth = read(paths["prompt_authorization"])
    assert auth["authorization"] == "Autoriser ce prompt précis"
    assert auth["prompt"] == relative(paths["prompt"])
    assert auth["prompt_sha256"] == prompt_sha
    assert auth["model"] == "claude-opus-5-5" and auth["effort"] == "high"
    assert auth["max_turns"] == 1 and auth["max_output_tokens"] == 128000
    assert auth["strict_timeout_seconds"] == 2700 and auth["tools_enabled"] is False
    rejection = read(paths["approval_review_initial_rejection"])
    assert rejection["execution_launched"] is False
    assert rejection["subsequent_exact_user_approval"] is True
    request = read(paths["direct_user_request"])
    assert request["prompt_sha256"] == prompt_sha
    payload = read(paths["payload_scope"])
    assert payload["prompt_sha256"] == prompt_sha
    assert payload["external_publication"] is False
    reviewed = {}
    assert set(payload["documents"]) == {relative(path) for path in DOCUMENTS.values()}
    for kind, source in DOCUMENTS.items():
        key = relative(source)
        reviewed[kind] = payload["documents"][key]["sha256"]
        assert request["source_documents"][key]["sha256"] == reviewed[kind]
    assert manifest["reviewed_sources_sha256"] == reviewed
    final_sources = {kind: sha(path) for kind, path in DOCUMENTS.items()}

    prepared, run = read(paths["prepared_command"]), read(paths["terminal_run"])
    for key in ("argv", "cwd", "tools_enabled", "timeout_seconds",
                "cleanup_reserve_seconds", "max_output_tokens_per_turn",
                "max_agentic_turns", "policy_sha256", "runner_sha256",
                "prompt_sha256", "authorization", "automatic_relaunch"):
        assert run[key] == prepared[key], key
    assert run["status"] == "TERMINAL_OK" and run["returncode"] == 0
    assert run["complete_json_response"] is True and run["is_error"] is False
    assert run["subtype"] == "success" and run["num_turns"] == 1
    assert run["timed_out"] is False and run["interrupted"] is False
    assert run["cleanup_reap_pending"] is False
    assert run["tools_enabled"] is False and run["automatic_relaunch"] is False
    assert run["max_agentic_turns"] == 1 and run["max_output_tokens_per_turn"] == 128000
    assert run["timeout_seconds"] == 2700 and 0 < run["elapsed_seconds"] < 2700
    assert run["prompt_sha256"] == prompt_sha
    assert run["argv"][run["argv"].index("--model") + 1] == "claude-opus-5-5"
    assert run["argv"][run["argv"].index("--effort") + 1] == "high"
    assert run["argv"][run["argv"].index("--max-turns") + 1] == "1"
    assert run["argv"][run["argv"].index("--tools") + 1] == ""
    assert "--safe-mode" in run["argv"] and "--strict-mcp-config" in run["argv"]
    assert "--no-session-persistence" in run["argv"]
    assert run["result_sha256"] == sha(paths["raw_result"])
    assert run["stderr_sha256"] == sha(paths["stderr_log"])
    raw = read(paths["raw_result"])
    assert raw["num_turns"] == 1 and raw["is_error"] is False
    assert raw["subtype"] == "success" and isinstance(raw["result"], str)
    assert raw["result"].strip()
    assert paths["response"].read_text(encoding="utf-8") == raw["result"] + "\n"
    assert 0 < run["usage"]["output_tokens"] <= 128000

    adjudication = read(paths["accepted_root_review"])
    assert adjudication["status"] == "PASS_CLAUDE_ENGLISH_INDEPENDENT_ADJUDICATION"
    assert adjudication["blocking_findings"] == []
    assert adjudication["response_sha256"] == sha(paths["response"])
    assert adjudication["reviewed_sources_sha256"] == reviewed
    assert adjudication["final_sources_sha256"] == final_sources
    assert adjudication["scientific_validation_by_claude"] is False
    assert adjudication["external_publication"] is False
    assert isinstance(adjudication["findings"], list)
    for finding in adjudication["findings"]:
        assert finding["disposition"] in ("corrected", "already_addressed", "rejected_with_source")
        assert finding["finding"] and finding["evidence"]
    if reviewed != final_sources:
        delta = file(manifest["source_delta"])
        assert sha(delta) == manifest["source_delta_sha256"] == evidence[relative(delta)]
        if artifacts is not None:
            assert artifacts[relative(delta)] == sha(delta)
        delta_report = read(delta)
        assert delta_report["status"] == "PASS_INDEPENDENT_REVIEW_SOURCE_DELTA"
        assert delta_report["reviewed_sources_sha256"] == reviewed
        assert delta_report["final_sources_sha256"] == final_sources
        assert delta_report["blocking_findings"] == []
        assert delta_report["checked"] is True
        assert delta_report["external_publication"] is False
        assert adjudication["source_delta_sha256"] == sha(delta)
    else:
        assert manifest.get("source_delta") is None
        assert adjudication.get("source_delta_sha256") is None
    return {
        "status": "TERMINAL_OK", "manifest": relative(manifest_path),
        "manifest_sha256": sha(manifest_path),
        "response_sha256": sha(paths["response"]),
        "adjudication_sha256": sha(paths["accepted_root_review"]),
        "reviewed_sources_sha256": reviewed, "final_sources_sha256": final_sources,
        "source_delta_required": reviewed != final_sources,
        "elapsed_seconds": run["elapsed_seconds"],
        "output_tokens": run["usage"]["output_tokens"],
        "thinking_tokens": run["usage"]["output_tokens_details"]["thinking_tokens"],
        "scientific_validation_by_claude": False,
    }


def check_release(action: str, *, deep: bool = True) -> tuple[dict, dict, dict]:
    assert action in ("allow_candidate_render", "allow_installation")
    base = frozen_baseline(deep=deep)
    release = read(RELEASE)
    assert release["status"] == "ROOT_RELEASE_LAB_REVIEW_0_1"
    assert release[action] is True
    assert release["baseline_sha256"] == BASELINE_SHA256
    assert release["math_validation_sha256"] == MATH_REPORT_SHA256
    assert release["prior_verification_sha256"] == PRIOR_VERIFICATION_SHA256
    assert release["prior_final_integrity_sha256"] == PRIOR_FINAL_SHA256
    assert release["prior_goal_receipt_sha256"] == PRIOR_GOAL_SHA256
    assert release["external_publication"] is False
    assert release["new_mathematical_claims_authorized"] is False
    assert release["language"] == "en"
    workflow = release["workflow_scripts_sha256"]
    assert set(workflow) == {relative(SESSION / name) for name in WORKFLOW}
    verify_hashes(workflow)
    evidence = release["evidence_sha256"]
    assert evidence and isinstance(evidence, dict)
    verify_hashes(evidence)
    assert evidence[relative(CATALOGUE_ENGLISH)] == sha(CATALOGUE_ENGLISH)
    catalogue_english = read(CATALOGUE_ENGLISH)
    assert catalogue_english["claim_count"] == 262
    assert catalogue_english["family_count"] == 10
    assert len(catalogue_english["entries"]) == 262
    assert len(catalogue_english["families"]) == 10
    assert catalogue_english["source_registry_sha256"] == sha(REGISTRY_BEFORE)
    assert evidence[relative(SOURCE_VALIDATION_ENGLISH)] == sha(SOURCE_VALIDATION_ENGLISH)
    english_validation = read(SOURCE_VALIDATION_ENGLISH)
    assert english_validation["status"] == "PASS_ENGLISH_REVIEW_SOURCE_VALIDATION"
    assert english_validation["language"] == "en"
    assert english_validation["sources_sha256"] == {
        kind: sha(path) for kind, path in DOCUMENTS.items()
    }
    assert english_validation["catalogue_english"] == relative(CATALOGUE_ENGLISH)
    assert english_validation["catalogue_english_sha256"] == sha(CATALOGUE_ENGLISH)
    assert english_validation["claim_count"] == 262
    assert english_validation["family_count"] == 10
    assert english_validation["statements"] == 18
    assert english_validation["proofs"] == 17
    assert english_validation["lean_identifiers"] == 219
    assert english_validation["french_archives_preserved"] is True
    assert english_validation["external_publication"] is False
    example = SESSION / "examples/certificate.json"
    assert evidence[relative(example)] == sha(example)
    example_certificate = read(example)
    assert example_certificate["status"] == "PASS_EXACT_FINITE_CHECKS"
    assert example_certificate["artifact_sha256"]
    for name, digest in example_certificate["artifact_sha256"].items():
        path = (example.parent / name).resolve()
        assert path.is_relative_to(example.parent.resolve())
        assert sha(path) == digest
    catalogue_path = _release_file_entry(release, "catalogue")
    assert evidence[relative(catalogue_path)] == sha(catalogue_path)
    claim_ids = catalogue_claim_ids(read(catalogue_path))
    assert set(claim_ids) == {item["id"] for item in read(REGISTRY_BEFORE)["claims"]}
    manifest_path = _release_file_entry(release, "claude_manifest")
    assert evidence[relative(manifest_path)] == sha(manifest_path)
    manifest = read(manifest_path)
    assert manifest["consultation_status"] == "TERMINAL_OK"
    for stem in ("terminal_run", "prompt_authorization", "editorial_response", "accepted_root_review"):
        path = file(manifest[stem])
        assert sha(path) == manifest[stem + "_sha256"] == evidence[relative(path)]
        assert path.stat().st_size > 0
    run = read(file(manifest["terminal_run"]))
    assert run["status"] == "TERMINAL_OK"
    assert run.get("tools_enabled") is False and run.get("automatic_relaunch") is False
    sources = release["sources"]
    assert set(sources) == set(DOCUMENTS)
    checked = {}
    for kind, path in DOCUMENTS.items():
        assert sources[kind] == {"path": relative(path), "sha256": sha(path)}
        checked[kind] = source_check(kind, path, claim_ids)
    check_independent_review(release)
    return base, release, checked

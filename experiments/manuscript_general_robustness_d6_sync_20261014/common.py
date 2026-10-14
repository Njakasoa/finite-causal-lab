#!/usr/bin/env python3
"""Read-only foundations for the local 0.19 manuscript workflow.

Importing this module performs no writes, subprocess calls or external contact.
"""
from collections import Counter
from pathlib import Path
import hashlib
import importlib.util
import json
import re
import subprocess

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
BASELINE = SESSION / "baseline.json"
BASELINE_SHA256 = "3557e197f321d5c56868d0e48957307effb67e4651ca04709d6743a6d6c38447"
REGISTRY_SHA256 = "3f7a762a8ab29aeceeb68b99a03abf08d6f3c4cfa0dbb93c81f4466fa16ebfc0"
KEY = "validation_044"
REPORT = REPO / "experiments/lean_global_20261012/validation_044/verification.json"
REPORT_SHA256 = "3443bcc7bd2ea2a109035a1a2c6e7685c88d029624682d29d16293d4ac55644b"
FINAL = REPO / "experiments/lean_general_d6_class_bridge_20261014/final_integrity.json"
FINAL_SHA256 = "f243b3633b4114a671a3a513ab4a69f3c9f139bbef6aa1dd2ce3a05ed20f160c"
OLD = REPO / "manuscripts/degree_six/main_v0_18.tex"
TARGET = REPO / "manuscripts/degree_six/main_v0_19.tex"
PDF = TARGET.with_suffix(".pdf")
RELEASE = SESSION / "root_release.json"
LEAN_MAP = SESSION / "lean_identifier_map.json"
MANUSCRIPT_STATUS = "PASS_WSL_MANUSCRIPT_V0_19_ROBUSTNESS_D6_SYNC"
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
TOOL = Path("/tmp/finite-causal-tex-wsl/tectonic")
TOOLCHAIN = REPO / "experiments/manuscript_pdf_wsl_20261012/toolchain.json"
TOOLCHAIN_SHA256 = "0319c081d9a18d85c3cf7e1bc225d61d4d554ed80798404f079dadaf3702e3f8"
EXPECTED_TOOL_SHA256 = "a98aa59ad5c1df39a6c9e56cbfc5088f2b11d6c179c0130b97998e4bd46a46da"
CACHE_ENVIRONMENT = {
    "XDG_CACHE_HOME": "/tmp/finite-causal-tex-cache",
    "XDG_CONFIG_HOME": "/tmp/finite-causal-tex-config",
    "TECTONIC_CACHE_DIR": "/tmp/finite-causal-tex-cache/tectonic",
}


def sha(path):
    assert Path(path).is_file(), path
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def text_sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def read(path):
    return json.loads(Path(path).read_text())


def write(path, data):
    path = Path(path)
    assert not path.exists(), path
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def relative(path):
    return str(Path(path).resolve().relative_to(REPO.resolve()))


def file(path):
    assert isinstance(path, str) and not Path(path).is_absolute(), path
    resolved = (REPO / path).resolve()
    assert resolved.is_relative_to(REPO.resolve()), path
    return resolved


def hashes(mapping):
    assert isinstance(mapping, dict)
    for path, digest in mapping.items():
        assert sha(file(path)) == digest, path


def checked_output(command, cwd):
    return subprocess.check_output(command, cwd=cwd, text=True, timeout=20).strip()


def baseline():
    assert sha(BASELINE) == BASELINE_SHA256
    result = read(BASELINE)
    assert result["status"] == "PASS_MANUSCRIPT_019_BASELINE_READY"
    assert result["target_source"] == relative(TARGET) and result["target_pdf"] == relative(PDF)
    assert result["new_mathematical_claims_authorized"] is False
    assert result["external_publication"] is False
    return result


def preservation(check_documents=True, check_registry=True):
    """Preserve G044 physically, using only its pinned preservation helper."""
    base = baseline()
    assert sha(REPORT) == base["math_validation"]["sha256"] == REPORT_SHA256
    assert sha(FINAL) == base["math_final_integrity"]["sha256"] == FINAL_SHA256
    report, final = read(REPORT), read(FINAL)
    assert report["status"] == base["math_validation"]["status"] == "PASS_LEAN_GENERAL_D6_CLASS_CONSTANT_BRIDGE"
    assert len(report["builds"]) == base["math_validation"]["modules"] == 489
    assert len(report["axiom_audit"]) == report["audited_declarations"] == 3144
    assert len(report["source_sha256"]) == base["math_validation"]["source_inputs"] == 2150
    assert len(report["generation"]) == 51 and len(report["dependencies"]) == 9
    assert final["math_validation_sha256"] == REPORT_SHA256
    helper_path = REPO / "experiments/lean_general_d6_class_bridge_20261014/verify.py"
    assert sha(helper_path) == report["source_sha256"][relative(helper_path)]
    spec = importlib.util.spec_from_file_location("preserved_g044_manuscript_helper", helper_path)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    helper.preservation(check_registry=False)
    hashes(report["source_sha256"])
    folder = REPORT.parent
    for path, digest in report["source_sha256"].items():
        assert sha(folder / "sources" / path) == digest, path
    for module, item in report["builds"].items():
        suffix = module.replace(".", "/") + ".olean"
        assert sha(REPO / "formal/degree_six/.lake/build/lib/lean" / suffix) == item["olean_sha256"]
        assert sha(folder / "compiled" / suffix) == item["olean_sha256"]
        assert sha(folder / (module.replace(".", "_") + ".log")) == item["log_sha256"]
    for name, item in report["generation"].items():
        assert sha(folder / (name + ".log")) == item["log_sha256"]
    hashes(final["post_validation_artifacts_sha256"])
    hashes(final["integration_baseline_sha256"])
    assert sha(file(final["session_notes"])) == final["session_notes_sha256"]
    for path, key in (
        ("independent_global_review.json", "independent_global_review_sha256"),
        ("reviews/luna_global_review.md", "independent_global_review_note_sha256"),
        ("independent_requirements_math_review.json", "independent_math_requirements_review_sha256"),
        ("reviews/luna_requirements_math_review.md", "independent_math_requirements_review_note_sha256"),
    ):
        assert sha(FINAL.parent / path) == final[key], path
    assert len(base["prior_manuscript_artifacts_sha256"]) == 67
    assert len(base["historical_manuscript_artifacts_sha256"]) == 32
    assert len(base["historical_verification_artifacts_sha256"]) == 254
    assert len(base["all_existing_manuscript_files_sha256"]) == 39
    assert len(base["previous_goal_receipts_sha256"]) == 2
    for key in ("prior_manuscript_artifacts_sha256", "historical_manuscript_artifacts_sha256",
                "historical_verification_artifacts_sha256", "all_existing_manuscript_files_sha256",
                "previous_goal_receipts_sha256"):
        hashes(base[key])
    prior_path = file(base["prior_manuscript_verification"]["path"])
    assert sha(prior_path) == base["prior_manuscript_verification"]["sha256"]
    prior = read(prior_path)
    assert prior["version"] == "0.18-local" and prior["pages"] == 43 and prior["installed"] is True
    assert len(prior["audited_lean_identifiers"]) == len(set(prior["audited_lean_identifiers"])) == 196
    assert sha(OLD) == prior["source_sha256"] and sha(OLD.with_suffix(".pdf")) == prior["pdf_sha256"]
    assert sha(SESSION / "registry_before.json") == base["registry_before"]["sha256"] == REGISTRY_SHA256
    registry = read(SESSION / "registry_before.json")
    assert len(registry["claims"]) == 262 and len(registry["formal_verifications"]) == 46
    assert len(registry["manuscript_drafts"]) == 18 and len(registry["manuscript_outputs"]) == 17
    if check_documents:
        hashes(base["state_documents_sha256"])
    if check_registry:
        assert sha(REPO / "reports/claims.json") == REGISTRY_SHA256
    assert checked_output(["git", "rev-parse", "HEAD"], REPO) == base["base_commit"] == report["base_commit"]
    manifest = read(REPO / "formal/degree_six/lake-manifest.json")
    for package in manifest["packages"]:
        actual = checked_output(["git", "-C", str(REPO / "formal/degree_six/.lake/packages" / package["name"]),
                                 "rev-parse", "HEAD"], REPO)
        assert actual == package["rev"] == report["dependencies"][package["name"]]
    return base, report, prior


def protected_parts(source, original=False):
    pieces = re.findall(r"\\begin\{(theorem|proposition|lemma|corollary|proof)\}(.*?)\\end\{\1\}", source, re.S)
    counts = Counter(kind for kind, _ in pieces)
    statements = sum(counts[k] for k in ("theorem", "proposition", "lemma", "corollary"))
    assert statements == (14 if original else 18)
    assert counts["proof"] == (13 if original else 17)
    bibliography = source.split(r"\begin{thebibliography}", 1)[1]
    assert bibliography.count(r"\bibitem{") == 15
    return pieces, bibliography


def lean_signature(name, module):
    """Return the actual comment-free header, normalized only for whitespace."""
    assert re.fullmatch(r"DegreeSix\.[\w.']+", name), name
    module = module if module.startswith("DegreeSix.") else "DegreeSix." + module
    assert re.fullmatch(r"DegreeSix\.\w+", module), module
    path = REPO / "formal/degree_six" / (module.replace(".", "/") + ".lean")
    report = read(REPORT)
    assert sha(REPORT) == REPORT_SHA256
    assert module in report["builds"] and sha(path) == report["source_sha256"][relative(path)]
    parser = REPO / "experiments/lean_general_causal_horizon_20261014/generate_audit.py"
    assert sha(parser) == report["source_sha256"][relative(parser)]
    spec = importlib.util.spec_from_file_location("pinned_manuscript_lean_parser", parser)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    lines = helper.strip_comments(path.read_text()).splitlines()
    stack = []
    for index, line in enumerate(lines):
        start = re.fullmatch(r"\s*(namespace|section)\s+(\S+)\s*", line)
        end = re.fullmatch(r"\s*end\s+(\S+)\s*", line)
        declaration = re.match(r"\s*(?:@\[[^\n]*?\]\s*)*(theorem|lemma)\s+([\w][\w']*)", line)
        if start:
            stack.append((start[1], start[2]))
        elif end:
            assert stack and stack[-1][1] == end[1]
            stack.pop()
        elif declaration:
            full = ".".join([v for kind, v in stack if kind == "namespace"] + [declaration[2]])
            if full == name:
                body = "\n".join(lines[index:])
                # Ignore assignments inside explicit binders or strings.
                # The signature ends at the outer proof assignment.
                depth, in_string, escaped, stop = 0, False, False, None
                for offset, char in enumerate(body):
                    if in_string:
                        if escaped:
                            escaped = False
                        elif char == "\\":
                            escaped = True
                        elif char == '"':
                            in_string = False
                        continue
                    if char == '"':
                        in_string = True
                    elif char in "([{⟨":
                        depth += 1
                    elif char in ")]}⟩":
                        depth -= 1
                    elif depth == 0 and body.startswith(":=", offset):
                        stop = offset
                        break
                assert stop is not None, name
                signature = body[:stop]
                assert name in report["axiom_audit"], name
                return " ".join(signature.split())
    raise AssertionError((name, module, "No matching compiled theorem signature"))


def source_check(path):
    base = baseline()
    prior = read(file(base["prior_manuscript_verification"]["path"]))
    mapping = read(LEAN_MAP)
    assert mapping["status"] == "ROOT_ACCEPTED_G044_MANUSCRIPT_019_LEAN_MAP"
    records = mapping["new_declarations"]
    assert records and len(records) == len({item["name"] for item in records})
    old_names = prior["audited_lean_identifiers"]
    new_names = [item["name"] for item in records]
    assert not set(old_names) & set(new_names)
    report = read(REPORT)
    assert sha(REPORT) == REPORT_SHA256
    for item in records:
        module = item["module"] if item["module"].startswith("DegreeSix.") else "DegreeSix." + item["module"]
        lean = REPO / "formal/degree_six" / (module.replace(".", "/") + ".lean")
        assert sha(lean) == item["source_sha256"] == report["source_sha256"][relative(lean)]
        assert text_sha(lean_signature(item["name"], module)) == item["signature_sha256"]
    source = Path(path).read_text()
    pieces, bibliography = protected_parts(source)
    old_pieces, old_bibliography = protected_parts(OLD.read_text(), original=True)
    assert pieces[:len(old_pieces)] == old_pieces, "The 14 statements and 13 original proofs must remain a literal prefix"
    assert bibliography == old_bibliography
    additions = Counter(kind for kind, _ in pieces[len(old_pieces):])
    assert sum(additions[k] for k in ("theorem", "proposition", "lemma", "corollary")) == 4
    assert additions["proof"] == 4
    names = re.findall(r"\\path\{(DegreeSix\.[^}]+)\}", source)
    assert len(names) == len(set(names)) == 196 + len(new_names)
    assert [name for name in names if name in set(old_names)] == old_names
    assert [name for name in names if name not in set(old_names)] == new_names
    assert set(names) <= set(report["axiom_audit"])
    assert all(set(report["axiom_audit"][name]) <= ALLOWED_AXIOMS for name in names)
    labels = re.findall(r"\\label\{([^}]+)\}", source)
    assert len(labels) == len(set(labels))
    assert set(re.findall(r"\\(?:eqref|ref)\{([^}]+)\}", source)) <= set(labels)
    assert "\ufffd" not in source and "\t" not in source
    assert r"\\path{" not in source and r"\\Q" not in source
    return {"source": relative(Path(path)), "source_sha256": sha(path), "audited_lean_identifiers": names,
            "new_lean_identifiers": new_names, "old_lean_identifiers": 196,
            "mathematical_statements": 18, "proofs": 17, "bibliographic_entries": 15,
            "preserved_original_statements": 14, "preserved_original_proofs": 13,
            "restated_compiled_statements": 4, "restated_compiled_proofs": 4,
            "lean_identifier_map_sha256": sha(LEAN_MAP), "lean_validation_sha256": REPORT_SHA256}


def release_identity(release=None):
    release = read(RELEASE) if release is None else release
    fields = ("status", "baseline_sha256", "lean_validation", "lean_validation_sha256",
              "reviewed_draft", "reviewed_draft_sha256", "lean_identifier_map", "lean_identifier_map_sha256",
              "claude_editorial_manifest", "claude_editorial_manifest_sha256", "target_source", "target_source_sha256",
              "workflow_scripts_sha256")
    return {field: release[field] for field in fields}


def check_release(action):
    base, report, prior = preservation()
    release = read(RELEASE)
    assert release["status"] == "ROOT_RELEASE_G044_MANUSCRIPT_019"
    assert release["accepted_global_validation"] is True and release[action] is True
    assert release["baseline_sha256"] == BASELINE_SHA256
    assert release["lean_validation"] == relative(REPORT) and release["lean_validation_sha256"] == REPORT_SHA256
    assert release["target_source"] == relative(TARGET) and release["target_source_sha256"] == sha(TARGET)
    assert release["lean_identifier_map"] == relative(LEAN_MAP) and release["lean_identifier_map_sha256"] == sha(LEAN_MAP)
    draft = file(release["reviewed_draft"])
    assert sha(draft) == release["reviewed_draft_sha256"]
    source_check(draft)
    final_source = source_check(TARGET)
    assert "0.19-local" in TARGET.read_text() and "0.19-draft" not in TARGET.read_text()
    editorial = file(release["claude_editorial_manifest"])
    assert sha(editorial) == release["claude_editorial_manifest_sha256"]
    advice = read(editorial)
    assert advice["consultation_status"] == "TERMINAL_OK", "A rejected or running consultation is not completed advice"
    hashes(advice["files_sha256"])
    run = file(advice["terminal_run"])
    assert sha(run) == advice["terminal_run_sha256"] and read(run)["status"] == "TERMINAL_OK"
    assert sha(file(advice["editorial_response"])) == advice["editorial_response_sha256"]
    assert sha(file(advice["accepted_root_review"])) == advice["accepted_root_review_sha256"]
    assert file(advice["accepted_root_review"]).read_text().strip()
    expected = {relative(SESSION / name) for name in ("common.py", "compile_wsl.py", "verify.py")}
    assert set(release["workflow_scripts_sha256"]) == expected
    hashes(release["workflow_scripts_sha256"])
    assert release["new_mathematical_claims_authorized"] is False and release["external_publication"] is False
    return base, report, prior, release, final_source


def next_folder(prefix):
    folders = [p for p in SESSION.glob(prefix + "[0-9][0-9][0-9]") if p.is_dir()]
    number = max((int(p.name[len(prefix):]) for p in folders), default=0) + 1
    folder = SESSION / f"{prefix}{number:03d}"
    folder.mkdir()
    return folder


def check_toolchain():
    assert sha(TOOLCHAIN) == TOOLCHAIN_SHA256
    data = read(TOOLCHAIN)
    assert data["release"] == "tectonic@0.17.0"
    assert data["executable"] == str(TOOL)
    assert data["executable_sha256"] == sha(TOOL) == EXPECTED_TOOL_SHA256
    assert data["cache_environment"] == CACHE_ENVIRONMENT and data["shell_escape_disabled"] is True
    return data

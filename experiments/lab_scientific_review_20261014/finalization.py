#!/usr/bin/env python3
"""Integrate two installed local review PDFs into append-only lab documentation.

Modes are read-only --check, one-time --integrate, and read-only --final-check.
No rendering, new mathematics, goal change, commit, push or publication occurs.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import re
import sys
import traceback
import unicodedata
from pathlib import Path

import verify_pdf
from common import (BASELINE, BASELINE_SHA256, DOCUMENTS,
                    INDEPENDENT_ADJUDICATION, INDEPENDENT_MANIFEST, MATH_REPORT,
                    MATH_REPORT_SHA256, OLD_COMMON, PRIOR_FINAL, PRIOR_GOAL,
                    PRIOR_VERIFICATION, REGISTRY_BEFORE, RELEASE, REPO, SESSION,
                    SOURCE_VALIDATION_ENGLISH,
                    check_independent_review, file, frozen_baseline, read, relative,
                    sha, verify_hashes,
                    write_once)


FINALIZER = Path(__file__).resolve()
CERTIFICATE = SESSION / "verification.json"
REGISTRY = REPO / "reports/claims.json"
CATALOGUE = SESSION / "catalogue.json"
CATALOGUE_ENGLISH = SESSION / "catalogue_english.json"
EXAMPLES = SESSION / "examples/certificate.json"
SOL_AUDIT = SESSION / "literature/primary_audit_sol.json"
ROOT_AUDIT = SESSION / "literature/primary_audit_root.json"
PRIOR_AUDIT = REPO / "manuscripts/degree_six/prior_art_audit.json"
CLAUDE_REVIEW = SESSION / "reviews/claude_scientific_review.json"
CLAUDE_RUN = REPO / "experiments/claude_lab_review_20261014/run.json"
CLAUDE_PROMPT = REPO / "experiments/claude_lab_review_20261014/prompt.txt"
NEW_README = REPO / "manuscripts/lab_review/README.md"
ARCHIVE = SESSION / "finalization_baseline"
INTEGRATION = SESSION / "finalization.json"
SESSION_NOTE = SESSION / "notes/session_finalization.md"
FINAL = SESSION / "final_integrity.json"
ACTIVE_DOCUMENTS = ("README.md", "STATE.md", "RESEARCH_QUESTION.md",
                    "formal/degree_six/README.md")
HISTORICAL_README = "manuscripts/degree_six/README.md"
FINAL_STATUS = "PASS_LAB_SCIENTIFIC_REVIEW_0_1_DOCUMENTARY_FINALIZATION"
MILESTONE_TITLE = "## Revue scientifique locale 0.1 — article et supplément PDF en anglais, 14 octobre 2026"
INTEGRATION_ACTIVE = False
NEW_README_CREATED = False


def digest_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _title_key(value: str) -> str:
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", value).casefold())


def _relative_link(from_document: Path, target: Path) -> str:
    return os.path.relpath(target, from_document.parent).replace(os.sep, "/")


def _check_catalogue(original: dict, release: dict) -> dict:
    assert sha(CATALOGUE) == release["evidence_sha256"][relative(CATALOGUE)]
    catalogue = read(CATALOGUE)
    assert catalogue["counts"]["claims"] == len(catalogue["entries"]) == 262
    assert catalogue["counts"]["families"] == len(catalogue["families"]) == 10
    assert catalogue["source_registry_sha256"] == sha(REGISTRY_BEFORE)
    assert catalogue["source_inventory_sha256"] == release["catalogue_sha256"]
    assert catalogue["editorial_scope"] == "Index of 262 historical claims; not 262 validated theorems"
    ids = [item["id"] for item in catalogue["entries"]]
    assert ids == [item["id"] for item in original["claims"]]
    for number, (item, prior) in enumerate(zip(catalogue["entries"], original["claims"])):
        assert item["registry_pointer"] == f"/claims/{number}"
        for field, renamed in (("statement", "statement"), ("hypotheses", "hypotheses"),
                               ("evidence", "evidence"), ("status_historical", "status")):
            assert item[field] == prior[renamed], (item["id"], field)
        assert item["proof_level_index"] and item["family"]
    families = catalogue["families"]
    flattened = [identifier for family in families for identifier in family["claim_ids"]]
    assert len(flattened) == len(set(flattened)) == 262 and set(flattened) == set(ids)
    assert all(family["count"] == len(family["claim_ids"]) for family in families)
    assert len({family["code"] for family in families}) == 10
    family_by_id = {identifier: family["code"] for family in families
                    for identifier in family["claim_ids"]}
    assert all(family_by_id[item["id"]] == item["family"] for item in catalogue["entries"])
    assert catalogue["counts"]["historical_refuted_conjectures"] == 2
    assert len(catalogue["historical_refuted_conjecture_ids"]) == 2
    return catalogue


def _check_literature(release: dict) -> dict:
    for path in (SOL_AUDIT, ROOT_AUDIT):
        assert sha(path) == release["evidence_sha256"][relative(path)]
    # The old audit is in the baseline's frozen 42 manuscript files.
    prior, sol, root = read(PRIOR_AUDIT), read(SOL_AUDIT), read(ROOT_AUDIT)
    old = prior["verified_primary_sources"]
    newer = sol["sources"] + root["new_primary_reads"]
    assert len(old) == 15 and len(prior["unverified_or_partial_sources"]) == 8
    assert len(sol["sources"]) == sol["read_primary_text_count"] == 8
    assert len(root["new_primary_reads"]) == root["primary_read_count"] == 2
    assert all(item["access"].startswith("PRIMARY_BODY_OPENED") for item in sol["sources"])
    assert all(item["access"].startswith("BODY_OPENED") for item in root["new_primary_reads"])
    assert root["priority_established"] is False
    old_titles = [_title_key(item["title"]) for item in old]
    overlap = []
    for item in newer:
        title = _title_key(item["title"])
        hit = [old_item["id"] for old_item, old_title in zip(old, old_titles)
               if title in old_title or old_title.endswith(title)]
        assert len(hit) <= 1, item["id"]
        if hit:
            overlap.append((item["id"], hit[0]))
    assert set(overlap) == {("S11", "sagnol"), ("NR08", "nr"),
                            ("NRS08", "nrs"), ("GPW87", "gpw")}
    assert len(old) + len(newer) - len(overlap) == 21
    return {"targeted_primary_texts": 21, "inherited": 15, "distinct_added": 6,
            "overlapping_rereads": 4, "old_partial_or_unverified": 8,
            "exhaustive_prior_art_audit": False, "priority_established": False}


def _check_examples(release: dict) -> dict:
    assert sha(EXAMPLES) == release["evidence_sha256"][relative(EXAMPLES)]
    item = read(EXAMPLES)
    assert item["status"] == "PASS_EXACT_FINITE_CHECKS"
    assert set(("three_label_machine", "twelve_label_sizing",
                "nine_vs_eleven_labels", "joint_kernel_rounding")) <= set(item)
    assert item["three_label_machine"]["optimal_error_from_G041"] == "3/4"
    assert item["twelve_label_sizing"]["minimum_states_from_FCL054"] == 10
    assert item["twelve_label_sizing"]["cases"][0]["error_from_FCL054"] == "1/2"
    assert item["twelve_label_sizing"]["cases"][1]["error_from_FCL054"] == "2/3"
    assert item["nine_vs_eleven_labels"]["q4"]["GH_integer_attainment"] is True
    assert item["nine_vs_eleven_labels"]["q5"]["GH_integer_attainment"] is False
    assert item["joint_kernel_rounding"]["alpha_plus_T_beta"] == "1/625"
    assert item["universal_theorems_not_reproved_by_script"]
    return {"exact_instance_examples": 4, "new_universal_theorems_from_examples": False}


def _check_claude(release: dict) -> dict:
    assert sha(CLAUDE_REVIEW) == release["evidence_sha256"][relative(CLAUDE_REVIEW)]
    review = read(CLAUDE_REVIEW)
    assert review["verdict"]["scientific_validation_by_claude"] is False
    assert review["verdict"]["publication_ready_as_is"] is False
    manifest = read(file(release["claude_manifest"]))
    assert manifest["consultation_status"] == "TERMINAL_OK"
    assert file(manifest["terminal_run"]) == CLAUDE_RUN
    assert sha(CLAUDE_RUN) == manifest["terminal_run_sha256"]
    run = read(CLAUDE_RUN)
    assert run["status"] == "TERMINAL_OK" and run["returncode"] == 0
    assert run["timed_out"] is False and run["interrupted"] is False
    assert run["cleanup_reap_pending"] is False
    assert run["tools_enabled"] is False and run["automatic_relaunch"] is False
    assert run["timeout_seconds"] == 2700
    assert run["max_output_tokens_per_turn"] == 128000
    assert run["max_agentic_turns"] == run["num_turns"] == 1
    assert run["argv"][run["argv"].index("--model") + 1] == "claude-opus-5-5"
    assert run["argv"][run["argv"].index("--effort") + 1] == "high"
    assert run["argv"][run["argv"].index("--tools") + 1] == ""
    assert run["authorization"] == "Conserver le CLI et la limite stricte de 45 minutes"
    assert sha(CLAUDE_PROMPT) == run["prompt_sha256"]
    assert release["evidence_sha256"][relative(CLAUDE_PROMPT)] == sha(CLAUDE_PROMPT)
    assert 854 <= run["elapsed_seconds"] < 855
    assert run["usage"]["output_tokens"] == 86866
    assert run["usage"]["output_tokens_details"]["thinking_tokens"] == 59223
    assert sha(file(manifest["editorial_response"])) == manifest["editorial_response_sha256"]
    assert sha(file(manifest["accepted_root_review"])) == manifest["accepted_root_review_sha256"]
    return {"status": "TERMINAL_OK", "elapsed_seconds": run["elapsed_seconds"],
            "output_tokens": 86866, "thinking_tokens": 59223,
            "max_output_tokens_per_turn": 128000, "timeout_seconds": 2700,
            "max_agentic_turns": 1, "tools_enabled": False,
            "authorization": run["authorization"],
            "scientific_validation_by_claude": False}


def evidence() -> dict:
    base = frozen_baseline(deep=True, pinned_helper=True)
    certificate = verify_pdf.check_installed()
    assert sha(CERTIFICATE) and certificate["status"] == verify_pdf.STATUS
    assert certificate["language"] == "en"
    assert certificate["baseline_sha256"] == BASELINE_SHA256
    assert certificate["math_validation_sha256"] == MATH_REPORT_SHA256
    assert certificate["claim_tags"] == 262
    assert certificate["compiled_lean_identifiers"] == 219
    assert certificate["lean_modules"] == 489
    assert certificate["lean_audited_declarations"] == 3144
    assert certificate["new_mathematical_claims_authorized"] is False
    assert certificate["new_formalization_performed"] is False
    assert certificate["novelty_established"] is False
    assert certificate["external_publication"] is False
    release = read(RELEASE)
    assert release["status"] == "ROOT_RELEASE_LAB_REVIEW_0_1"
    assert release["allow_installation"] is True
    assert sha(RELEASE) == certificate["root_release_sha256"]
    assert release["evidence_sha256"][relative(FINALIZER)] == sha(FINALIZER)
    assert certificate["artifacts_sha256"][relative(FINALIZER)] == sha(FINALIZER)
    assert release["evidence_sha256"][relative(CATALOGUE)] == sha(CATALOGUE)
    assert certificate["artifacts_sha256"][relative(CATALOGUE)] == sha(CATALOGUE)
    assert release["language"] == "en"
    assert release["evidence_sha256"][relative(CATALOGUE_ENGLISH)] == sha(CATALOGUE_ENGLISH)
    assert certificate["artifacts_sha256"][relative(CATALOGUE_ENGLISH)] == sha(CATALOGUE_ENGLISH)
    english_catalogue = read(CATALOGUE_ENGLISH)
    assert english_catalogue["claim_count"] == 262
    assert english_catalogue["family_count"] == 10
    assert len(english_catalogue["entries"]) == 262
    assert len(english_catalogue["families"]) == 10
    assert english_catalogue["source_registry_sha256"] == sha(REGISTRY_BEFORE)
    assert release["evidence_sha256"][relative(SOURCE_VALIDATION_ENGLISH)] == sha(SOURCE_VALIDATION_ENGLISH)
    assert certificate["artifacts_sha256"][relative(SOURCE_VALIDATION_ENGLISH)] == sha(SOURCE_VALIDATION_ENGLISH)
    source_validation = read(SOURCE_VALIDATION_ENGLISH)
    assert source_validation["status"] == "PASS_ENGLISH_REVIEW_SOURCE_VALIDATION"
    assert source_validation["language"] == "en"
    assert source_validation["sources_sha256"] == {
        kind: sha(path) for kind, path in DOCUMENTS.items()
    }
    assert source_validation["catalogue_english"] == relative(CATALOGUE_ENGLISH)
    assert source_validation["catalogue_english_sha256"] == sha(CATALOGUE_ENGLISH)
    assert source_validation["claim_count"] == 262
    assert source_validation["family_count"] == 10
    assert source_validation["statements"] == 18
    assert source_validation["proofs"] == 17
    assert source_validation["lean_identifiers"] == 219
    assert source_validation["french_archives_preserved"] is True
    assert source_validation["external_publication"] is False
    assert sha(MATH_REPORT) == MATH_REPORT_SHA256
    assert sha(PRIOR_VERIFICATION) == base["prior_manuscript_verification_sha256"]
    assert sha(PRIOR_FINAL) == base["prior_manuscript_session_sha256"][relative(PRIOR_FINAL)]
    assert sha(PRIOR_GOAL) == base["prior_manuscript_session_sha256"][relative(PRIOR_GOAL)]
    original = read(REGISTRY_BEFORE)
    assert len(original["claims"]) == 262
    assert len(original["formal_verifications"]) == 46
    assert len(original["manuscript_drafts"]) == 19
    assert len(original["manuscript_outputs"]) == 18
    catalogue = _check_catalogue(original, release)
    literature = _check_literature(release)
    examples = _check_examples(release)
    claude = _check_claude(release)
    claude_independent = check_independent_review(
        release, artifacts=certificate["artifacts_sha256"])
    for kind, source in DOCUMENTS.items():
        item = certificate["documents"][kind]
        assert sha(source) == item["source_sha256"]
        assert sha(source.with_suffix(".pdf")) == item["pdf_sha256"]
        assert item["pages"] >= (10 if kind == "main" else 45)
    assert sha(REPO / HISTORICAL_README) == base["state_documents_sha256"][HISTORICAL_README]
    return {"base": base, "certificate": certificate, "release": release,
            "registry_before": original, "catalogue": catalogue,
            "literature": literature, "examples": examples, "claude": claude,
            "claude_independent": claude_independent,
            "english_source_validation": source_validation}


def registry_plan(context: dict) -> tuple[bytes, dict]:
    before = context["registry_before"]
    assert sha(REGISTRY) == context["base"]["registry_before_sha256"]
    assert read(REGISTRY) == before
    records = context["certificate"]["registry_records_to_append"]
    assert set(records) == {"manuscript_drafts", "manuscript_outputs"}
    drafts, outputs = records["manuscript_drafts"], records["manuscript_outputs"]
    assert len(drafts) == len(outputs) == 2
    for index, kind in enumerate(("main", "supplement")):
        version = f"0.1-review-{kind}"
        source = DOCUMENTS[kind]
        item = context["certificate"]["documents"][kind]
        draft, output = drafts[index], outputs[index]
        assert set(draft) == {"date", "version", "source", "source_sha256", "status"}
        assert set(output) == {"date", "version", "path", "sha256", "pages", "verification", "status"}
        assert draft["version"] == output["version"] == version
        assert draft["date"] == output["date"] == "2026-10-14"
        assert draft["source"] == relative(source) and draft["source_sha256"] == item["source_sha256"]
        assert output["path"] == relative(source.with_suffix(".pdf"))
        assert output["sha256"] == item["pdf_sha256"] and output["pages"] == item["pages"]
        assert output["verification"] == relative(CERTIFICATE)
        assert not any(entry.get("version") == version for entry in before["manuscript_drafts"])
        assert not any(entry.get("version") == version for entry in before["manuscript_outputs"])
    after = copy.deepcopy(before)
    after["manuscript_drafts"].extend(copy.deepcopy(drafts))
    after["manuscript_outputs"].extend(copy.deepcopy(outputs))
    assert set(after) == set(before)
    assert after["claims"] == before["claims"] and len(after["claims"]) == 262
    assert after["formal_verifications"] == before["formal_verifications"]
    assert len(after["formal_verifications"]) == 46
    assert len(after["manuscript_drafts"]) == 21
    assert len(after["manuscript_outputs"]) == 20
    data = (json.dumps(after, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    return data, after


def milestone(path: Path, context: dict) -> str:
    link = lambda target: _relative_link(path, target)
    main, supplement = DOCUMENTS["main"], DOCUMENTS["supplement"]
    return f'''{MILESTONE_TITLE}

[Article anonyme en anglais]({link(main)}) et [PDF]({link(main.with_suffix('.pdf'))}) ; [supplément en anglais]({link(supplement)}) et [PDF]({link(supplement.with_suffix('.pdf'))}) : deux versions locales certifiées par le [reçu PDF]({link(CERTIFICATE)}). L'article comporte quatre figures vectorielles, avec leurs schémas et valeurs exactes identifiés. Le [catalogue anglais]({link(CATALOGUE_ENGLISH)}) indexe les 262 affirmations historiques en 10 familles, avec hypothèses, portée et niveaux de preuve distincts ; elles ne sont pas toutes des théorèmes validés. La frontière Lean réutilisée est G044 (489 modules, 3144 déclarations auditées, 219 identifiants cités), sans nouveau résultat formalisé.

Quatre exemples finis ont un [contrôle rationnel exact]({link(EXAMPLES)}) : machine à 3 labels, seuil à 12 labels, marges GH pour 9 contre 11 labels, et perturbation jointe des noyaux. Les conclusions générales invoquent séparément les preuves analytiques et les théorèmes Lean indiqués. L'[audit primaire ciblé]({link(SOL_AUDIT)}) et son [complément]({link(ROOT_AUDIT)}) portent le total à 21 textes distincts lus par passages (15 hérités, 6 ajoutés) ; les dossiers partiels ou inaccessibles restent signalés, sans priorité établie. La première consultation Claude Opus 5.5 High, autorisée pour 45 minutes, a duré 14 min 14 s, un appel, outils désactivés, plafond 128000 tokens, 86866 tokens de sortie dont 59223 de réflexion ; sa [revue éditoriale]({link(CLAUDE_REVIEW)}) ne vaut ni preuve ni validation scientifique. Une seconde [consultation indépendante des deux sources anglaises]({link(INDEPENDENT_MANIFEST)}) a reçu un consentement exact distinct et une [adjudication locale]({link(INDEPENDENT_ADJUDICATION)}) ; elle ne vaut pas davantage validation scientifique. Le contrat explicite action/observation, préparations, quantificateurs et mémoires demeure celui des sources ; aucune publication externe ni mise à jour du goal.
'''


def document_plan(context: dict) -> tuple[dict[Path, tuple[bytes, bytes]], dict]:
    base = context["base"]
    assert set(base["state_documents_sha256"]) == set(ACTIVE_DOCUMENTS) | {HISTORICAL_README}
    result, chain = {}, {}
    for name in ACTIVE_DOCUMENTS:
        path = REPO / name
        old = path.read_bytes()
        assert digest_bytes(old) == base["state_documents_sha256"][name]
        text = old.decode("utf-8")
        assert text.startswith("# ") and "\n" in text
        assert MILESTONE_TITLE not in text
        offset = old.index(b"\n") + 1
        inserted = ("\n" + milestone(path, context) + "\n").encode("utf-8")
        new = old[:offset] + inserted + old[offset:]
        assert new[:offset] + new[offset + len(inserted):] == old
        result[path] = (old, new)
        chain[name] = {"before_sha256": digest_bytes(old), "after_sha256": digest_bytes(new),
                       "insert_at_byte": offset, "inserted_bytes": len(inserted),
                       "inserted_sha256": digest_bytes(inserted),
                       "historical_body_preserved_verbatim": True}
    assert sha(REPO / HISTORICAL_README) == base["state_documents_sha256"][HISTORICAL_README]
    return result, chain


def new_readme(context: dict) -> bytes:
    cert = context["certificate"]
    main, supplement = cert["documents"]["main"], cert["documents"]["supplement"]
    text = f'''# Local laboratory scientific review — English PDFs, version 0.1

This anonymous English review comprises the [article](main_v0_1.tex) ([PDF](main_v0_1.pdf), {main['pages']} pages) and [technical supplement](supplement_v0_1.tex) ([PDF](supplement_v0_1.pdf), {supplement['pages']} pages). The article contains four vector figures: a causal-interface schematic and three exact finite illustrations. The [English-source validation](../../experiments/lab_scientific_review_20261014/source_validation_english.json) and [local PDF certificate](../../experiments/lab_scientific_review_20261014/verification.json) link the sources to the catalogue, offline WSL Tectonic rendering, NFKC text check, overflow check, and full-page visual reviews by root and Luna. No external submission or publication has occurred.

The [English catalogue](../../experiments/lab_scientific_review_20261014/catalogue_english.json) indexes 262 historical claims in 10 families, each with its own assumptions, status, and proof level. The supplement cites 219 Lean identifiers from G044, which compiled 489 modules and audited 3,144 declarations; those identifiers do not formalize all 262 claims. The [four exact examples](../../experiments/lab_scientific_review_20261014/examples/certificate.json) are rational instances, not new universal theorems. The targeted prior-art audit covers 21 distinct primary texts in selected passages: 15 inherited and 6 added. Partial readings and inaccessible sources remain marked. Novelty and historical priority are not established.

The [first Claude consultation review](../../experiments/lab_scientific_review_20261014/reviews/claude_scientific_review.json) records one Opus 5.5 High call via the WSL CLI (14 min 14 s, tools disabled, 128,000-token output cap, 45-minute timeout; 86,866 output tokens, including 59,223 thinking tokens). A separate [independent review of the English sources](../../experiments/lab_scientific_review_20261014/claude_independent_consultation_manifest.json) has its own exact user authorization and [local adjudication](../../experiments/lab_scientific_review_20261014/reviews/claude_english_independent_root.json). These reviews do not replace analytic proofs, exact checks, or compiled Lean formalization, and neither scientifically validates the manuscript. The laboratory contract specifies the interface and action/observation order, preparations, quantifiers, and all memory. Open obligations remain in [STATE](../../STATE.md) and [RESEARCH_QUESTION](../../RESEARCH_QUESTION.md).
'''
    return text.encode("utf-8")


def ready_plan() -> dict:
    assert not FINAL.exists(), "Already integrated; use --final-check"
    for path in (INTEGRATION, SESSION_NOTE):
        assert not path.exists(), (path, "incomplete or previous integration requires review")
    assert not NEW_README.exists(), "Preserve a pre-existing lab_review README"
    context = evidence()
    registry_data, _after = registry_plan(context)
    docs, chain = document_plan(context)
    readme = new_readme(context)
    if ARCHIVE.exists():
        assert ARCHIVE.is_dir()
        for source in (REGISTRY, REPO / HISTORICAL_README, *docs):
            backup = ARCHIVE / source.relative_to(REPO)
            assert backup.is_file() and sha(backup) == sha(source), \
                (backup, "archive from an interrupted run differs from the pristine source")
    return {"context": context, "registry_data": registry_data,
            "documents": docs, "document_chain": chain, "new_readme": readme,
            "planned_registry_after_sha256": digest_bytes(registry_data),
            "planned_readme_sha256": digest_bytes(readme)}


def _atomic_replace(path: Path, data: bytes) -> None:
    temp = path.with_name(path.name + ".lab_review_pending")
    assert not temp.exists(), temp
    with temp.open("xb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temp, path)


def _session_note(plan: dict) -> str:
    context = plan["context"]
    cert = context["certificate"]
    run = context["claude"]
    independent = context["claude_independent"]
    return f'''# Session de finalisation documentaire — revue du laboratoire 0.1

14 octobre 2026. Les deux PDF locaux en anglais installés sont liés au certificat `{relative(CERTIFICATE)}` (SHA-256 `{sha(CERTIFICATE)}`). Le main comporte quatre figures vectorielles et compte {cert['documents']['main']['pages']} pages ; le supplément compte {cert['documents']['supplement']['pages']} pages. Chaque page a été exportée et revue par root et Luna. Les sources et PDF archivés, le catalogue anglais, les contrôles exacts, la release et les reçus Claude sont vérifiés par empreinte avant intégration.

Le registre a reçu exactement deux brouillons (`0.1-review-main`, `0.1-review-supplement`) et deux sorties de même version en queue de liste. Les 262 affirmations historiques, 46 vérifications formelles et tous les autres champs ont été conservés. Les quatre documents actifs ont reçu un jalon en tête, sans perte d'un seul octet du corps antérieur ; leurs états avant mutation sont dans `finalization_baseline/`. Le `manuscripts/degree_six/README.md` historique est resté identique à la baseline. Un nouveau `manuscripts/lab_review/README.md` décrit les deux versions.

G044 (489 modules, 3144 déclarations auditées), les 125 artefacts de la session 0.19 et les 42 fichiers de manuscrits historiques restent physiquement contrôlés. Le catalogue suit 262 affirmations en 10 familles sans les déclarer toutes démontrées. Quatre exemples rationnels ont été contrôlés sur leurs instances : machine à trois labels, seuil à douze labels, marges GH neuf/onze labels et arrondi du noyau joint. L'audit primaire ciblé contient 21 textes distincts lus par passages, soit 15 hérités et 6 ajoutés ; les 8 dossiers hérités partiels/non vérifiés sont signalés. Aucune recherche exhaustive de priorité n'est revendiquée.

La première consultation Claude Opus 5.5 High a été un appel CLI WSL, avec outils désactivés et consentement exact « {run['authorization']} », délai strict 2700 s et plafond de sortie 128000 tokens. Durée réelle {run['elapsed_seconds']:.2f} s (14 min 14 s), {run['output_tokens']} tokens de sortie dont {run['thinking_tokens']} de réflexion. Une seconde consultation indépendante des deux sources anglaises, avec autorisation exacte distincte, a été terminale en {independent['elapsed_seconds']:.2f} s, {independent['output_tokens']} tokens de sortie dont {independent['thinking_tokens']} de réflexion ; son [manifeste]({_relative_link(SESSION_NOTE, INDEPENDENT_MANIFEST)}) et son [adjudication locale]({_relative_link(SESSION_NOTE, INDEPENDENT_ADJUDICATION)}) lient les sources examinées aux sources finales ou à un delta contrôlé, sans constat bloquant. Aucune consultation ne valide scientifiquement le manuscrit. Aucun nouvel énoncé mathématique, contrôle Lean, rendu, commit, push, publication externe ou changement du goal n'a été effectué par cette finalisation.
'''


def _archive_before(plan: dict) -> dict[str, str]:
    if not ARCHIVE.exists():
        ARCHIVE.mkdir(exist_ok=False)
    backups = {REGISTRY: REGISTRY.read_bytes()}
    backups.update({path: pair[0] for path, pair in plan["documents"].items()})
    backups[REPO / HISTORICAL_README] = (REPO / HISTORICAL_README).read_bytes()
    result = {}
    for active, data in backups.items():
        archive = ARCHIVE / active.relative_to(REPO)
        archive.parent.mkdir(parents=True, exist_ok=True)
        if not archive.exists():
            with archive.open("xb") as stream:
                stream.write(data)
        assert sha(archive) == digest_bytes(data)
        result[relative(archive)] = sha(archive)
    return result


def _stable_artifacts(plan: dict, backup_hashes: dict, note: Path) -> dict[str, str]:
    cert = plan["context"]["certificate"]
    paths = {FINALIZER, BASELINE, REGISTRY_BEFORE, RELEASE, CERTIFICATE,
             PRIOR_VERIFICATION, PRIOR_FINAL, PRIOR_GOAL, OLD_COMMON,
             MATH_REPORT, CATALOGUE, CATALOGUE_ENGLISH, SOURCE_VALIDATION_ENGLISH,
             EXAMPLES, SOL_AUDIT, ROOT_AUDIT,
             PRIOR_AUDIT, CLAUDE_REVIEW, CLAUDE_RUN, CLAUDE_PROMPT,
             INDEPENDENT_MANIFEST, INDEPENDENT_ADJUDICATION,
             REGISTRY, NEW_README, REPO / HISTORICAL_README,
             INTEGRATION, note}
    paths.update(REPO / name for name in ACTIVE_DOCUMENTS)
    paths.update(DOCUMENTS.values())
    paths.update(source.with_suffix(".pdf") for source in DOCUMENTS.values())
    paths.update(file(path) for path in backup_hashes)
    paths.update(path for path in ARCHIVE.rglob("*") if path.is_file())
    paths.update(path for path in SESSION.glob("finalization_failure[0-9][0-9][0-9].json")
                 if path.is_file())
    paths.update(file(path) for path in cert["artifacts_sha256"])
    assert all(path.is_file() for path in paths)
    assert FINAL not in paths
    assert not any(path.name in ("render.lock", "verification.json.tmp", "stdout.log")
                   or path.name.endswith(".lab_review_pending") for path in paths)
    return {relative(path): sha(path) for path in sorted(paths)}


def _integrate_unchecked() -> dict:
    global INTEGRATION_ACTIVE, NEW_README_CREATED
    if FINAL.exists():
        result = final_check()
        return {"status": "ALREADY_INTEGRATED_VERIFIED", "final_integrity": relative(FINAL),
                "final_integrity_sha256": sha(FINAL), "registry_claims": result["registry_claims"]}
    plan = ready_plan()
    context = plan["context"]
    certificate_sha = sha(CERTIFICATE)
    release_sha = sha(RELEASE)
    staged = {REGISTRY: plan["registry_data"]}
    staged.update({path: pair[1] for path, pair in plan["documents"].items()})
    staged[NEW_README] = plan["new_readme"]
    assert all(not path.with_name(path.name + ".lab_review_pending").exists() for path in staged)
    backups = _archive_before(plan)
    INTEGRATION_ACTIVE = True
    for path, content in staged.items():
        if path == NEW_README:
            assert not path.exists()
            with path.open("xb") as output:
                output.write(content)
            NEW_README_CREATED = True
        else:
            _atomic_replace(path, content)
    assert sha(REGISTRY) == plan["planned_registry_after_sha256"]
    assert sha(NEW_README) == plan["planned_readme_sha256"]
    assert sha(REPO / HISTORICAL_README) == context["base"]["state_documents_sha256"][HISTORICAL_README]
    for name, record in plan["document_chain"].items():
        assert sha(REPO / name) == record["after_sha256"]
    result = {
        "status": "PASS_LAB_REVIEW_0_1_DOCUMENTARY_INTEGRATION",
        "date": "2026-10-14", "language": "en",
        "verification": relative(CERTIFICATE),
        "verification_sha256": certificate_sha,
        "root_release_sha256": release_sha,
        "claude_independent_manifest_sha256": context["claude_independent"]["manifest_sha256"],
        "registry_before_sha256": context["base"]["registry_before_sha256"],
        "registry_after_sha256": sha(REGISTRY),
        "registry_counts_before": context["base"]["registry_counts"],
        "registry_counts_after": {"claims": 262, "formal_verifications": 46,
                                  "manuscript_drafts": 21, "manuscript_outputs": 20},
        "registry_append_only": ["manuscript_drafts", "manuscript_outputs"],
        "document_chain": plan["document_chain"],
        "new_readme": relative(NEW_README), "new_readme_sha256": sha(NEW_README),
        "historical_degree_six_readme_sha256": sha(REPO / HISTORICAL_README),
        "baseline_archive_sha256": backups,
        "new_mathematical_claims_authorized": False,
        "new_formalization_performed": False,
        "new_render_performed": False,
        "goal_status_update_performed": False, "external_publication": False,
    }
    write_once(INTEGRATION, result)
    SESSION_NOTE.parent.mkdir(parents=True, exist_ok=True)
    with SESSION_NOTE.open("x", encoding="utf-8") as stream:
        stream.write(_session_note(plan))
    # Old strict registry/document comparisons are intentionally disabled;
    # the pinned 0.19 helper still verifies G044 and historical archives.
    frozen_baseline(deep=True, pinned_helper=True)
    verify_pdf.check_installed()
    assert sha(CERTIFICATE) == certificate_sha and sha(RELEASE) == release_sha
    verify_hashes(backups)
    post = _stable_artifacts(plan, backups, SESSION_NOTE)
    final = {
        "status": FINAL_STATUS, "date": "2026-10-14", "installed": True,
        "language": "en",
        "verification": relative(CERTIFICATE), "verification_sha256": certificate_sha,
        "root_release_sha256": release_sha,
        "baseline_sha256": BASELINE_SHA256,
        "math_validation_sha256": MATH_REPORT_SHA256,
        "prior_verification_sha256": sha(PRIOR_VERIFICATION),
        "prior_final_integrity_sha256": sha(PRIOR_FINAL),
        "prior_goal_receipt_sha256": sha(PRIOR_GOAL),
        "registry_before_sha256": context["base"]["registry_before_sha256"],
        "registry_after_sha256": sha(REGISTRY),
        "registry_claims": 262, "registry_formal_verifications": 46,
        "registry_manuscript_drafts": 21, "registry_manuscript_outputs": 20,
        "registry_append_only": True,
        "documents_after_sha256": {name: sha(REPO / name) for name in ACTIVE_DOCUMENTS},
        "historical_degree_six_readme_sha256": sha(REPO / HISTORICAL_README),
        "new_readme_sha256": sha(NEW_README),
        "integration": relative(INTEGRATION), "integration_sha256": sha(INTEGRATION),
        "session_note": relative(SESSION_NOTE), "session_note_sha256": sha(SESSION_NOTE),
        "baseline_archive_sha256": backups,
        "post_integration_artifacts_sha256": post,
        "frozen_installed_artifacts_sha256": context["certificate"]["artifacts_sha256"],
        "catalogued_historical_claims": 262, "catalogue_families": 10,
        "targeted_primary_texts": 21, "partial_or_unverified_prior_dossiers": 8,
        "exact_instance_examples": 4,
        "claude_consultation": context["claude"],
        "claude_independent_consultation": context["claude_independent"],
        "compiled_lean_modules": 489, "audited_lean_declarations": 3144,
        "new_mathematical_claims_authorized": False,
        "new_formalization_performed": False,
        "new_render_performed": False,
        "goal_status_update_performed": False,
        "goal_complete": False, "full_lab_solved": False,
        "novelty_established": False, "priority_established": False,
        "external_publication": False,
        "historical_019_and_g044_physically_preserved": True,
        "preservation_check_documents": False,
        "preservation_check_registry": False,
        "base_commit": context["base"]["base_commit"],
    }
    write_once(FINAL, final)
    INTEGRATION_ACTIVE = False
    return {"status": FINAL_STATUS, "final_integrity": relative(FINAL),
            "final_integrity_sha256": sha(FINAL),
            "registry_claims": 262, "registry_formal_verifications": 46,
            "registry_manuscript_drafts": 21, "registry_manuscript_outputs": 20}


def integrate() -> dict:
    global INTEGRATION_ACTIVE, NEW_README_CREATED
    try:
        return _integrate_unchecked()
    except Exception:
        if INTEGRATION_ACTIVE and not FINAL.exists():
            # Restore from backups without deleting the evidence of failure.
            for active in (REGISTRY, *(REPO / name for name in ACTIVE_DOCUMENTS)):
                backup = ARCHIVE / active.relative_to(REPO)
                assert backup.is_file(), (backup, "cannot roll back without archived bytes")
                if not active.exists() or sha(active) != sha(backup):
                    _atomic_replace(active, backup.read_bytes())
            if NEW_README_CREATED and NEW_README.exists():
                NEW_README.unlink()
            failures = ARCHIVE / "failed_artifacts"
            failures.mkdir(exist_ok=True)
            for produced in (INTEGRATION, SESSION_NOTE):
                if produced.exists():
                    number = len(list(failures.glob(produced.name + ".attempt*"))) + 1
                    os.replace(produced, failures / f"{produced.name}.attempt{number:03d}")
            INTEGRATION_ACTIVE = False
            NEW_README_CREATED = False
        raise


def final_check() -> dict:
    base = frozen_baseline(deep=True, pinned_helper=True)
    certificate = verify_pdf.check_installed()
    final = read(FINAL)
    assert final["status"] == FINAL_STATUS and final["installed"] is True
    assert final["language"] == certificate["language"] == "en"
    assert final["baseline_sha256"] == BASELINE_SHA256
    assert final["math_validation_sha256"] == MATH_REPORT_SHA256
    assert final["verification_sha256"] == sha(CERTIFICATE)
    assert final["root_release_sha256"] == sha(RELEASE)
    release = read(RELEASE)
    assert final["claude_consultation"] == _check_claude(release)
    assert final["claude_independent_consultation"] == check_independent_review(
        release, artifacts=certificate["artifacts_sha256"])
    assert read(INTEGRATION)["claude_independent_manifest_sha256"] == \
        final["claude_independent_consultation"]["manifest_sha256"]
    assert final["registry_before_sha256"] == base["registry_before_sha256"]
    assert final["registry_after_sha256"] == sha(REGISTRY)
    assert final["registry_claims"] == 262 and final["registry_formal_verifications"] == 46
    assert final["registry_manuscript_drafts"] == 21 and final["registry_manuscript_outputs"] == 20
    assert final["historical_degree_six_readme_sha256"] == sha(REPO / HISTORICAL_README)
    assert final["historical_degree_six_readme_sha256"] == base["state_documents_sha256"][HISTORICAL_README]
    assert final["new_readme_sha256"] == sha(NEW_README)
    assert final["integration_sha256"] == sha(INTEGRATION)
    assert final["session_note_sha256"] == sha(SESSION_NOTE)
    assert final["frozen_installed_artifacts_sha256"] == certificate["artifacts_sha256"]
    assert final["new_mathematical_claims_authorized"] is False
    assert final["new_formalization_performed"] is False
    assert final["new_render_performed"] is False
    assert final["goal_status_update_performed"] is False
    assert final["goal_complete"] is False and final["full_lab_solved"] is False
    assert final["external_publication"] is False
    verify_hashes(final["baseline_archive_sha256"])
    verify_hashes(final["post_integration_artifacts_sha256"])
    integration = read(INTEGRATION)
    assert integration["registry_after_sha256"] == sha(REGISTRY)
    assert integration["registry_before_sha256"] == base["registry_before_sha256"]
    assert integration["baseline_archive_sha256"] == final["baseline_archive_sha256"]
    original, updated = read(REGISTRY_BEFORE), read(REGISTRY)
    records = certificate["registry_records_to_append"]
    assert set(updated) == set(original)
    for key in set(original) - {"manuscript_drafts", "manuscript_outputs"}:
        assert updated[key] == original[key], key
    assert updated["manuscript_drafts"] == original["manuscript_drafts"] + records["manuscript_drafts"]
    assert updated["manuscript_outputs"] == original["manuscript_outputs"] + records["manuscript_outputs"]
    for name in ACTIVE_DOCUMENTS:
        path = REPO / name
        item = integration["document_chain"][name]
        before = file(relative(ARCHIVE / name)).read_bytes()
        after = path.read_bytes()
        offset, size = item["insert_at_byte"], item["inserted_bytes"]
        assert digest_bytes(before) == item["before_sha256"] == base["state_documents_sha256"][name]
        assert digest_bytes(after) == item["after_sha256"] == final["documents_after_sha256"][name]
        assert digest_bytes(after[offset:offset + size]) == item["inserted_sha256"]
        assert after[:offset] + after[offset + size:] == before
    assert sha(ARCHIVE / HISTORICAL_README) == sha(REPO / HISTORICAL_README)
    return final


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--integrate", action="store_true")
    mode.add_argument("--final-check", action="store_true")
    args = parser.parse_args()
    if args.final_check:
        final = final_check()
        output = {"status": "FINAL_CHECK_PASS", "final_integrity": relative(FINAL),
                  "final_integrity_sha256": sha(FINAL),
                  "registry_claims": final["registry_claims"],
                  "registry_formal_verifications": final["registry_formal_verifications"]}
    elif args.integrate:
        try:
            output = integrate()
        except Exception as exc:
            previous = sorted(SESSION.glob("finalization_failure[0-9][0-9][0-9].json"))
            number = max((int(path.stem[-3:]) for path in previous), default=0) + 1
            write_once(SESSION / f"finalization_failure{number:03d}.json",
                       {"error": repr(exc), "traceback": traceback.format_exc(),
                        "arguments": sys.argv[1:], "archive_exists": ARCHIVE.exists(),
                        "final_receipt_exists": FINAL.exists()})
            raise
    elif FINAL.exists():
        final = final_check()
        output = {"status": "ALREADY_INTEGRATED_VERIFIED", "final_integrity_sha256": sha(FINAL),
                  "registry_manuscript_drafts": final["registry_manuscript_drafts"],
                  "registry_manuscript_outputs": final["registry_manuscript_outputs"]}
    else:
        plan = ready_plan()
        output = {"status": "READY_FOR_DOCUMENTARY_INTEGRATION",
                  "verification_sha256": sha(CERTIFICATE),
                  "registry_before_sha256": plan["context"]["base"]["registry_before_sha256"],
                  "planned_registry_after_sha256": plan["planned_registry_after_sha256"],
                  "planned_readme_sha256": plan["planned_readme_sha256"],
                  "documents_after_sha256": {name: record["after_sha256"]
                                             for name, record in plan["document_chain"].items()},
                  "historical_degree_six_readme_unchanged": True,
                  "external_publication": False}
    print(json.dumps(output, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Finalize the installed local 0.19 manuscript after the root decision.

No rendering, mathematical change, publication or goal update is performed.
Every gate runs before mutation. Existing finalization files cause refusal.
The script and its preparation note must already be frozen by verification.json.
"""
import argparse
import copy
import hashlib
import json
import os
from pathlib import Path

from common import (BASELINE, BASELINE_SHA256, MANUSCRIPT_STATUS, PDF,
                    REGISTRY_SHA256, REPORT, REPORT_SHA256, REPO, SESSION,
                    TARGET, file, hashes, preservation, read, relative, sha,
                    source_check, write)

CERTIFICATE = SESSION / "verification.json"
REGISTRY_BEFORE = SESSION / "registry_before.json"
REGISTRY = REPO / "reports/claims.json"
PREPARATION_NOTE = SESSION / "notes/integration_sol.md"
ARCHIVE = SESSION / "finalization_baseline"
INTEGRATION = SESSION / "finalization.json"
SESSION_NOTE = SESSION / "notes/session_finalization.md"
FINAL = SESSION / "final_integrity.json"
DOCUMENTS = ("README.md", "STATE.md", "RESEARCH_QUESTION.md",
             "formal/degree_six/README.md", "manuscripts/degree_six/README.md")
EXPECTED_NEW_IDENTIFIERS = 23
FINAL_STATUS = "PASS_MANUSCRIPT_V0_19_ROBUSTNESS_D6_SYNC_FINALIZATION"
DECISION_STATUS = "ROOT_ACCEPTED_MANUSCRIPT_019_FINALIZATION"


def digest_bytes(data):
    return hashlib.sha256(data).hexdigest()


def check_visual_reviews(certificate):
    """Recheck the physical review receipts already bound by installation."""
    expected = {relative(SESSION / (role + "_visual_review.json"))
                for role in ("root", "luna")}
    assert set(certificate["visual_reviews_sha256"]) == expected
    hashes(certificate["visual_reviews_sha256"])
    for role in ("root", "luna"):
        review = read(SESSION / (role + "_visual_review.json"))
        assert review["status"] == f"PASS_MANUSCRIPT_019_{role.upper()}_VISUAL_REVIEW"
        assert role in review["reviewer"].lower() and review["root_accepted"] is True
        assert review["blocking_findings"] == []
        if role == "luna":
            assert review["independent"] is True
        assert review["source_sha256"] == certificate["source_sha256"]
        assert review["pdf_sha256"] == certificate["pdf_sha256"]
        note = file(review["review_note"])
        assert sha(note) == review["review_note_sha256"] and note.read_text().strip()
        visual_path = file(review["visual_preflight"])
        assert sha(visual_path) == review["visual_preflight_sha256"]
        visual = read(visual_path)
        assert visual["source_sha256"] == certificate["source_sha256"]
        assert visual["pdf_sha256"] == certificate["pdf_sha256"]
        assert visual["candidate_check_sha256"] == review["candidate_check_sha256"]
        hashes(visual["review_images_sha256"])
        assert set(review["reviewed_pages"]) <= set(visual["selected_pages"])
        assert set(certificate["required_review_pages"]) <= set(review["reviewed_pages"])


def check_editorial(certificate):
    manifest_path = file(certificate["claude_editorial_manifest"])
    assert sha(manifest_path) == certificate["claude_editorial_manifest_sha256"]
    advice = read(manifest_path)
    assert advice["consultation_status"] == "TERMINAL_OK"
    hashes(advice["files_sha256"])
    run_path = file(advice["terminal_run"])
    assert sha(run_path) == advice["terminal_run_sha256"]
    run = read(run_path)
    assert run["status"] == "TERMINAL_OK" and run["returncode"] == 0
    assert run["timed_out"] is False and run["interrupted"] is False
    assert run["tools_enabled"] is False and run["automatic_relaunch"] is False
    assert run["timeout_seconds"] == 2700 and run["max_output_tokens_per_turn"] == 128000
    assert run["max_agentic_turns"] == run["num_turns"] == 1
    assert run["argv"][run["argv"].index("--model") + 1] == "claude-opus-5-5"
    assert run["argv"][run["argv"].index("--effort") + 1] == "high"
    assert run["argv"][run["argv"].index("--tools") + 1] == ""
    assert round(run["elapsed_seconds"], 2) == 447.94
    assert run["usage"]["output_tokens"] == 55595
    assert run["usage"]["output_tokens_details"]["thinking_tokens"] == 38817
    assert sha(file(advice["editorial_response"])) == advice["editorial_response_sha256"]
    assert sha(file(advice["accepted_root_review"])) == advice["accepted_root_review_sha256"]
    assert file(advice["accepted_root_review"]).read_text().strip()
    return advice, run


def evidence(decision_path):
    base, mathematical, previous = preservation(check_documents=False, check_registry=False)
    assert sha(BASELINE) == BASELINE_SHA256
    assert sha(REGISTRY_BEFORE) == REGISTRY_SHA256
    certificate = read(CERTIFICATE)
    assert certificate["status"] == MANUSCRIPT_STATUS and certificate["installed"] is True
    assert certificate["version"] == "0.19-local"
    assert certificate["baseline_sha256"] == BASELINE_SHA256
    assert certificate["lean_validation"] == relative(REPORT)
    assert certificate["lean_validation_sha256"] == REPORT_SHA256
    assert certificate["lean_modules"] == 489 and certificate["lean_audited_declarations"] == 3144
    assert type(certificate["pages"]) is int and certificate["pages"] >= 43
    assert certificate["source_sha256"] == sha(TARGET)
    assert certificate["pdf_sha256"] == sha(PDF)
    assert certificate["new_mathematical_claims_authorized"] is False
    assert certificate["new_formalization_performed"] is False
    assert certificate["novelty_established"] is False and certificate["goal_complete"] is False
    assert certificate["external_publication"] is False
    assert certificate["source_and_pdf_snapshots_stable"] is True
    assert certificate["new_overfull_warnings"] == []
    assert certificate["unresolved_references"] is False and certificate["missing_characters"] is False
    source = source_check(TARGET)
    assert source["source_sha256"] == certificate["source_sha256"]
    assert source["audited_lean_identifiers"] == certificate["audited_lean_identifiers"]
    assert source["new_lean_identifiers"] == certificate["new_lean_identifiers_checked_against_actual_G044_audit"]
    assert len(source["new_lean_identifiers"]) == EXPECTED_NEW_IDENTIFIERS
    assert len(source["audited_lean_identifiers"]) == 196 + EXPECTED_NEW_IDENTIFIERS
    for key, expected in (("mathematical_statements", 18), ("proofs", 17),
                          ("preserved_original_statements", 14), ("preserved_original_proofs", 13),
                          ("restated_compiled_statements", 4), ("restated_compiled_proofs", 4)):
        assert certificate[key] == source[key] == expected
    assert source["bibliographic_entries"] == 15
    for key in ("all_14_mathematical_statements_and_13_proofs_preserved",
                "all_15_bibliographic_entries_preserved", "all_196_previous_lean_identifiers_preserved"):
        assert certificate[key] is True
    assert certificate["frozen_previous_manuscript_artifacts_sha256"] == base["all_existing_manuscript_files_sha256"]
    assert certificate["frozen_previous_verification_artifacts_sha256"] == base["prior_manuscript_artifacts_sha256"]
    hashes(certificate["artifacts_sha256"])
    for path in (Path(__file__).resolve(), PREPARATION_NOTE, BASELINE, REGISTRY_BEFORE, TARGET, PDF):
        assert certificate["artifacts_sha256"][relative(path)] == sha(path), (path, "Not frozen at installation")
    check_visual_reviews(certificate)
    advice, run = check_editorial(certificate)
    decision = read(decision_path)
    assert decision["status"] == DECISION_STATUS and decision["allow_finalization"] is True
    assert decision["verification"] == relative(CERTIFICATE)
    assert decision["verification_sha256"] == sha(CERTIFICATE)
    assert decision["baseline_sha256"] == BASELINE_SHA256
    assert decision["registry_before_sha256"] == REGISTRY_SHA256
    assert decision["finalizer_sha256"] == sha(Path(__file__).resolve())
    assert decision["source_sha256"] == certificate["source_sha256"]
    assert decision["pdf_sha256"] == certificate["pdf_sha256"]
    assert decision["new_mathematical_claims_authorized"] is False
    assert decision["external_publication"] is False
    hashes(decision["reviews_sha256"])
    assert all(decision["reviews_sha256"].get(path) == value
               for path, value in certificate["visual_reviews_sha256"].items())
    return base, mathematical, previous, certificate, source, advice, run, decision


def registry_plan(certificate):
    assert sha(REGISTRY) == REGISTRY_SHA256, "The registry must equal the frozen before-state"
    before = read(REGISTRY_BEFORE)
    assert len(before["claims"]) == 262 and len(before["formal_verifications"]) == 46
    assert len(before["manuscript_drafts"]) == 18 and len(before["manuscript_outputs"]) == 17
    assert not any(item["version"] == "0.19-local" for item in before["manuscript_drafts"])
    assert not any(item["version"] == "0.19-local" for item in before["manuscript_outputs"])
    draft, output = certificate["registry_draft"], certificate["registry_output"]
    assert set(draft) == {"date", "version", "source", "source_sha256", "status"}
    assert set(output) == {"date", "version", "pages", "path", "sha256", "verification", "status"}
    assert draft["version"] == output["version"] == "0.19-local"
    assert draft["date"] == output["date"] == "2026-10-14"
    assert draft["source"] == relative(TARGET) and draft["source_sha256"] == sha(TARGET)
    assert output["path"] == relative(PDF) and output["sha256"] == sha(PDF)
    assert output["verification"] == relative(CERTIFICATE) and output["pages"] == certificate["pages"]
    after = copy.deepcopy(before)
    after["manuscript_drafts"].append(copy.deepcopy(draft))
    after["manuscript_outputs"].append(copy.deepcopy(output))
    assert set(before) == set(after)
    for key in set(before) - {"manuscript_drafts", "manuscript_outputs"}:
        assert before[key] == after[key], key
    assert after["manuscript_drafts"][:-1] == before["manuscript_drafts"]
    assert after["manuscript_outputs"][:-1] == before["manuscript_outputs"]
    assert len(after["claims"]) == 262 and len(after["formal_verifications"]) == 46
    assert len(after["manuscript_drafts"]) == 19 and len(after["manuscript_outputs"]) == 18
    return (json.dumps(after, ensure_ascii=False, indent=2) + "\n").encode()


def milestone(path, certificate, source):
    link = lambda target: os.path.relpath(target, path.parent)
    return f'''## Manuscrit 0.19-local — robustesse et raccord D6, 14 octobre 2026

[Source 0.19]({link(TARGET)}) et [PDF WSL]({link(PDF)}), {certificate['pages']} pages, synchronisent G042–G044 : budgets k≤m, approximation rationnelle exactement normalisée, tables contingentes et graines privées mesurables, puis constante D6 sur les seules classes compatibles. Le [certificat du manuscrit]({link(CERTIFICATE)}) lie le rendu et les revues visuelles root/Luna à leurs empreintes. La frontière scientifique reste G044 : 489 modules, 3144 déclarations auditées, 262 affirmations et 46 jalons formels.

Les 14 énoncés, 13 preuves, 15 références et 196 identifiants Lean antérieurs sont préservés littéralement. Quatre énoncés et quatre preuves reformulent des résultats déjà compilés ; {len(source['new_lean_identifiers'])} identifiants supplémentaires portent l’index à {len(source['audited_lean_identifiers'])}. L’archive 0.18 et ses certificats restent intacts. Aucun nouveau résultat de recherche, audit primaire, priorité établie ou publication n’est ajouté.

Le contrat original FCL-073/075 reste établi dans sa portée fixée. L’identité exacte des témoins IG.1/IG.2, les mémoires privées mises à jour, la mesure complète Ω×paths, les variantes spectrales T=0/1 et autres interfaces, FCL-071 historique, NP53.3–6, hauteur, Presburger, corps minimal et exigences pondérées restent séparément ouverts. La nouveauté et la priorité ne sont pas établies. Tout demeure local, sans commit ni push.
'''


def document_plan(base, certificate, source):
    assert set(base["state_documents_sha256"]) == set(DOCUMENTS)
    hashes(base["state_documents_sha256"])
    result, chain = {}, {}
    for name in DOCUMENTS:
        path = REPO / name
        old = path.read_bytes()
        text = old.decode()
        assert text.startswith("# ") and "\n" in text
        assert "## Manuscrit 0.19-local —" not in text
        cut = text.index("\n") + 1
        addition = "\n" + milestone(path, certificate, source) + "\n"
        new = (text[:cut] + addition + text[cut:]).encode()
        assert new.decode()[:cut] + new.decode()[cut + len(addition):] == text
        result[path] = (old, new)
        chain[name] = {"before_sha256": digest_bytes(old), "after_sha256": digest_bytes(new),
                       "history_preserved_verbatim": True,
                       "latest_links_added_in_new_milestone": True}
    return result, chain


def replace_bytes(path, data):
    temporary = path.with_name(path.name + ".manuscript_019_pending")
    assert not temporary.exists(), temporary
    with temporary.open("xb") as stream:
        stream.write(data)
    os.replace(temporary, path)


def finalization_note(certificate, source, run):
    return f'''# Session — finalisation documentaire du manuscrit 0.19-local

14 octobre 2026. La source et le PDF sont physiquement installés et liés au certificat `{relative(CERTIFICATE)}` (SHA-256 `{sha(CERTIFICATE)}`). Le PDF compte {certificate['pages']} pages selon ce certificat. Source : `{certificate['source_sha256']}` ; PDF : `{certificate['pdf_sha256']}`. Les revues visuelles root/Luna et la décision du parent ont été contrôlées avant toute mutation du registre ou des documents.

Le registre reçoit seulement `verification.registry_draft` et `verification.registry_output` en fin de leurs listes. Les 262 affirmations, les 46 jalons formels et tous les autres champs restent égaux au snapshot précédent. Les cinq documents ont été copiés physiquement dans `finalization_baseline/` avant insertion d’un nouveau jalon ; leur corps historique et les liens historiques 0.18 sont inchangés. Les nouveaux liens en tête désignent 0.19.

Les 14 énoncés, 13 preuves, 15 références et 196 identifiants antérieurs restent littéraux. Quatre énoncés et quatre preuves de résultats déjà compilés sont reformulés ; {len(source['new_lean_identifiers'])} identifiants nouveaux complètent l’index, soit {len(source['audited_lean_identifiers'])} au total. Les signatures Lean réelles et les parties protégées de la source sont revérifiées. Le rendu n’est pas relancé. La frontière G044 reste 489 modules et 3144 déclarations auditées ; aucune formalisation ni avancée scientifique nouvelle n’est effectuée.

La consultation éditoriale archivée est `TERMINAL_OK` : Claude Opus 5.5 High via CLI WSL, outils désactivés, un tour, plafond 128000 tokens, délai 2700 secondes, durée {run['elapsed_seconds']:.2f} s. Usage réel : {run['usage']['output_tokens']:,} tokens de sortie dont {run['usage']['output_tokens_details']['thinking_tokens']:,} de réflexion. L’avis et sa revue parentale ne remplacent ni preuve Lean ni audit primaire.

Le périmètre original FCL-073/075 reste établi. D/P et les profils construits ne sont pas identifiés aux témoins historiques précis IG.1/IG.2 ; aucune période minimale, égalité de constantes pour les classes incompatibles ou limite unique sans classe n’est annoncée. Les mémoires privées mises à jour, la mesure complète Ω×paths, T=0/1 spectral, autres interfaces, FCL-071 historique, NP53.3–6, hauteur, Presburger, corps minimal et exigences pondérées restent ouverts dans le laboratoire. Priorité et nouveauté non établies.

G044, ses auxiliaires, ses objets/journaux gelés et les anciens manuscrits sont contrôlés physiquement via `common.preservation(False, False)` avant et après l’intégration. Toutes les pièces du certificat 0.19, y compris ce script figé avant installation, restent vérifiées par empreinte. Aucun ancien contrôle strict de registre/documents, nouveau rendu, commit, push, publication ou contact n’est lancé. L’installation du manuscrit ne déclare pas le goal complet et ne modifie aucun goal partagé.
'''


def finalize(decision_path):
    for path in (ARCHIVE, INTEGRATION, SESSION_NOTE, FINAL):
        assert not path.exists(), (path, "Refuse a duplicate or incomplete previous finalization")
    base, mathematical, previous, certificate, source, advice, run, decision = evidence(decision_path)
    certificate_sha = sha(CERTIFICATE)
    decision_sha = sha(decision_path)
    registry_data = registry_plan(certificate)
    documents, chain = document_plan(base, certificate, source)
    before_registry = REGISTRY.read_bytes()
    staged = {REGISTRY: registry_data, **{path: values[1] for path, values in documents.items()}}
    for path in staged:
        assert not path.with_name(path.name + ".manuscript_019_pending").exists()
    # Every original byte is archived before the first authorized overwrite.
    for path, (old, _new) in documents.items():
        backup = ARCHIVE / path.relative_to(REPO)
        backup.parent.mkdir(parents=True, exist_ok=True)
        backup.write_bytes(old)
        assert sha(backup) == base["state_documents_sha256"][relative(path)]
    backup_registry = ARCHIVE / "reports/claims.json"
    backup_registry.parent.mkdir(parents=True, exist_ok=True)
    backup_registry.write_bytes(before_registry)
    assert sha(backup_registry) == REGISTRY_SHA256
    for path, data in staged.items():
        replace_bytes(path, data)
    write(INTEGRATION, {"status": "PASS_MANUSCRIPT_019_DOCUMENTARY_INTEGRATION",
        "verification_sha256": certificate_sha, "root_decision": relative(decision_path),
        "root_decision_sha256": decision_sha, "registry_before_sha256": REGISTRY_SHA256,
        "registry_after_sha256": sha(REGISTRY), "documents": chain,
        "registry_append_only": ["manuscript_drafts", "manuscript_outputs"],
        "claims_preserved": 262, "formal_verifications_preserved": 46,
        "goal_status_update_performed": False, "external_publication": False})
    SESSION_NOTE.parent.mkdir(parents=True, exist_ok=True)
    SESSION_NOTE.write_text(finalization_note(certificate, source, run))
    # Check G044 and every older manuscript physically, without its obsolete
    # strict comparison to the registry/state documents before this release.
    preservation(check_documents=False, check_registry=False)
    assert sha(CERTIFICATE) == certificate_sha and sha(decision_path) == decision_sha
    hashes(decision["reviews_sha256"])
    hashes(certificate["artifacts_sha256"])
    assert sha(TARGET) == certificate["source_sha256"] and sha(PDF) == certificate["pdf_sha256"]
    updated = read(REGISTRY)
    original = read(REGISTRY_BEFORE)
    for key in set(original) - {"manuscript_drafts", "manuscript_outputs"}:
        assert updated[key] == original[key]
    assert updated["manuscript_drafts"] == original["manuscript_drafts"] + [certificate["registry_draft"]]
    assert updated["manuscript_outputs"] == original["manuscript_outputs"] + [certificate["registry_output"]]
    after_documents = {name: sha(REPO / name) for name in DOCUMENTS}
    assert all(after_documents[name] == chain[name]["after_sha256"] for name in DOCUMENTS)
    backups = {relative(path): sha(path) for path in ARCHIVE.rglob("*") if path.is_file()}
    post_paths = [path for path in SESSION.rglob("*") if path.is_file()
                  and path != FINAL and path.suffix != ".pyc" and "__pycache__" not in path.parts]
    post = {relative(path): sha(path) for path in post_paths}
    post[relative(decision_path)] = sha(decision_path)
    hashes(post)
    result = {"status": FINAL_STATUS, "date": "2026-10-14", "version": "0.19-local",
        "installed": True, "verification": relative(CERTIFICATE), "verification_sha256": certificate_sha,
        "baseline_sha256": BASELINE_SHA256, "registry_before_sha256": REGISTRY_SHA256,
        "registry_after_sha256": sha(REGISTRY), "registry_claims": 262,
        "registry_formal_verifications": 46, "registry_manuscript_drafts": 19,
        "registry_manuscript_outputs": 18, "registry_append_only": True,
        "root_decision": relative(decision_path), "root_decision_sha256": decision_sha,
        "reviews_sha256": decision["reviews_sha256"], "state_documents_sha256": after_documents,
        "integration_baseline_sha256": backups,
        "session_notes": relative(SESSION_NOTE), "session_notes_sha256": sha(SESSION_NOTE),
        "source": relative(TARGET), "source_sha256": sha(TARGET), "pdf": relative(PDF),
        "pdf_sha256": sha(PDF), "pages": certificate["pages"],
        "audited_lean_identifiers": source["audited_lean_identifiers"],
        "new_lean_identifiers": source["new_lean_identifiers"],
        "preserved_original_statements": 14, "preserved_original_proofs": 13,
        "bibliographic_entries": 15, "preserved_lean_identifiers": 196,
        "restated_compiled_statements": 4, "restated_compiled_proofs": 4,
        "mathematical_statements": 18, "proofs": 17,
        "math_validation_sha256": REPORT_SHA256, "compiled_modules": 489,
        "audited_declarations": 3144, "g044_and_old_manuscripts_physically_preserved": True,
        "preservation_check_documents": False, "preservation_check_registry": False,
        "frozen_installed_artifacts_sha256": certificate["artifacts_sha256"],
        "post_validation_artifacts_sha256": post,
        "new_mathematical_claims_authorized": False, "new_formalization_performed": False,
        "new_render_performed": False, "goal_status_update_performed": False,
        "goal_complete": False, "full_lab_solved": False, "novelty_established": False,
        "priority_established": False, "external_publication": False,
        "base_commit": base["base_commit"]}
    write(FINAL, result)
    assert read(FINAL) == result
    print(json.dumps({"status": FINAL_STATUS, "final_integrity": relative(FINAL),
                      "final_integrity_sha256": sha(FINAL), "pages": certificate["pages"],
                      "audited_lean_identifiers": len(source["audited_lean_identifiers"]),
                      "goal_status_update_performed": False}, ensure_ascii=False), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root-decision", required=True,
                        help="Repository-relative completed root finalization decision JSON")
    args = parser.parse_args()
    finalize(file(args.root_decision))


if __name__ == "__main__":
    main()

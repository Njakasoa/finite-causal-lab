#!/usr/bin/env python3
"""Prepare manuscript 0.18 after explicit root release and accepted G041.

Draft checks neither prepare a final source nor render a PDF. Every entry
point has a main guard; importing this module performs no filesystem writes.
"""
from collections import Counter
from pathlib import Path
import argparse
import hashlib
import json
import re
import traceback

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
OLD = REPO / "manuscripts/degree_six/main_v0_17.tex"
DRAFT = OLD.with_name("main_v0_18_draft.tex")
TARGET = OLD.with_name("main_v0_18.tex")
FROZEN = SESSION / "frozen_baseline.json"
FROZEN_SHA256 = "4500e5d211e1a99b424a9cc94a6a8f86285e5bd328e156e313c674e3ce248823"
OLD_VERIFICATION = REPO / "experiments/manuscript_general_class_positivity_sync_20261014/verification.json"
G040 = REPO / "experiments/lean_global_20261012/validation_040/verification.json"
KEY = "validation_041"
REPORT = REPO / "experiments/lean_global_20261012" / KEY / "verification.json"
RELEASE = SESSION / "root_release.json"
DRAFT_PREFLIGHT = SESSION / "draft_preflight.json"
PIPELINE_CHECKS = SESSION / "pipeline_checks.json"
INVENTORY = REPO / "experiments/lean_general_causal_horizon_20261014/final_inventory_acceptance.json"
INVENTORY_SHA256 = "66c13fef197b453bf713b2498590f03c4b4b041a6bb11a59cc5e82591b50a7c6"
MANUSCRIPT_STATUS = "PASS_WSL_MANUSCRIPT_V0_18_GENERAL_CAUSAL_HORIZON_SYNC"
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
NEW_DECLARATIONS = (
    ("DegreeSix.GeneralCausal.exists_calendar_normal_form", "GeneralCausalNormalForm"),
    ("DegreeSix.GeneralCausal.tensor_mass_n_iff_calendar", "GeneralCausalCalendarRealization"),
    ("DegreeSix.GeneralCausal.calendar_spectral_bound", "GeneralCausalCalendarSpectralBound"),
    ("DegreeSix.GeneralCausal.positive_tensor_maximizer_positive", "GeneralCausalCalendarSpectralAttainment"),
    ("DegreeSix.GeneralCausal.calendar_spectral_attainment", "GeneralCausalCalendarSpectralAttainment"),
    ("DegreeSix.GeneralCausal.integer_minimum_calendar_attainment", "GeneralCausalCalendarSpectralOptimality"),
    ("DegreeSix.GeneralCausal.controlled_transcript_domination", "GeneralCausalControlledCalendar"),
    ("DegreeSix.GeneralCausal.controlled_calendar_error_le", "GeneralCausalControlledCalendar"),
    ("DegreeSix.GeneralCausal.preparation_error_le_worst", "GeneralCausalOperationalContract"),
    ("DegreeSix.GeneralCausal.exists_machine_spectral_worst", "GeneralCausalOperationalMinimax"),
    ("DegreeSix.GeneralCausal.minimax_spectral_formula", "GeneralCausalOperationalMinimax"),
    ("DegreeSix.GeneralCausal.minimax_attained", "GeneralCausalOperationalMinimax"),
    ("DegreeSix.GeneralCausal.preparation_worst_case_eq_point", "GeneralCausalPreparationMinimax"),
    ("DegreeSix.GeneralCausal.preparation_minimax_spectral_formula", "GeneralCausalPreparationMinimax"),
    ("DegreeSix.GeneralCausal.preparation_minimax_attained", "GeneralCausalPreparationMinimax"),
    ("DegreeSix.GeneralCausal.modular_minimax_spectral_formula", "GeneralCausalModularContract"),
    ("DegreeSix.GeneralCausal.modular_success_spectral_formula", "GeneralCausalModularContract"),
    ("DegreeSix.GeneralCausal.modular_minimax_uniform_attainment", "GeneralCausalModularContract"),
    ("DegreeSix.GeneralCausal.gh_modular_global_class_asymptotics", "GeneralCausalClassLimits"),
    ("DegreeSix.GeneralCausal.modular_eventual_inverse_power_deficit_bounds", "GeneralCausalAsymptoticBounds"),
    ("DegreeSix.GeneralCausal.d6_minimax_identification", "GeneralCausalD6Bridge"),
    ("DegreeSix.GeneralTensor.d6_integer_minimum_identification", "GeneralTensorD6Identification"),
    ("DegreeSix.GeneralTensor.d6_relaxed_minimum_identification", "GeneralTensorD6Identification"),
    ("DegreeSix.GeneralTensor.d6_relaxed_minimum_eq_scalar_reference", "GeneralTensorD6Identification"),
)
NEW_NAMES = tuple(name for name, _ in NEW_DECLARATIONS)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def relative(path):
    return str(path.relative_to(REPO))


def release_identity(release=None):
    """Stable mathematical pins; staged action flags may later be opened."""
    release = read(RELEASE) if release is None else release
    fields = ("status", "accepted_global_validation", "lean_validation",
              "lean_validation_sha256", "expected_lean_validation_status",
              "reviewed_draft_sha256", "reviewed_draft_preflight_sha256")
    return {field: release[field] for field in fields}


def replace_once(source, old, new):
    assert source.count(old) == 1, (old[:100], source.count(old))
    return source.replace(old, new, 1)


def protected_parts(source):
    pieces = re.findall(
        r"\\begin\{(theorem|proposition|lemma|corollary|proof)\}(.*?)\\end\{\1\}", source, re.S)
    counts = Counter(kind for kind, _ in pieces)
    assert sum(counts[k] for k in ("theorem", "proposition", "lemma", "corollary")) == 14
    assert counts["proof"] == 13
    bibliography = source.split(r"\begin{thebibliography}", 1)[1]
    assert bibliography.count(r"\bibitem{") == 15
    return pieces, bibliography


def frozen_baseline():
    assert sha(FROZEN) == FROZEN_SHA256
    base = read(FROZEN)
    assert sha(OLD) == base["source_sha256"]
    assert sha(OLD.with_suffix(".pdf")) == base["pdf_sha256"]
    assert sha(OLD_VERIFICATION) == base["previous_manuscript_verification_sha256"]
    assert sha(G040) == base["previous_lean_validation_sha256"]
    assert sha(REPO / base["parent_baseline"]) == base["parent_baseline_sha256"]
    prior, previous = read(OLD_VERIFICATION), read(G040)
    assert prior["status"] == "PASS_WSL_MANUSCRIPT_V0_17_GENERAL_CLASS_POSITIVITY_SYNC"
    assert prior["version"] == "0.17-local"
    assert prior["lean_validation"] == relative(G040)
    assert prior["lean_validation_sha256"] == sha(G040)
    assert len(previous["builds"]) == prior["lean_modules"] == 446
    assert len(previous["axiom_audit"]) == prior["lean_audited_declarations"] == 2830
    assert prior["audited_lean_identifiers"] == base["previous_lean_identifiers"]
    assert len(set(base["previous_lean_identifiers"])) == 172
    manuscripts = dict(base["preserved_manuscript_artifacts"])
    artifacts = dict(base["preserved_manuscript_verification_artifacts"])
    assert len(manuscripts) == 32 and len(artifacts) == 254
    for mapping in (manuscripts, artifacts):
        for path, digest in mapping.items():
            assert sha(REPO / path) == digest, path
    assert protected_parts(DRAFT.read_text()) == protected_parts(OLD.read_text())
    return previous, prior, manuscripts, artifacts


def local_declarations():
    """Check source/compile evidence, without calling it a global axiom audit."""
    assert sha(INVENTORY) == INVENTORY_SHA256
    inventory = read(INVENTORY)
    attempts = REPO / "experiments/lean_general_causal_horizon_20261014"
    candidates = []
    for path in attempts.glob("*_attempt_*.json"):
        info = read(path)
        if "module" in info and "source_snapshot" in info:
            candidates.append((path.stat().st_mtime_ns, path, info))
    result = {}
    for name, suffix in NEW_DECLARATIONS:
        module = "DegreeSix." + suffix
        source = REPO / "formal/degree_six/DegreeSix" / (suffix + ".lean")
        theorem = name.rsplit(".", 1)[1]
        assert re.search(r"^theorem " + re.escape(theorem) + r"(?:\s|\{)", source.read_text(), re.M), name
        matching = [entry for entry in candidates if entry[2]["module"] == module]
        assert matching, module
        _, path, info = max(matching)
        assert info["returncode"] == 0 and info["source_unchanged_during_compilation"] is True, module
        assert info["log_sha256"] == hashlib.sha256(b"").hexdigest(), module
        assert sha(source) == info["source_sha256"] == sha(REPO / info["source_snapshot"]), module
        assert inventory["sources_sha256"][relative(source)] == sha(source), module
        assert info["timeout_seconds"] == 540 and info["lean_threads"] == 2, module
        assert (REPO / "formal/degree_six/.lake/build/lib/lean" / (module.replace(".", "/") + ".olean")).is_file()
        result[name] = {"module": module, "source": relative(source), "source_sha256": sha(source),
                        "compilation": relative(path), "compilation_sha256": sha(path)}
    return result


def audit_render(source, previous, report=None):
    assert protected_parts(source) == protected_parts(previous)
    old_names = read(FROZEN)["previous_lean_identifiers"]
    names = re.findall(r"\\path\{(DegreeSix\.[^}]+)\}", source)
    assert len(names) == len(set(names)) == 172 + len(NEW_NAMES)
    assert [name for name in names if name in set(old_names)] == old_names
    assert [name for name in names if name not in set(old_names)] == list(NEW_NAMES)
    labels = re.findall(r"\\label\{([^}]+)\}", source)
    assert len(labels) == len(set(labels))
    assert set(re.findall(r"\\(?:eqref|ref)\{([^}]+)\}", source)) <= set(labels)
    assert "\ufffd" not in source and "\t" not in source
    assert r"\\path{" not in source and r"\\Q" not in source
    if report is not None:
        assert set(names) <= set(report["axiom_audit"])
        assert all(set(report["axiom_audit"][name]) <= ALLOWED_AXIOMS for name in names)
    return names


def accepted_report(previous, action="allow_final_preparation"):
    release = read(RELEASE)
    assert release["status"] == "ROOT_RELEASE_G041", "Explicit root release of G041 is required"
    assert release["accepted_global_validation"] is True and release[action] is True, action
    assert release["lean_validation"] == relative(REPORT) and REPORT.is_file()
    assert release["lean_validation_sha256"] == sha(REPORT)
    assert release["reviewed_draft_sha256"] == sha(DRAFT)
    assert release["reviewed_draft_preflight_sha256"] == sha(DRAFT_PREFLIGHT)
    preflight = read(DRAFT_PREFLIGHT)
    assert preflight["status"] == "DRAFT_SOURCE_CHECKED_G041_RELEASE_PENDING"
    assert preflight["draft_sha256"] == sha(DRAFT)
    report = read(REPORT)
    assert sha(INVENTORY) == INVENTORY_SHA256
    inventory = read(INVENTORY)
    expected = release["expected_lean_validation_status"]
    assert isinstance(expected, str) and expected.startswith("PASS_") and report["status"] == expected
    assert report["prior_validation"] == relative(G040)
    assert report["prior_validation_sha256"] == sha(G040)
    assert len(report["builds"]) == inventory["expected_global_modules"] == 470
    assert len(report["axiom_audit"]) == report["audited_declarations"] == inventory["expected_global_audited_declarations"] == 2996
    assert report["new_audited_declarations"] == inventory["public_declarations"] == 166
    assert report["freshly_recompiled_modules"] == inventory["expected_fresh_modules"] == 24
    assert report["new_proof_modules"] == len(inventory["proof_modules"]) == 23
    assert report["preserved_compiled_modules"] == len(previous["builds"]) == 446
    assert len(report["generation"]) == 48
    assert report["dependencies"] == previous["dependencies"]
    assert report["source_preservation"]
    for module, old in previous["builds"].items():
        new = report["builds"][module]
        assert old["returncode"] == new["returncode"] == 0, module
        assert old["olean_sha256"] == new["olean_sha256"], module
        assert old["log_sha256"] == new["log_sha256"], module
    for name, used in previous["axiom_audit"].items():
        assert report["axiom_audit"].get(name) == used, name
    for path, digest in previous["source_sha256"].items():
        assert report["source_sha256"].get(path) == digest, path
    for path in (DRAFT, DRAFT_PREFLIGHT):
        assert report["source_sha256"][relative(path)] == sha(path), relative(path)
    for path, digest in preflight["pipeline_inputs_sha256"].items():
        assert sha(REPO / path) == digest
        assert report["source_sha256"][path] == digest, path
    for flag in ("goal_complete", "novelty_established", "external_publication"):
        assert report[flag] is False, flag
    audit_render(DRAFT.read_text(), OLD.read_text(), report)
    return report


def render(previous, report):
    """Deterministic final text from the root-reviewed draft and accepted G041."""
    assert previous == OLD.read_text() and report is not None
    source = DRAFT.read_text()
    source = replace_once(source,
        "Version de travail locale 0.18-draft --- G041 en préparation",
        "Version de travail locale 0.18-local")
    introduction = next(line for line in source.splitlines() if line.startswith("Cette source 0.18-draft"))
    source = replace_once(source, introduction,
        "Cette version 0.18-local est synchronisée avec le certificat Lean G041 accepté. "
        "Les quatorze énoncés, treize preuves, quinze références et 172 identifiants Lean de la version 0.17 "
        "sont conservés littéralement. La nouvelle section identifie le véritable minimax causal à horizon "
        "fini et son atteinte par une même machine pour toutes les préparations et politiques adaptatives "
        "randomisées, sous l'hypothèse explicite d'une action neutre. Les limites et pseudo-inverses G040 "
        "restent acquises dans leurs signatures. Les réserves historiques sont datées de leur certificat. "
        "La consultation Claude est une revue analytique; les preuves retenues ont une compilation Lean "
        "indépendante. Aucun audit d'antériorité supplémentaire, nouveauté ou publication n'est affirmé.")
    old_certificate = next(line for line in source.splitlines()
                           if line.startswith("Le certificat accepté le plus récent est G040:"))
    certificate = (f"Le certificat accepté le plus récent est G041: il couvre ${len(report['builds'])}$ modules "
        f"et ${report['audited_declarations']}$ déclarations auditées, dont "
        f"${report['new_audited_declarations']}$ nouvelles depuis G040. Les $446$ modules de G040 "
        f"sont conservés avec leurs objets et journaux; ${report['freshly_recompiled_modules']}$ modules "
        "ont été fraîchement recompilés. Les anciennes lignes du tableau gardent leur provenance. "
        "Les compteurs ne prétendent pas que tous les anciens modules ont été recompilés. "
        "Les empreintes, versions épinglées et axiomes de chaque déclaration figurent dans le certificat.")
    source = replace_once(source, old_certificate, certificate)
    source = replace_once(source, "Pont causal à horizon fini : compilation locale", "Pont causal à horizon fini (G041)")
    source = replace_once(source, "Les signatures nouvelles ci-dessous ont une compilation locale réussie; leur audit global G041 et l'acceptation root restent en attente.",
        "Les signatures nouvelles ci-dessous sont compilées et auditées dans le certificat G041 accepté.")
    source = replace_once(source, "Compilation locale; G041 en attente.", "G041 accepté.")
    source = replace_once(source, "La revue analytique et les compilations locales ne remplacent pas le certificat global G041; le présent brouillon n'annonce ni son acceptation, ni un PDF final certifié.",
        "La revue analytique demeure distincte des preuves compilées; leur audit global est fourni par G041. Le rendu PDF local a ses propres vérifications et revues visuelles.")
    assert "0.18-draft" not in source and "G041 en attente" not in source
    audit_render(source, previous, report)
    return source


def next_folder(prefix):
    ids = [int(path.name[len(prefix):]) for path in SESSION.glob(prefix + "[0-9][0-9][0-9]")]
    folder = SESSION / f"{prefix}{max(ids, default=0)+1:03d}"
    folder.mkdir()
    return folder


def draft_check():
    _, _, manuscripts, artifacts = frozen_baseline()
    names = audit_render(DRAFT.read_text(), OLD.read_text())
    evidence = local_declarations()
    checks = read(PIPELINE_CHECKS)
    assert checks["status"] == "PASS_DRAFT_PIPELINE_SYNTAX_AND_CLOSED_GATES"
    assert checks["imports_and_rejected_gates_changed_files"] is False
    for flag in ("final_source_prepared", "rendered", "installed"):
        assert checks[flag] is False, flag
    for path, digest in checks["scripts_sha256"].items():
        assert sha(REPO / path) == digest, path
    inputs = [path for path in SESSION.iterdir() if path.suffix in (".py", ".md")]
    inputs.append(FROZEN)
    inputs.append(INVENTORY)
    inputs.append(PIPELINE_CHECKS)
    return {"status": "DRAFT_SOURCE_CHECKED_G041_RELEASE_PENDING", "draft": relative(DRAFT),
        "draft_sha256": sha(DRAFT), "mathematical_statements": 14, "proofs": 13,
        "bibliographic_entries": 15, "old_lean_names": 172, "lean_names": len(names),
        "frozen_manuscripts": len(manuscripts), "frozen_verification_artifacts": len(artifacts),
        "new_declarations_local_compilation_evidence": evidence,
        "pipeline_inputs_sha256": {relative(path): sha(path) for path in sorted(inputs)},
        "accepted_G041_audit_checked": False, "final_source_prepared": False,
        "rendered": False, "installed": False, "novelty_established": False,
        "external_publication": False}


def prepare_final():
    previous, _, manuscripts, artifacts = frozen_baseline()
    report = accepted_report(previous)
    source = render(OLD.read_text(), report)
    names = audit_render(source, OLD.read_text(), report)
    assert not (SESSION / "verification.json").exists()
    if TARGET.exists() and TARGET.read_text() != source:
        assert not TARGET.with_suffix(".pdf").exists(), "An installed version is immutable"
        archived = sorted(SESSION.glob("prepare_attempt[0-9][0-9][0-9]"))
        assert archived, "Do not overwrite an unowned final source"
        assert sha(TARGET) == read(archived[-1] / "preparation.json")["source_sha256"]
        attempts = sorted(SESSION.glob("attempt[0-9][0-9][0-9]"))
        assert not attempts or (attempts[-1] / "compilation.json").is_file(), "A render is still alive"
    folder = next_folder("prepare_attempt")
    snapshot = folder / TARGET.name
    snapshot.write_text(source)
    (folder / RELEASE.name).write_bytes(RELEASE.read_bytes())
    TARGET.write_text(source)
    result = {"status": "CERTIFICATE_SYNCHRONIZED", "source": relative(TARGET),
        "source_sha256": sha(TARGET), "source_snapshot": relative(snapshot),
        "baseline_sha256": sha(OLD), "reviewed_draft_sha256": sha(DRAFT),
        "reviewed_draft_preflight_sha256": sha(DRAFT_PREFLIGHT),
        "lean_validation": relative(REPORT), "lean_validation_sha256": sha(REPORT),
        "root_release_sha256": sha(RELEASE), "lean_names": len(names), "old_lean_names": 172,
        "root_release_identity": release_identity(),
        "mathematical_statements": 14, "proofs": 13, "bibliographic_entries": 15,
        "frozen_previous_manuscript_artifacts": len(manuscripts),
        "frozen_previous_verification_artifacts": len(artifacts),
        "new_identifiers_checked_against_accepted_G041_audit": True}
    write(folder / "preparation.json", result)
    write(SESSION / "final_preflight.json", result)
    (folder / "console.log").write_text(json.dumps(result, ensure_ascii=False) + "\n")
    frozen_baseline()
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("--draft-check", "--record-draft-check", KEY))
    # Keep flag-shaped compatibility with the previous pipeline.
    import sys
    args = parser.parse_args(["--", *sys.argv[1:]])
    if args.operation in ("--draft-check", "--record-draft-check"):
        result = draft_check()
        if args.operation == "--record-draft-check":
            assert read(RELEASE)["allow_final_preparation"] is False, "A released draft is frozen"
            folder = next_folder("draft_attempt")
            (folder / DRAFT.name).write_bytes(DRAFT.read_bytes())
            write(folder / "draft_preflight.json", result)
            write(DRAFT_PREFLIGHT, result)
        print(json.dumps(result, ensure_ascii=False), flush=True)
        return
    try:
        print(json.dumps(prepare_final(), ensure_ascii=False), flush=True)
    except Exception as exc:
        # A rejected gate is not a preparation attempt; only an accepted release
        # can authorize creating a final-preparation failure archive.
        if read(RELEASE).get("allow_final_preparation") is True:
            folder = next_folder("prepare_failure")
            write(folder / "failure.json", {"status": "PREPARATION_FAILED", "error": repr(exc)})
            (folder / "console.log").write_text(traceback.format_exc())
        raise


if __name__ == "__main__":
    main()

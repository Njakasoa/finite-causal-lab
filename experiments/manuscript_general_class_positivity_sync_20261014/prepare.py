#!/usr/bin/env python3
"""Prepare final manuscript 0.17 only after accepted G040 and root release.

--draft-check is read-only and does not prepare a final source or render.
The reviewed draft and its mathematical preflight are immutable G040 inputs.
"""
from collections import Counter
from pathlib import Path
import hashlib
import json
import re
import sys
import traceback

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
OLD = REPO / "manuscripts/degree_six/main_v0_16.tex"
OLD_SHA256 = "f2f665ee400d84f5a6a3a7021d074be49e9880e708138015de713f995451413f"
OLD_PDF = OLD.with_suffix(".pdf")
OLD_PDF_SHA256 = "bd477e7497bc9b7fa7f2f9ce50c2d0c2f73b9b24676781247c479b5a6bbe95a5"
OLD_VERIFICATION = REPO / "experiments/manuscript_general_class_limit_sync_20261014/verification.json"
OLD_VERIFICATION_SHA256 = "4e98b91f6b20094179d1ab9719af3fa3a31d84c2fa3859b8135714466faa0dd1"
G039 = REPO / "experiments/lean_global_20261012/validation_039/verification.json"
G039_SHA256 = "b53e340e5de8395f3386489d53f378786966536cbc05e91ea2f03ab93aaf7ff2"
BASELINE = REPO / "experiments/lean_general_class_positivity_20261014/baseline.json"
BASELINE_SHA256 = "79277acee7b6e0e9bb71becfc2de1e30c27818c570fa39cd78450b2bae801fb6"
DRAFT = REPO / "manuscripts/degree_six/main_v0_17_draft.tex"
DRAFT_SHA256 = "6ee19f1c239f101a921db58f11b6cf9f058745c1aceeed58437f8e1e4c5921be"
DRAFT_PREFLIGHT = REPO / "experiments/lean_general_class_positivity_20261014/manuscript_v0_17_draft_preflight.json"
DRAFT_PREFLIGHT_SHA256 = "9f5f19bbe6889bb0d2e295142cd97476572286d709ccfcf1690defb04ed55eea"
TARGET = OLD.with_name("main_v0_17.tex")
KEY = "validation_040"
REPORT = REPO / "experiments/lean_global_20261012" / KEY / "verification.json"
RELEASE = SESSION / "root_release.json"
EXPECTED_STATUS = "PASS_LEAN_GENERAL_CLASS_POSITIVITY_INVERSE_POWER_AND_KERNEL"
MANUSCRIPT_STATUS = "PASS_WSL_MANUSCRIPT_V0_17_GENERAL_CLASS_POSITIVITY_SYNC"
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
NEW_NAMES = (
    "DegreeSix.GeneralTensor.ig_incidence_zero_iff_support_equalities",
    "DegreeSix.GeneralTensor.ig_profile_energy_ne_top_iff_full_kernel",
    "DegreeSix.GeneralTensor.ig_normal_solution_exists",
    "DegreeSix.QuadraticEnergy.normal_pseudo_inverse_projection_products",
    "DegreeSix.QuadraticEnergy.normal_pseudo_inverse_adjoint_products",
    "DegreeSix.GeneralTensor.ig_pseudo_inverse_penrose",
    "DegreeSix.GeneralTensor.ig_profile_energy_pseudo_inverse_dichotomy",
    "DegreeSix.GeneralTensor.ig_profile_pseudo_inverse_maximizers",
    "DegreeSix.GeneralTensor.ig_profile_energy_eq_zero_iff",
    "DegreeSix.GeneralTensor.gh_class_variational_eq_zero_iff_zero_seed",
    "DegreeSix.GeneralTensor.gh_class_variational_eq_zero_iff_integer_minimum_eq",
    "DegreeSix.GeneralTensor.gh_class_variational_pos_iff_no_integer_minimum_eq",
    "DegreeSix.GeneralTensor.gh_class_zero_iff_eventual_minimum_eq",
    "DegreeSix.GeneralTensor.gh_global_class_asymptotics",
    "DegreeSix.GeneralTensor.finite_gh_minima_positive",
    "DegreeSix.GeneralTensor.finite_gh_minima_ratio_limits",
    "DegreeSix.GeneralTensor.finite_gh_minimum_inverse_power_limits",
    "DegreeSix.GeneralTensor.gh_global_class_variational_inverse_power_limits",
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def replace_once(source, old, new):
    assert source.count(old) == 1, (old[:100], source.count(old))
    return source.replace(old, new, 1)


def protected_parts(source):
    pieces = re.findall(
        r"\\begin\{(theorem|proposition|lemma|corollary|proof)\}(.*?)\\end\{\1\}",
        source, re.S)
    counts = Counter(kind for kind, _ in pieces)
    assert sum(counts[k] for k in ("theorem", "proposition", "lemma", "corollary")) == 14
    assert counts["proof"] == 13
    bibliography = source.split(r"\begin{thebibliography}", 1)[1]
    assert bibliography.count(r"\bibitem{") == 15
    return pieces, bibliography


def frozen_baseline():
    assert sha(OLD) == OLD_SHA256 and sha(OLD_PDF) == OLD_PDF_SHA256
    assert sha(OLD_VERIFICATION) == OLD_VERIFICATION_SHA256
    assert sha(G039) == G039_SHA256 and sha(BASELINE) == BASELINE_SHA256
    assert sha(DRAFT) == DRAFT_SHA256
    assert sha(DRAFT_PREFLIGHT) == DRAFT_PREFLIGHT_SHA256
    base, prior, previous = read(BASELINE), read(OLD_VERIFICATION), read(G039)
    assert prior["status"] == "PASS_WSL_MANUSCRIPT_V0_16_GENERAL_CLASS_LIMIT_SYNC"
    assert prior["version"] == "0.16-local"
    assert prior["lean_validation"] == str(G039.relative_to(REPO))
    assert prior["lean_validation_sha256"] == G039_SHA256
    assert len(prior["audited_lean_identifiers"]) == len(set(prior["audited_lean_identifiers"])) == 154
    assert prior["all_14_mathematical_statements_and_13_proofs_preserved"]
    assert prior["all_15_bibliographic_entries_preserved"]
    manuscripts = dict(base["preserved_manuscript_artifacts"])
    artifacts = dict(base["preserved_manuscript_verification_artifacts"])
    assert len(manuscripts) == 30 and len(artifacts) == 201
    for mapping in (manuscripts, artifacts):
        for path, digest in mapping.items():
            assert sha(REPO / path) == digest, path
    assert previous["status"] == "PASS_LEAN_GENERAL_RATIONAL_DENSITY_AND_CLASS_LIMIT"
    assert len(previous["builds"]) == prior["lean_modules"] == 434
    assert len(previous["axiom_audit"]) == prior["lean_audited_declarations"] == 2761
    assert set(prior["audited_lean_identifiers"]) <= set(previous["axiom_audit"])
    assert protected_parts(DRAFT.read_text()) == protected_parts(OLD.read_text())
    return previous, prior, manuscripts, artifacts


def accepted_report(previous):
    assert RELEASE.is_file(), "Explicit ROOT_RELEASE_G040 is required before final preparation/render/install"
    release = read(RELEASE)
    assert release["status"] == "ROOT_RELEASE_G040"
    assert REPORT.is_file(), "Accepted G040 global verification is required"
    assert release["lean_validation_sha256"] == sha(REPORT)
    if "lean_validation" in release:
        assert release["lean_validation"] == str(REPORT.relative_to(REPO))
    if "reviewed_draft_sha256" in release:
        assert release["reviewed_draft_sha256"] == DRAFT_SHA256
    report = read(REPORT)
    assert report["status"] == EXPECTED_STATUS
    assert report["prior_validation"] == str(G039.relative_to(REPO))
    assert report["prior_validation_sha256"] == G039_SHA256
    assert len(report["builds"]) == 446
    assert len(report["axiom_audit"]) == report["audited_declarations"] == 2830
    assert report["preserved_compiled_modules"] == len(previous["builds"]) == 434
    assert report["freshly_recompiled_modules"] == 12
    assert report["new_proof_modules"] == 11 and report["new_audited_declarations"] == 69
    assert len(report["generation"]) == 47 and len(report["dependencies"]) == 9
    assert report["dependencies"] == previous["dependencies"]
    assert report["source_preservation"]
    for flag in ("goal_complete", "fcl073_full_claim_closed", "fcl075_full_claim_closed",
                 "novelty_established", "external_publication"):
        assert report[flag] is False, flag
    for module, old in previous["builds"].items():
        new = report["builds"][module]
        assert old["returncode"] == new["returncode"] == 0, module
        assert old["olean_sha256"] == new["olean_sha256"], module
        assert old["log_sha256"] == new["log_sha256"], module
    for name, used in previous["axiom_audit"].items():
        assert report["axiom_audit"].get(name) == used, name
    for path, digest in previous["source_sha256"].items():
        assert report["source_sha256"].get(path) == digest, path
    for path, expected in ((DRAFT, DRAFT_SHA256), (DRAFT_PREFLIGHT, DRAFT_PREFLIGHT_SHA256)):
        key = str(path.relative_to(REPO))
        assert sha(path) == report["source_sha256"][key] == expected, key
    assert set(NEW_NAMES) <= set(report["axiom_audit"])
    assert all(set(report["axiom_audit"][name]) <= ALLOWED_AXIOMS for name in NEW_NAMES)
    return report


def render(previous, report):
    """Deterministic final source from the frozen reviewed draft and G040."""
    assert previous == OLD.read_text() and sha(OLD) == OLD_SHA256
    assert report is not None and report["status"] == EXPECTED_STATUS
    source = DRAFT.read_text()
    assert sha(DRAFT) == DRAFT_SHA256
    source = replace_once(source,
        "Version de travail locale 0.17-draft --- G040 en préparation",
        "Version de travail locale 0.17-local")
    old_intro = next(line for line in source.splitlines() if line.startswith("Cette source 0.17-draft"))
    source = replace_once(source, old_intro,
        "Cette version 0.17-local est synchronisée avec le certificat Lean G040 accepté. "
        "Les quatorze énoncés, treize preuves et quinze références antérieurs sont conservés littéralement. "
        "G040 ajoute le critère du noyau complet, la pseudo-inverse construite et ses quatre équations "
        "de Penrose, les classifications zéro/positif des constantes de classe, l'égalité entière-relaxée "
        "exacte éventuelle dans les classes nulles et les deux constantes inverse-puissance tensorielles. "
        "Une même famille de profils et une même période suffisante précèdent toutes les classes et "
        "toutes ces conclusions. Le raccord causal général et les correspondances complètes restent "
        "ouverts. Aucun nouvel audit d'antériorité ni revendication de nouveauté ou de publication n'est ajouté.")
    old_certificate = next(line for line in source.splitlines()
                           if line.startswith("Le certificat accepté le plus récent est G039:"))
    certificate = (
        f"Le certificat accepté le plus récent est G040: il couvre ${len(report['builds'])}$ modules "
        f"et ${report['audited_declarations']}$ déclarations auditées, dont "
        f"${report['new_audited_declarations']}$ nouvelles depuis G039. Les $434$ modules de G039 "
        "sont conservés avec leurs objets et journaux; $12$ nouveaux modules ont été recompilés. "
        "Les $47$ commandes de génération et $9$ dépendances sont contrôlées. Les anciens modules "
        "ne sont pas présentés comme intégralement recompilés. Les empreintes et les axiomes "
        "de chaque déclaration figurent dans le certificat.")
    source = replace_once(source, old_certificate, certificate)
    source = replace_once(source, "L'audit G039 exclut",
        "L'audit G040 exclut les avertissements, \\texttt{sorry}, \\texttt{admit}, "
        "\\texttt{native\\_decide} et tout nouvel axiome mathématique; les empreintes et axiomes "
        "de chaque déclaration figurent dans le certificat. L'audit G039 exclut")
    assert source.count("Extension locale préparée pour G040:") == 4
    assert source.count("Compilations locales; G040 non certifié.") == 4
    source = source.replace("Extension locale préparée pour G040:", "G040:")
    source = source.replace("Compilations locales; G040 non certifié.", "G040.")
    source = replace_once(source,
        "Noyau complet et pseudo-inverse: extension locale en préparation.",
        "Noyau complet et pseudo-inverse (G040).")
    source = replace_once(source, "Le terminal local compilé", "Le terminal compilé")
    source = replace_once(source,
        "L'ensemble de ces\nextensions locales attend encore la certification globale G040.",
        "L'ensemble de ces\nextensions est couvert par le certificat G040.")
    source = replace_once(source,
        "Leur certification globale G040 reste en attente.",
        "Leur certification globale est fournie par G040.")
    source = replace_once(source,
        "Le terminal local unique ajoute les classifications zéro/positif et les trois limites à une période commune; cette extension attend le certificat G040.",
        "Le terminal G040 unique ajoute les classifications zéro/positif et les trois limites à une période commune.")
    source = replace_once(source, "G039 accepté renvoie à \\path{validation_039}.",
        "G039 accepté renvoie à \\path{validation_039}; G040 accepté renvoie à \\path{validation_040}.")
    # Pure layout changes outside the fourteen protected statements/proofs.
    source = replace_once(source,
        "Posons $k_q=\\texttt{finiteGHK}(m,T,r,q)$ et\n$a_q=\\texttt{finiteGHA}(m,T,r,q)$, les vrais paramètres de couche GH.",
        "Posons $k_q$ et $a_q$ les vrais paramètres de couche GH, soit les valeurs\n"
        "de \\texttt{finiteGHK} et \\texttt{finiteGHA} aux arguments $(m,T,r,q)$.")
    source = replace_once(source,
        "\\[\n L_BL_B^\\dagger L_B=L_B,\\qquad\n L_B^\\dagger L_BL_B^\\dagger=L_B^\\dagger,\\qquad\n (L_BL_B^\\dagger)^*=L_BL_B^\\dagger,\\qquad\n (L_B^\\dagger L_B)^*=L_B^\\dagger L_B\n\\]",
        "\\begin{align*}\n L_BL_B^\\dagger L_B&=L_B,&\n L_B^\\dagger L_BL_B^\\dagger&=L_B^\\dagger,\\\\\n (L_BL_B^\\dagger)^*&=L_BL_B^\\dagger,&\n (L_B^\\dagger L_B)^*&=L_B^\\dagger L_B.\n\\end{align*}")
    source = replace_once(source,
        "\\[\n q_n^3(M_{q_n}-\\lambda_{q_n})\\longrightarrow C_s,\\qquad\n q_n^4\\bigl(1-(\\lambda_{q_n}/M_{q_n})^T\\bigr)\\longrightarrow TC_s,\n \\qquad\n q_n^{T+4}(\\lambda_{q_n}^{-T}-M_{q_n}^{-T})\\longrightarrow TC_s.\n\\]",
        "\\begin{align*}\n q_n^3(M_{q_n}-\\lambda_{q_n})&\\longrightarrow C_s,\\\\\n q_n^4\\bigl(1-(\\lambda_{q_n}/M_{q_n})^T\\bigr)&\\longrightarrow TC_s,\\\\\n q_n^{T+4}(\\lambda_{q_n}^{-T}-M_{q_n}^{-T})&\\longrightarrow TC_s.\n\\end{align*}")
    assert protected_parts(source) == protected_parts(previous)
    assert "0.17-draft" not in source and "G040 non certifié" not in source
    return source


def audit_render(source, previous, report=None):
    assert protected_parts(source) == protected_parts(previous)
    prior = read(OLD_VERIFICATION)
    old_names = prior["audited_lean_identifiers"]
    names = re.findall(r"\\path\{(DegreeSix\.[^}]+)\}", source)
    assert len(names) == len(set(names)) == 172
    assert [name for name in names if name in set(old_names)] == old_names
    assert [name for name in names if name not in set(old_names)] == list(NEW_NAMES)
    if report is not None:
        assert set(names) <= set(report["axiom_audit"])
        assert all(set(report["axiom_audit"][name]) <= ALLOWED_AXIOMS for name in names)
    labels = re.findall(r"\\label\{([^}]+)\}", source)
    assert len(labels) == len(set(labels))
    assert set(re.findall(r"\\(?:eqref|ref)\{([^}]+)\}", source)) <= set(labels)
    assert "\ufffd" not in source and "\t" not in source
    assert r"\\path{" not in source and r"\\Q" not in source
    return names


def next_folder(prefix):
    ids = [int(path.name[len(prefix):]) for path in SESSION.glob(prefix + "[0-9][0-9][0-9]")]
    folder = SESSION / f"{prefix}{max(ids, default=0)+1:03d}"
    folder.mkdir()
    return folder


def main():
    assert sys.argv[1:] in ([KEY], ["--draft-check"])
    if sys.argv[1:] == ["--draft-check"]:
        _, _, manuscripts, artifacts = frozen_baseline()
        names = audit_render(DRAFT.read_text(), OLD.read_text())
        print(json.dumps({"status": "DRAFT_SOURCE_CHECKED_G040_RELEASE_PENDING",
            "draft_sha256": sha(DRAFT), "mathematical_statements": 14, "proofs": 13,
            "bibliographic_entries": 15, "old_lean_names": 154, "lean_names": len(names),
            "frozen_manuscripts": len(manuscripts), "frozen_verification_artifacts": len(artifacts),
            "accepted_G040_audit_checked": False, "final_source_prepared": False,
            "rendered": False, "installed": False}, ensure_ascii=False))
        return
    try:
        previous, _, manuscripts, artifacts = frozen_baseline()
        report = accepted_report(previous)
        source = render(OLD.read_text(), report)
        names = audit_render(source, OLD.read_text(), report)
        assert not (SESSION / "verification.json").exists()
        if TARGET.exists():
            if TARGET.read_text() != source:
                assert not TARGET.with_suffix(".pdf").exists(), "An installed final version is immutable"
                archived = sorted(SESSION.glob("prepare_attempt[0-9][0-9][0-9]"))
                assert archived, "Preserve any unowned preexisting 0.17 source"
                old_meta = read(archived[-1] / "preparation.json")
                assert sha(TARGET) == old_meta["source_sha256"] == sha(archived[-1] / TARGET.name)
                renders = sorted(SESSION.glob("attempt[0-9][0-9][0-9]"))
                if renders:
                    assert (renders[-1] / "compilation.json").exists(), "Do not edit a source during a live render"
        folder = next_folder("prepare_attempt")
        snapshot = folder / TARGET.name
        snapshot.write_text(source)
        TARGET.write_text(source)
        result = {"status": "CERTIFICATE_SYNCHRONIZED", "source": str(TARGET.relative_to(REPO)),
            "source_sha256": sha(TARGET), "source_snapshot": str(snapshot.relative_to(REPO)),
            "baseline_sha256": sha(OLD), "reviewed_draft_sha256": sha(DRAFT),
            "lean_validation": str(REPORT.relative_to(REPO)), "lean_validation_sha256": sha(REPORT),
            "root_release_sha256": sha(RELEASE), "lean_names": len(names), "old_lean_names": 154,
            "mathematical_statements": 14, "proofs": 13, "bibliographic_entries": 15,
            "frozen_previous_manuscript_artifacts": len(manuscripts),
            "frozen_previous_verification_artifacts": len(artifacts),
            "new_identifiers_checked_against_accepted_G040_audit": True}
        write(folder / "preparation.json", result)
        write(SESSION / "final_preflight.json", result)
        (folder / "console.log").write_text(json.dumps(result, ensure_ascii=False) + "\n")
        frozen_baseline()
        print(json.dumps(result, ensure_ascii=False))
    except Exception as exc:
        folder = next_folder("prepare_failure")
        result = {"status": "PREPARATION_FAILED", "error": repr(exc), "command": sys.argv,
            "baseline_sha256": sha(OLD), "draft_sha256": sha(DRAFT),
            "lean_validation_sha256": sha(REPORT) if REPORT.exists() else None}
        write(folder / "failure.json", result)
        (folder / "console.log").write_text(traceback.format_exc())
        raise


if __name__ == "__main__":
    main()

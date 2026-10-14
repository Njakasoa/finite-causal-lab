#!/usr/bin/env python3
"""Assemble an English supplement without changing the French source records."""
from pathlib import Path
import hashlib
import json
import re
import create_supplement as frozen_french

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
PARTS = ("001_020", "021_040", "041_060", "061_080", "081_160", "161_262")
NAMES = {
    "SEM": "Semantics, distances, composition and controls",
    "DIAG": "Fixed preparations, diagonal laws and weighted capacity",
    "ROB": "Finite robust simulation, calendars and exact cases",
    "MAT": "Two-round matrices, stability and integer gaps",
    "GH": "GH tensor relaxation and general integer structure",
    "IG": "Asymptotic integer-gap energy, coefficients and profiles",
    "PB": "Population balancing, global geometry and complexity",
    "CART": "Central charts, supports, exclusions and counterexamples",
    "D6": "The global degree-six instance and arithmetic consequences",
    "DEG": "Global algebraic-degree and joint-field bounds",
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text(value):
    return frozen_french.tex_text(value)


def main():
    original = json.loads((SESSION / "scope/inventory_sol.json").read_text())
    english, source_hashes = [], {}
    for suffix in PARTS:
        path = SESSION / "english" / f"catalogue_english_{suffix}.json"
        source_hashes[str(path.relative_to(REPO))] = sha(path)
        part = json.loads(path.read_text())
        english.extend(part["claims"] if isinstance(part, dict) else part)
    assert [r["id"] for r in english] == [r["id"] for r in original["claims"]]
    assert len(english) == len({r["id"] for r in english}) == 262
    entries = []
    for en, raw in zip(english, original["claims"]):
        assert set(("statement_en", "hypotheses_en", "status_en")) <= en.keys()
        assert all(en[k] for k in ("statement_en", "hypotheses_en", "status_en"))
        entries.append({**en, "family": raw["family"], "registry_pointer": raw["registry_pointer"],
                        "evidence": raw["evidence"], "source_statement_sha256":
                        hashlib.sha256(raw["statement"].encode()).hexdigest()})
    cat = {"status": "ENGLISH_SCIENTIFIC_CATALOGUE_WITH_UNCHANGED_FRENCH_PROVENANCE",
           "source_registry": "experiments/lab_scientific_review_20261014/registry_before.json",
           "source_registry_sha256": sha(SESSION / "registry_before.json"),
           "translation_parts_sha256": source_hashes,
           "reading_rule": "English statements and hypotheses; compact scientific-status summaries. Complete historical French status logs remain in the frozen source registry and catalogue.",
           "claim_count": 262, "family_count": 10,
           "families": [{"code": f["code"], "name": NAMES[f["code"]], "name_en": NAMES[f["code"]],
                         "count": f["count"], "claim_ids": f["claim_ids"]}
                        for f in original["families"]],
           "entries": entries, "new_research_claims": False, "external_publication": False}
    cat_path = SESSION / "catalogue_english.json"
    cat_path.write_text(json.dumps(cat, ensure_ascii=False, indent=2) + "\n")
    french = (SESSION / "history/french_pretranslation/supplement_v0_1.tex").read_text()
    preamble = french[:french.index(r"\title{")]
    preamble = preamble.replace(r"\usepackage[french]{babel}", "")
    for a, b in (("Théorème", "Theorem"), ("Lemme", "Lemma"), ("Corollaire", "Corollary"),
                 ("Remarque", "Remark"), (r"{ppcm}", r"{lcm}")):
        preamble = preamble.replace(a, b)
    preamble += "\n" + r"\DeclareFontShape{T1}{lmr}{m}{sc}{<->ssub*lmr/m/n}{}" + "\n"
    preamble += r"\renewcommand{\labelitemi}{$\bullet$}" + "\n"
    body_path = SESSION / "drafts/supplement_body_english002.tex"
    body = body_path.read_text()
    assert body.count(r"\begin{proof}") == body.count(r"\end{proof}") == 17
    assert sum(body.count(r"\begin{" + kind + "}") for kind in
               ("theorem", "proposition", "lemma", "corollary")) == 18
    main_source = (SESSION / "drafts/main_english001.tex").read_text()
    bibliography = main_source[main_source.index(r"\begin{thebibliography}{99}"):
                               main_source.index(r"\end{document}")]
    assert bibliography.count(r"\bibitem{") == 21
    front = r"""
\title{Scientific supplement: proofs, certificates and the complete laboratory catalogue}
\author{}
\date{October 14, 2026}
\begin{document}
\maketitle
\begin{abstract}
This supplement accompanies the English research article. It provides the
degree-six proof corpus and its general causal extensions, followed by an
English scientific catalogue of all 262 historical claims in ten families.
Analytic proofs, exact finite checks, compiled formal statements,
counterexamples and open obligations retain distinct scopes. The catalogue
does not turn 262 entries into 262 established theorems. Additional full
analytic proofs, including the fixed-preparation results, are supplied as
original technical notes in the local review-material archive.
\end{abstract}
\tableofcontents
\clearpage
\section*{Provenance and reading conventions}
The original French sources and complete historical status logs have been
preserved locally. The body below is an English translation of the archived
proof corpus; its formulas, hypotheses, labels and formal identifiers are
checked separately. The catalogue translates every statement and its
hypotheses and gives a compact scientific-status summary. Process logs are
retained in the source records, rather than repeated as publication prose.
The primary literature audit is targeted, not exhaustive; inaccessible
texts remain unverified. No novelty, priority or external publication is
established by this document.
\par
The inherited degree-six audit reports targeted passages from 15 primary
texts and eight partial or unverified dossiers. The current combined audit
and bibliography cover 21 distinct primary texts: those 15 plus six added
sources, with four overlapping rereads among the ten additional targeted
consultations. These are passage-level readings, not a claim that every
paper or proof was reviewed in full. The inherited access gaps remain
explicit.
\par
The supporting first-party proof notes and Lean sources are included in
\path{manuscripts/lab_review/review_material_v0_1.zip}. This is local review
material, not a preconfigured Lean dependency environment.
\sloppy
"""
    chunks = [preamble, front, body, r"\clearpage", r"\section*{Reading the claim catalogue}",
              "Each entry keeps its original identifier and evidence paths. English hypotheses preserve the source domain. A means analytic proof; X means exact finite verification; L means identified compiled Lean scope; Lp means partial formalization. CE denotes a counterexample; a claim is not marked false unless explicitly refuted. Scientific-status summaries distinguish these levels; full historical records are archived separately. FCL-003 and FCL-007 are refuted conjectures. A finite search is not a general impossibility proof.",
              r"\begingroup\small\raggedright\sloppy", r"\setlength{\parskip}{0.25em}"]
    for family in cat["families"]:
        rows = [r for r in entries if r["family"] == family["code"]]
        assert len(rows) == family["count"]
        chunks.extend([r"\clearpage", r"\section{" + text(family["name_en"]) + "}",
                       str(len(rows)) + " source entries."])
        for row in rows:
            heading = r"\par\medskip\noindent\texttt{" + row["id"] + r"}\par"
            if row["id"] in ("FCL-003", "FCL-007"):
                heading += r"\textbf{REFUTED CONJECTURE}\par"
            chunks.append(heading)
            for key, label in (("statement_en", "Statement"), ("hypotheses_en", "Hypotheses"),
                               ("status_en", "Scientific status")):
                value = row[key]
                if isinstance(value, list):
                    value = "; ".join(value)
                chunks.append(r"\noindent\textbf{" + label + ".} " + text(value) + r"\par")
            if row["evidence"]:
                paths = []
                for path in row["evidence"]:
                    assert not any(c in path for c in "{}\\")
                    # Preserve path text, allowing line breaks after short fragments.
                    fragments = re.findall(r".{1,14}", path)
                    paths.append(r"\allowbreak ".join(r"\path{" + p + "}" for p in fragments))
                chunks.append(r"\noindent\textbf{Evidence.} " + r"; \allowbreak ".join(paths) + r"\par")
    chunks.extend([r"\endgroup", bibliography, r"\end{document}"])
    out = SESSION / "drafts/supplement_english004.tex"
    out.write_text("\n\n".join(chunks) + "\n")
    receipt = {"status": "ENGLISH_SUPPLEMENT_ASSEMBLED", "source": str(out.relative_to(REPO)),
               "source_sha256": sha(out), "body_sha256": sha(body_path), "catalogue_sha256": sha(cat_path),
               "claims": 262, "families": 10, "statements": 18, "proofs": 17,
               "translation_parts_sha256": source_hashes, "external_publication": False}
    (SESSION / "english_supplement_build.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Build a technical supplement from pinned, read-only lab sources.

The 0.19 proof body is copied literally. The claim catalogue is an index of
historical statuses, not a new verification or a list of 262 theorems.
"""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import unicodedata

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
ARCHIVE = REPO / "manuscripts/degree_six/main_v0_19.tex"
INVENTORY = SESSION / "scope/inventory_sol.json"
REGISTRY = REPO / "reports/claims.json"
CATALOGUE = SESSION / "catalogue.json"
DRAFT = SESSION / "drafts/supplement003.tex"
REFERENCES = SESSION / "references_review.tex"
ARCHIVE_HASH = "b104d55daf68d7d729c37449596b29770259e8a3df32fe06c388de8da494d73f"
INVENTORY_HASH = "b6b90b69dd75d3e901268d8d7b211a649374240d0b5134c7b1fdbbaf0b477e32"
REGISTRY_HASH = "ef26b550e1212695c62cd77cb421354a50e2257c7fd98e146ec7d18399190320"
BODY_START = r"\section{Problème entier et résultat principal}"
BIB_START = r"\begin{thebibliography}{99}"
REFUTED = {"FCL-003", "FCL-007"}

ASCII = {
    "\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "$": r"\$",
    "&": r"\&", "%": r"\%", "_": r"\_", "#": r"\#",
    "^": r"\textasciicircum{}", "~": r"\textasciitilde{}",
}
UNICODE = {
    "±": r"$\pm$", "²": r"$^{2}$",
    "³": r"$^{3}$", "·": r"$\cdot$",
    "×": r"$\times$", "Σ": r"$\Sigma$", "Φ": r"$\Phi$",
    "α": r"$\alpha$", "β": r"$\beta$", "δ": r"$\delta$",
    "ε": r"$\varepsilon$", "ζ": r"$\zeta$", "θ": r"$\theta$",
    "λ": r"$\lambda$", "μ": r"$\mu$", "ν": r"$\nu$",
    "π": r"$\pi$", "ρ": r"$\rho$", "τ": r"$\tau$",
    "ᵀ": r"$^{T}$", "–": "--", "’": "'",
    "′": r"$'$", "⁴": r"$^{4}$",
    "⁶": r"$^{6}$", "⁷": r"$^{7}$",
    "⁸": r"$^{8}$", "⁹": r"$^{9}$",
    "⁻": r"$^{-}$", "→": r"$\to$",
    "⇒": r"$\Rightarrow$", "⇔": r"$\Leftrightarrow$",
    "∂": r"$\partial$", "∈": r"$\in$", "−": r"$-$",
    "∞": r"$\infty$", "∪": r"$\cup$", "≈": r"$\approx$",
    "≠": r"$\neq$", "≡": r"$\equiv$", "≤": r"$\leq$",
    "≥": r"$\geq$", "œ": r"\oe{}",
}
ACCENT = {
    "\u0300": chr(96), "\u0301": "'", "\u0302": "^",
    "\u0308": '"', "\u0327": "c",
}


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def pinned_sources() -> tuple[dict, str]:
    assert digest(ARCHIVE) == ARCHIVE_HASH, "0.19 archive changed"
    assert digest(INVENTORY) == INVENTORY_HASH, "inventory changed"
    assert digest(REGISTRY) == REGISTRY_HASH, "registry changed"
    data = json.loads(INVENTORY.read_text(encoding="utf-8"))
    assert data["source_registry_sha256"] == REGISTRY_HASH
    assert len(data["claims"]) == 262 and len(data["families"]) == 10
    assert sum(f["count"] for f in data["families"]) == 262
    assert [c["id"] for c in data["claims"]] == [f"FCL-{i:03d}" for i in range(1, 263)]
    source = ARCHIVE.read_text(encoding="utf-8")
    assert source.count(BODY_START) == source.count(BIB_START) == 1
    return data, source


def tex_text(value: object) -> str:
    """Escape all observed register prose with the archive T1/utf8 preamble."""
    prose = re.sub(r"\s+", " ", str(value)).strip()
    result = []
    for ch in prose:
        if ch in ASCII:
            result.append(ASCII[ch])
        elif ch in UNICODE:
            result.append(UNICODE[ch])
        elif ord(ch) < 128:
            result.append(ch)
        else:
            decomp = unicodedata.normalize("NFD", ch)
            if len(decomp) == 2 and decomp[1] in ACCENT:
                result.append("\\" + ACCENT[decomp[1]] + "{" + decomp[0] + "}")
            else:
                raise ValueError(f"unmapped Unicode U+{ord(ch):04X} {ch!r}")
    return "".join(result)


def level_tags(claim: dict) -> list[str]:
    """Keyword index of historic status; does not re-prove any claim."""
    if claim["id"] in REFUTED:
        return ["CONJECTURE RÉFUTÉE"]
    status = " ".join(claim["status"]).lower()
    tags = []
    if "analyt" in status or "démontr" in status:
        tags.append("preuve analytique mentionnée")
    if any(w in status for w in ("vérifi", "certifi", "certificat", "exact", "rationnel")):
        tags.append("contrôle exact discuté dans le statut")
    if "aucune formalisation compilée" in status or "pas de formalisation compilée" in status:
        tags.append("absence de formalisation compilée indiquée")
    elif "compil" in status or "lean" in status or "formal_correspondence" in claim:
        tags.append("portée Lean discutée, à lire dans le statut")
    else:
        tags.append("aucune portée compilée identifiée dans ce statut historique")
    if any(w in status for w in ("ouvert", "conditionnel", "non établi", "non démontré")):
        tags.append("réserve ou condition signalée")
    return tags or ["statut historique du registre"]


def make_catalogue(inventory: dict, body: str) -> dict:
    entries = []
    for claim in inventory["claims"]:
        entry = {
            "id": claim["id"], "family": claim["family"],
            "statement": claim["statement"], "hypotheses": claim["hypotheses"],
            "status_historical": claim["status"],
            "proof_level_index": level_tags(claim),
            "evidence": claim["evidence"],
            "registry_pointer": claim["registry_pointer"],
        }
        if claim["id"] == "FCL-062":
            entry["editorial_annotation"] = (
                "Actualisation de portée : G032 compile le critère nécessaire et suffisant "
                "des deux divisibilités, l'existence d'un tenseur entier atteignant GH et "
                "la stricte positivité du gap dans le cas contraire, pour m,T>=2, q>=1 "
                "et 0<r<m. G041 compile séparément le raccord au minimax causal avec "
                "action neutre et machine commune. L'ancienne réserve sur ce raccord "
                "n'est donc plus la frontière courante dans ce contrat. La correspondance "
                "avec l'algorithme cyclique historique n'est pas identifiée ici."
            )
        elif claim["id"] == "FCL-180":
            entry["editorial_annotation"] = (
                "Portée complète à trois tours : la preuve analytique couvre tous les "
                "paramètres IG admissibles à T=3 par quatre branches exhaustives; la valeur "
                "et un témoin optimal appartiennent à un même corps réel de degré au plus "
                "six. Cette borne générale T=3 n'est pas compilée en Lean; le noyau D6 "
                "compilé et la borne analytique à tous horizons au plus32 sont distincts. "
                "Cette dernière concerne les constantes asymptotiques IG/CP/PB, avec "
                "m,T>=2 et 0<r<m fixés, q tendant vers l'infini dans une classe CP "
                "admissible; elle ne borne pas les optimiseurs à q fini."
            )
        for key in ("reading_note", "counterexample", "correction",
                    "formal_correspondence", "formal_scope_relation"):
            if key in claim:
                entry[key] = claim[key]
        if "formal_correspondence" in entry:
            entry["formal_correspondence_is_historical"] = True
        entries.append(entry)
    return {
        "schema": "finite-causal-lab-review-supplement-catalogue-v1",
        "editorial_scope": "Index of 262 historical claims; not 262 validated theorems",
        "source_registry": "reports/claims.json",
        "source_registry_sha256": REGISTRY_HASH,
        "source_inventory": "experiments/lab_scientific_review_20261014/scope/inventory_sol.json",
        "source_inventory_sha256": INVENTORY_HASH,
        "source_archive": "manuscripts/degree_six/main_v0_19.tex",
        "source_archive_sha256": ARCHIVE_HASH,
        "archived_body_sha256": sha256(body.encode("utf-8")).hexdigest(),
        "archived_body_statement_environments": sum(
            body.count(r"\begin{" + name + "}")
            for name in ("theorem", "proposition", "lemma", "corollary")),
        "archived_body_proof_environments": body.count(r"\begin{proof}"),
        "source_formal_verifications_count": len(inventory["formal_verifications"]),
        "families": inventory["families"],
        "counts": {"claims": 262, "families": 10, "historical_refuted_conjectures": 2},
        "historical_refuted_conjecture_ids": sorted(REFUTED),
        "entries": entries,
    }


def get_bibliography(source: str, supplied_path: Path | None) -> tuple[str, int, str]:
    old = source[source.index(BIB_START):source.index(r"\end{document}")]
    old_keys = set(re.findall(r"\\bibitem\{([^}]+)\}", old))
    assert len(old_keys) == old.count(r"\bibitem{") == 15
    if supplied_path is None:
        return old, 15, "archive 0.19"
    supplied = supplied_path.read_text(encoding="utf-8").strip()
    if BIB_START not in supplied:
        supplied = BIB_START + "\n" + supplied + "\n" + r"\end{thebibliography}"
    assert supplied.count(BIB_START) == supplied.count(r"\end{thebibliography}") == 1
    keys = re.findall(r"\\bibitem\{([^}]+)\}", supplied)
    assert len(keys) == len(set(keys)) and old_keys <= set(keys)
    return supplied, len(keys), str(supplied_path.resolve().relative_to(REPO.resolve()))


def tex_claim(item: dict) -> str:
    claim_id = item["id"]
    heading = r"\texttt{" + claim_id + "}"
    if claim_id in REFUTED:
        heading += r" --- \textbf{CONJECTURE RÉFUTÉE}"
    rows = [r"\par\medskip\noindent" + heading + r"\par"]
    for title, value in (
        ("Énoncé historique", item["statement"]),
        ("Hypothèses", item["hypotheses"]),
        ("Niveaux indexés", "; ".join(item["proof_level_index"])),
        ("Statut du registre", " ; ".join(item["status_historical"])),
    ):
        rows.append(r"\noindent\textbf{" + title + r".} " + tex_text(value) + r"\par")
    for key, title in (
        ("reading_note", "Note de lecture"),
        ("counterexample", "Contre-exemple"),
        ("correction", "Correction"),
        ("formal_scope_relation", "Portée formelle indiquée"),
        ("editorial_annotation", "Actualisation éditoriale de portée"),
    ):
        if item.get(key):
            value = item[key]
            if isinstance(value, list):
                value = "; ".join(value)
            rows.append(r"\noindent\textbf{" + title + r".} " + tex_text(value) + r"\par")
    if item["evidence"]:
        paths = []
        for path in item["evidence"]:
            assert "{" not in path and "}" not in path and "\\" not in path
            parts, fragment = [], ""
            for char in path:
                fragment += char
                if char in "/#_.- :" or len(fragment) >= 14:
                    parts.append(fragment)
                    fragment = ""
            if fragment:
                parts.append(fragment)
            paths.append(r"\allowbreak ".join(r"\path{" + part + "}" for part in parts))
        rows.append(r"\noindent\textbf{Pièces de provenance.} " +
                    r"; \allowbreak ".join(paths) + r".\par")
    else:
        rows.append(r"\noindent\textbf{Pièces de provenance.} Aucune pièce listée.\par")
    return "\n".join(rows)


def tex_catalogue(cat: dict) -> str:
    by_family = {}
    for entry in cat["entries"]:
        by_family.setdefault(entry["family"], []).append(entry)
    chunks = [
        r"\clearpage",
        r"\section*{Lecture du catalogue des affirmations}",
        "Les 262 entrées qui suivent reproduisent les énoncés, hypothèses, "
        "statuts historiques et pièces de provenance du registre local. "
        "Elles ne deviennent pas 262 théorèmes établis. Les niveaux indexés "
        "sont une lecture lexicale prudente, non une vérification nouvelle. "
        "Les portées Lean sont celles des signatures compilées; preuve "
        "analytique et contrôle rationnel fini restent distincts. L'absence "
        "de marqueur dans un statut historique signifie que ce statut n'identifie "
        "pas de portée compilée, sans prouver l'absence de tout résultat Lean lié. "
        "Les actualisations éditoriales sont séparées des statuts historiques.",
        r"\par\smallskip",
        "FCL-003 et FCL-007 sont deux conjectures explicitement réfutées. "
        "Les autres contre-exemples ne sont pas automatiquement des "
        "conjectures fausses. G044 clôt le contrat original FCL-073/075 "
        "pour format fixé et classes compatibles, pas tout le laboratoire. "
        "La borne de degré au plus 32 de FCL-223 reste analytique et "
        "non compilée en Lean. Les bornes de degré au plus 6 dans les "
        "strates récentes supposent profils, supports, selles complètes "
        "et stationnarités précis; elles ne sont pas universelles. En revanche, "
        "FCL-180 couvre analytiquement tous les paramètres IG admissibles à trois "
        "tours, avec valeur et témoin dans un corps commun de degré au plus six; "
        "cette portée générale à trois tours n'est pas compilée en Lean.",
        r"\begingroup\small\raggedright\sloppy",
        r"\setlength{\parskip}{0.25em}",
    ]
    for family in cat["families"]:
        rows = by_family.get(family["code"], [])
        assert len(rows) == family["count"]
        chunks.extend([
            r"\clearpage",
            r"\section{" + tex_text(family["name"]) + r"}",
            r"\noindent\textit{" + tex_text(family["code"]) + ", " +
            str(family["count"]) + r" entrées du registre.}\par",
        ])
        chunks.extend(tex_claim(item) for item in rows)
    chunks.append(r"\endgroup")
    return "\n".join(chunks) + "\n"


def build_tex(source: str, cat: dict, refs: str) -> tuple[str, str]:
    body = source[source.index(BODY_START):source.index(BIB_START)]
    preamble = source[:source.index(r"\title{")]
    assert body.count(r"\begin{proof}") == body.count(r"\end{proof}") == 17
    assert cat["archived_body_statement_environments"] == 18
    assert len(re.findall(r"\\label\{[^}]+\}", body)) >= 72
    header = (
        preamble +
        r"\setcounter{tocdepth}{1}" + "\n" +
        r"\setlength{\emergencystretch}{2em}" + "\n" +
        r"\title{Supplément scientifique : preuves, certificats et catalogue du laboratoire}" + "\n" +
        r"\author{}" + "\n" +
        r"\date{14 octobre 2026}" + "\n" +
        r"\begin{document}" + "\n" +
        r"\maketitle" + "\n" +
        r"\begin{abstract}" + "\n" +
        "Ce supplément technique accompagne le nouvel article scientifique. "
        "Il conserve littéralement le corpus démonstratif de la version locale 0.19 "
        "du résultat de degré six, puis fournit un catalogue des 262 affirmations "
        "historiques classées en dix familles avec hypothèses, statut et provenance. "
        "Le catalogue n'est pas une liste de 262 théorèmes validés. "
        "Les formalisations Lean compilées, preuves analytiques, contrôles exacts "
        "finis, réfutations et questions ouvertes conservent des statuts distincts. "
        "Les résultats et applications du nouvel article sont présentés séparément."
        "\n" + r"\end{abstract}" + "\n" +
        r"\tableofcontents" + "\n" +
        r"\clearpage" + "\n" +
        r"\section*{Note de lecture et provenance}" + "\n" +
        "Le corps démonstratif reproduit sans changement les énoncés et preuves "
        "de " + r"\path{manuscripts/degree_six/main_v0_19.tex}" +
        " depuis sa première section. La bibliographie archivée est conservée "
        "par défaut et peut être complétée sans perdre ses quinze références. "
        "Le journal des validations et les frontières propres à cette archive "
        "appartiennent à ce supplément. Ce titre et cette date ne constituent "
        "ni publication ni revendication de priorité. Le registre source est " +
        r"\path{reports/claims.json}" +
        "; ses empreintes et la liste des sources sont dans " +
        r"\path{experiments/lab_scientific_review_20261014/catalogue.json}." +
        "\n\n" +
        r"\sloppy" + "\n"
    )
    full = header + body + "\n" + tex_catalogue(cat) + "\n" + refs + "\n" + r"\end{document}" + "\n"
    assert body in full
    return full, body


def immutable_write(path: Path, content: str) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        assert path.read_text(encoding="utf-8") == content, f"refuse overwrite: {path}"
        return "VERIFIED_EXISTING"
    path.write_text(content, encoding="utf-8")
    return "CREATED"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=DRAFT)
    parser.add_argument("--references", type=Path)
    args = parser.parse_args()
    inventory, source = pinned_sources()
    body = source[source.index(BODY_START):source.index(BIB_START)]
    cat = make_catalogue(inventory, body)
    cat_json = json.dumps(cat, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    cat_state = immutable_write(CATALOGUE, cat_json)
    refs_path = args.references
    if refs_path is None and REFERENCES.is_file():
        refs_path = REFERENCES
    refs, nrefs, provenance = get_bibliography(source, refs_path)
    full, preserved = build_tex(source, cat, refs)
    output = args.output.resolve()
    assert output.is_relative_to(REPO.resolve())
    state = immutable_write(output, full)
    print(json.dumps({
        "status": "PASS_SUPPLEMENT_BUILD",
        "output": str(output.relative_to(REPO.resolve())),
        "output_state": state, "output_sha256": digest(output),
        "catalogue_state": cat_state, "catalogue_sha256": digest(CATALOGUE),
        "claims": len(cat["entries"]), "families": len(cat["families"]),
        "old_body_sha256": sha256(preserved.encode("utf-8")).hexdigest(),
        "old_statement_environments": cat["archived_body_statement_environments"],
        "old_proof_environments": cat["archived_body_proof_environments"],
        "bibliography_entries": nrefs, "bibliography_provenance": provenance,
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()

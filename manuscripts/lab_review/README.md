# Local laboratory scientific review — English PDFs

## Version 0.2 (current, October 14, 2026)

The corrected [article](main_v0_2.tex) ([PDF](main_v0_2.pdf), 22 pages) and [technical supplement](supplement_v0_2.tex) ([PDF](supplement_v0_2.pdf), 127 pages) apply corrections from the [independent review](../../experiments/independent_review_opus_20261014/REPORT.md). The [change log](../../experiments/lab_review_v0_2_20261014/CHANGES.md) and [build record](../../experiments/lab_review_v0_2_20261014/verification.json) list every change and its source.

- **No new results.** No new theorem, Lean formalization, or research computation is added; the Lean frontier remains G044.
- **Validation levels.** The enclosure 3<E*<4 is now marked as an exact check [X], not a compiled statement.
- **Prior art.** The literature on temporal correlations with bounded memory (Budroni–Fagundes–Kleinmann and related work) is added. The candidate contribution is restricted accordingly, and novelty remains unestablished.
- **Proof exposition.** The writing of global population balancing (PB) and of Appendices M and N is completed.
- **Catalogue.** The 262 entries are unchanged, with reviewer notes added before the catalogue.
- **Rendering.** Offline Tectonic build with 0 overfull boxes and 0 undefined references. A page-by-page visual review has not been done.
- **Review archive.** `review_material_v0_1.zip` belongs to version 0.1 and has not been rebuilt. It still contains absolute local paths and third-party Lean sources, so it is not suitable for anonymous distribution.

No journal submission has occurred. Since October 14, 2026, these files are publicly visible in the GitHub repository https://github.com/Njakasoa/finite-causal-lab; this is a dated public release, not a peer-reviewed publication, and novelty remains unestablished.

## Version 0.1 (preserved)

This anonymous English review comprises the [article](main_v0_1.tex) ([PDF](main_v0_1.pdf), 21 pages) and [technical supplement](supplement_v0_1.tex) ([PDF](supplement_v0_1.pdf), 123 pages). The article contains four vector figures: a causal-interface schematic and three exact finite illustrations. The [English-source validation](../../experiments/lab_scientific_review_20261014/source_validation_english.json) and [local PDF certificate](../../experiments/lab_scientific_review_20261014/verification.json) link the sources to the catalogue, offline WSL Tectonic rendering, NFKC text check, overflow check, and full-page visual reviews by root and Luna. No external submission or publication had occurred at the time of version 0.1.

The [English catalogue](../../experiments/lab_scientific_review_20261014/catalogue_english.json) indexes 262 historical claims in 10 families, each with its own assumptions, status, and proof level. The supplement cites 219 Lean identifiers from G044, which compiled 489 modules and audited 3,144 declarations; those identifiers do not formalize all 262 claims. The [four exact examples](../../experiments/lab_scientific_review_20261014/examples/certificate.json) are rational instances, not new universal theorems. The targeted prior-art audit covers 21 distinct primary texts in selected passages: 15 inherited and 6 added. Partial readings and inaccessible sources remain marked. Novelty and historical priority are not established.

The [first Claude consultation review](../../experiments/lab_scientific_review_20261014/reviews/claude_scientific_review.json) records one Opus 5.5 High call via the WSL CLI (14 min 14 s, tools disabled, 128,000-token output cap, 45-minute timeout; 86,866 output tokens, including 59,223 thinking tokens). A separate [independent review of the English sources](../../experiments/lab_scientific_review_20261014/claude_independent_consultation_manifest.json) has its own exact user authorization and [local adjudication](../../experiments/lab_scientific_review_20261014/reviews/claude_english_independent_root.json). These reviews do not replace analytic proofs, exact checks, or compiled Lean formalization, and neither scientifically validates the manuscript. The laboratory contract specifies the interface and action/observation order, preparations, quantifiers, and all memory. Open obligations remain in [STATE](../../STATE.md) and [RESEARCH_QUESTION](../../RESEARCH_QUESTION.md).

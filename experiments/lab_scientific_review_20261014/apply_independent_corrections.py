#!/usr/bin/env python3
"""Prepare English corrections of existing results after the independent review."""
import hashlib
import json
import re
import sys
from pathlib import Path

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]


def replace_once(text, before, after):
    assert text.count(before) == 1, before[:100]
    return text.replace(before, after, 1)


def main():
    main_source = SESSION / "drafts/main_english001.tex"
    supplement_source = SESSION / "drafts/supplement_english004.tex"
    main_text = main_source.read_text()
    corrections = [
        ("Under the robust contract, the error is $1-M(n,m,T)^{-T}$, where $M$ is",
         "Under the robust contract, for interfaces with a neutral action returning\nthe label, the error is $1-M(n,m,T)^{-T}$, where $M$ is"),
        ("class has a constant of algebraic degree exactly six. Four rational",
         "class has a constant of algebraic degree exactly six. Four exact"),
        ("and show, even in the smallest instance, that they have different\nvalues (Remark~\\ref{rem:trois-valeurs}).",
         "and compare fixed and adversarial preparation, as well as the effect\nof an uncharged shared seed (Remark~\\ref{rem:trois-valeurs})."),
        ("\\item Under the robust contract, the minimax error is exactly $1-M^{-T}$,",
         "\\item For the neutral-action interface, the robust minimax error is exactly $1-M^{-T}$,"),
        ("\\begin{remarque}[Three contracts, three values]",
         "\\begin{remarque}[Contract and resource dependence]"),
        ("The latter value does not belong to \\eqref{eq:contract-c2}.",
         "This is outside the resource accounting of C1 and C2. Contract C3\nis asymptotic with $m\\ge2$ and has no value at this size."),
        ("when the optimal probabilities are irrational.",
         "for every $T\\ge2$: the optimal Bernoulli parameter\n$1-2^{-1/T}$ is irrational."),
        ("For the lower bound on error, use the neutral action and a\npoint-mass preparation,",
         "The spectral certificate uses the normal weighting of Lu--Man\n\\cite{lu}, with the multilinear normalization specified in the supplement.\nFor the lower bound on error, use the neutral action and a\npoint-mass preparation,"),
        ("The supplement proves optimality\namong all admissible schedules and constructs the paths.",
         "The archived analytic proof establishes optimality\namong all admissible schedules and constructs the paths; the supplement\nindexes this proof as FCL-054."),
        ("is minimizing, with boundary conventions detailed in the\nsupplement.",
         "is minimizing. The cases $b=0$, $k=0$, and $k=T-1$ are included\nin the compiled statement (G031)."),
        ("The matrix case $T=2$ also has a spectral description\nand equitable-block criteria. It is related to marginal\nand transport methods \\cite{gale,courtois}; parameters\nand the earlier result covering this subfamily are given\nin the supplement.",
         "For $T=2$, the relaxation with integer margins and its integer\nrealization are covered by the nonnegative symmetric-matrix results\nof Ben-Shimon, Eisner, and Hoory \\cite{bsh}, applied through the\nsymmetric block representation described in the supplement. We include\nthis matrix subfamily for completeness and claim no novelty for it.\nThe integral degree realization also uses marginal and transport\nmethods \\cite{gale,courtois}."),
        ("and a central integer tensor; persistence requires integer\ndegree slopes within that class.",
         "and a central integer tensor. When a fixed arithmetic progression is\nused, persistence requires its step times the rational layer-degree\nslopes to be integral; the slopes themselves need not be integers."),
        ("define the positive quadratic form", "define the positive semidefinite quadratic form"),
        ("from \\emph{actual integer slopes} of schedules within a\nclass, followed by centering.",
         "from \\emph{actual integer layer degrees} at a seed, followed by\ncentering. Integral increments are measured over the progression step."),
        ("Neither a sufficient or minimal period of $45$\nnor the same constant in incompatible classes\nis asserted.",
         "The supplement also proves the limit along the whole class\n$q\\equiv7\\pmod{45}$. We assert neither a sufficient period of $45$\nfor all other residues, nor minimality of a period, nor the same\nconstant in incompatible classes. The compatibility criterion here\nis intersection of classes; it does not assume $45\\mid P$."),
        ("the optimal constant and a joint witness can\nbe chosen in one real extension of $\\mathbb Q$",
         "the optimal constant is algebraic, and at least one optimal limiting\npair (potential and coupling) has all coordinates in the same\nreal extension of $\\mathbb Q$"),
        ("the optimal value\nand at least one optimal joint witness lie",
         "the limiting class constant\nand at least one optimal limiting pair (potential and coupling) lie"),
        ("This verdict determines neither\n$M(11,2,3)$ nor the exact gap size.",
         "This criterion alone determines neither\n$M(11,2,3)$ nor the exact gap size. The separate two-state, three-round\nclassification (FCL-059), indexed in the supplement, determines the value."),
        ("The\nthree-round degree-six result\nalready covers all admissible IG\nparameters, so it should not be\nlisted as open at that horizon.",
         "The three-round degree-six existence bound covers the stated\nadmissible IG/CP parameters; the analogous question remains open\nfor horizons $T\\ge4$."),
        ("Likewise, failure\nof a weaker divisibility test does not refute the\ncomplete criterion \\eqref{eq:integer-iff}.\n", ""),
    ]
    for before, after in corrections:
        main_text = replace_once(main_text, before, after)

    start = main_text.index("\\begin{theoreme}[Global existence by class]")
    end = main_text.index("\nThe correction to robust success follows", start)
    replacement = r"""\begin{theoreme}[Global existence by class]
\label{thm:global-classes}
\niv{A, L} There exist a radius $D\ge0$, a finite rational-lattice
profile family with $|\delta_{t,j}|\le D$, and a common positive
recovery period $P$, all chosen before the residue class or size
sequence. Every sufficiently large integer minimizer has a centered
profile in this family. For every $s<P$, the limit
\[
C_s=\lim_{\substack{q\to\infty\\q\equiv s\pmod P}}
q^3(M_q-\lambda_q)
\]
exists, is finite and nonnegative, and has the attained variational
description below. A period is called sufficient here when it has
the uniform profile-persistence and recovery properties used in this
construction; it is not claimed minimal. No unrestricted limit
across classes is inferred.
\end{theoreme}
\begin{proof}[Argument]
Eventual structure bounds all minimizing profiles in a single
rational lattice. A common recovery period is constructed before
the residue is selected. Integer minimizers themselves provide an
actual seed in each class. Compact extraction, the energy lower
bound and the regularized recovery argument below identify all
cluster values. The matrix exceptional format is treated by exact
minimum equality. These quantifiers match G037--G040.
\end{proof}

\begin{theoreme}[Closed-fiber variational limit]
\label{thm:classe}
\niv{A, L} Use $D$ and $P$ constructed in
Theorem~\ref{thm:global-classes}, and let $s<P$.
Let $\Delta_s$ consist of pairs $(h,\delta)$ in the finite family,
where $h$ selects exactly $r$ high indices in every mode and
$|\delta_{t,j}|\le D$, for which an actual central integer tensor
at some $q_0\ge2mT$, $q_0\equiv s\pmod P$, has orientation $h$
and centered layer-$k$ degrees $\delta$.
For this orientation let $\mathcal F_h$ be the \emph{closed}
fiber of all nonnegative $B$ of mass $m$, unit margins, support
in layers $k,k+1$, and the four limiting layer degrees above.
No integer recovery condition is imposed on $B$. Then
\[
q^3(M_q-\lambda_q)\longrightarrow C_s=
\min_{(h,\delta)\in\Delta_s}\min_{B\in\mathcal F_h}\Phi(B,\delta)
\quad(q\to\infty,\ q\equiv s\pmod P).
\]
The minimum is finite and attained, possibly by an irrational or
singular coupling that is not the slope of an integer affine ray.
Thus only the profile is required to be actually seeded; $B$ ranges
over its entire closed fiber. The energy is extended-valued as in
Proposition~\ref{prop:energie}. Every class for the constructed
period has a seed; an abstract congruent offset is not itself a seed.
\end{theoreme}
\begin{proof}[Argument]
Extract a subsequence of true integer minimizers with a fixed
orientation and profile and a limiting coupling in the closed
fiber. Testing fixed potentials in the variational expansion,
together with lower semicontinuity, gives the lower bound, including
singular limits. For the upper bound in regular formats, mix any
finite-energy $B$ with a strictly positive reference coupling,
approximate the mixture by positive rational couplings in the same
fiber, and recover each approximant from the class seed. Letting the
mixing parameter tend to zero gives the upper bound. The closed-domain
curvature estimate with a uniform cell floor is used on these positive
approximants, not at the singular target. The exceptional matrix format
uses exact recovery of the relaxed minimum. Compactness of the fiber,
lower semicontinuity and the finite seeded family give attainment.
A family merely converging to a singular $B$ need not recover
$\Phi(B,\delta)$: FCL-077 records such a failure. These steps are
compiled in G037--G040; they impose no direct ray recovery at the
minimizing irrational or singular coupling.
\end{proof}
"""
    main_text = main_text[:start] + replacement + main_text[end:]

    # English figure changes are layout/notation edits; exact fractions remain unchanged.
    fig_source = SESSION / "history/pre_independent_review/figures_english.tex"
    fig = fig_source.read_text()
    fig = replace_once(fig, "Only $Y_t$ returns to the tester; $S_t$ remains private and initializes the next round.",
                       "Only $Y_t$ returns to the tester; $S_t$ remains private and becomes the input state at the next round (state loop not drawn). Uppercase random variables have realized values $(a_t,o_t)$ in the transcript formulas.")
    fig = replace_once(fig, r"\put(116,15){\rule{11mm}{12mm}}", r"\put(112,15){\rule{19mm}{12mm}}")
    fig = replace_once(fig, r"\put(97,30){\rule{0.2pt}{16mm}}", r"\put(97,31.5){\rule{0.2pt}{14.5mm}}")
    fig = replace_once(fig, r"\put(97,30){\rule{4mm}{0.2pt}}", r"\put(97,31.5){\rule{4mm}{0.2pt}}")
    fig = replace_once(fig, r"\put(101,30){\makebox(0,0)[l]{$\scriptstyle\rightarrow$}}", r"\put(101,31.5){\makebox(0,0)[l]{$\scriptstyle\rightarrow$}}")
    old_blocks = re.findall(r"\\begin\{figure\}.*?\\end\{figure\}", fig_source.read_text(), re.S)
    new_blocks = re.findall(r"\\begin\{figure\}.*?\\end\{figure\}", fig, re.S)
    assert len(old_blocks) == len(new_blocks) == 4
    for before, after in zip(old_blocks, new_blocks):
        main_text = replace_once(main_text, before, after)

    supplement_text = supplement_source.read_text()
    supplement_text = replace_once(supplement_text,
        "The prior-art audit is retained without expansion: fifteen primary texts were read in targeted passages, and eight files remain partial or unverified.",
        "The combined targeted audit covers twenty-one distinct primary texts: fifteen inherited texts and six added texts, with four reread overlaps among ten additional consultations. Eight dossiers in the inherited audit remain partial or unverified.")
    supplement_text = replace_once(supplement_text,
        "The names below identify provenance and check material in the attached repository;",
        "The names below identify provenance and check material in the laboratory repository;")
    marker = "\\section*{Reading the claim catalogue}"
    supplement_text = replace_once(supplement_text, marker,
        marker + "\nEntries FCL-006 and FCL-052 use different resource accounting and\nare not invoked by the main text. Historical shorthand references such as\nBPR~14.16 in catalogue entries are not primary sources verified by this\nreview; the local analytic degree arguments are supplied separately.\n")

    outputs = {"main_english002.tex": main_text,
               "supplement_english005.tex": supplement_text,
               "figures_english002.tex": fig}
    if sys.argv[1:] == ["--verify"]:
        for name, text in outputs.items():
            assert (SESSION / "drafts" / name).read_text() == text, name
        print(json.dumps({"status": "PASS_INDEPENDENT_CORRECTIONS_REPLAY",
                          "draft_count": len(outputs), "new_mathematical_claims": False}))
        return
    assert not sys.argv[1:]
    for name, text in outputs.items():
        p = SESSION / "drafts" / name
        assert not p.exists(), p
        p.write_text(text)
    receipt = {"status": "DRAFT_EXISTING_SCOPE_CORRECTIONS_AFTER_INDEPENDENT_REVIEW",
               "review_response_sha256": hashlib.sha256((REPO / "experiments/claude_english_independent_review_20261014/response.md").read_bytes()).hexdigest(),
               "drafts_sha256": {name: hashlib.sha256(text.encode()).hexdigest() for name, text in outputs.items()},
               "new_mathematical_claims": False, "external_publication": False,
               "degree_appendices_pending": True}
    p = SESSION / "notes/independent_corrections_draft.json"
    assert not p.exists()
    p.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(receipt))


if __name__ == "__main__":
    main()

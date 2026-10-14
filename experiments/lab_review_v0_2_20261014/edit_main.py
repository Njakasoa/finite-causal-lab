"""Apply the version-0.2 corrections to main_v0_2.tex (copied verbatim from main_v0_1.tex).
Each replacement must match exactly once; the script refuses to write otherwise."""
import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text()
R = []
def r(a, b): R.append((a, b))

# Intro: prior art pointer
r(r"""The prior-art search was targeted rather than exhaustive
(Section~\ref{sec:methodes}); no priority claim is made.""",
r"""The prior-art search was targeted rather than exhaustive
(Section~\ref{sec:methodes}); no priority claim is made. The finite-state
setting with an external clock and an initial random draw is already
formulated in the literature on the memory cost of temporal correlations
\cite{bfk,kleinmann,vieira}; what is studied here is the robust
total-variation contract with an adversarially prepared label and its
integer-tensor value.""")

# Stability proof: remove pointer to nonexistent zero-weight treatment
r(r"""Marginalizing the states contracts TV. The supplement
details zero-weight histories and the precise Lean scope.""",
r"""Marginalizing the states contracts TV. Histories of probability
zero contribute nothing to either law. The compiled statement is
\texttt{preparation\_tv\_le} (supplement, Section~8).""")

# Seed scope reserves
r(r"""They do not assert a construction of the full
seed--trajectory measure or a general representation of updated
private memory. This is the scope of the available formalization.""",
r"""They do not assert a construction of the full
seed--trajectory measure or a general representation of updated
private memory. This is the scope of the available formalization;
there the seed space ranges over one fixed type universe and the
action alphabet carries measurable singletons.""")

# Prop bit: wording and attribution
r(r"""The rational infimum equals the real infimum but is not attained
for every $T\ge2$: the optimal Bernoulli parameter
$1-2^{-1/T}$ is irrational.""",
r"""The rational infimum equals the real infimum but is not attained
for any $T\ge2$: the optimal Bernoulli parameter
$1-2^{-1/T}$ is irrational. Through~\eqref{eq:c1-overlap}, the
value also follows from the description of the diagonal entries of
product laws in Kubjas--Rosen~\cite[Theorem~4.1]{kubjas}; the case
$T=2$ appears in~\cite{aaronson}.""")

# Theorem m+1: rename l to avoid clash with l=m-r
r(r"""for the others; let $\ell=\min(m,N)$.""", r"""for the others; let $\ell_N=\min(m,N)$.""")
r(r"""\lambda+\sum_{j:r_j>0}t_j^{-r_j}&=1+\ell .""", r"""\lambda+\sum_{j:r_j>0}t_j^{-r_j}&=1+\ell_N .""")

# Robust identity proof: references and T scope
r(r"""The spectral certificate uses the normal weighting of Lu--Man
\cite{lu}, with the multilinear normalization specified in the supplement.""",
r"""The spectral certificate uses the normal weighting of Lu--Man
\cite{lu}; for nonnegative multilinear forms on $\ell_T$ spheres see
also Friedland--Gaubert--Han~\cite{fgh}. The supplement writes the
normalization out for $T=3$; for general $T$ the compiled statement
is the reference.""")

# Prop static: zhang + FCL-053/054
r(r"""The path's spectral value gives
\eqref{eq:path}; inverting its threshold in $L$ gives
\eqref{eq:min-memory}. The archived analytic proof establishes optimality
among all admissible schedules and constructs the paths; the supplement
indexes this proof as FCL-054.""",
r"""The path's spectral value, computed with the
path result of Zhang--Li--Guo~\cite[Theorem~2]{zhang}, gives
\eqref{eq:path}; inverting its threshold in $L$ gives
\eqref{eq:min-memory}. The archived analytic proof establishes optimality
among all admissible schedules and constructs the paths; the supplement
indexes the path formula as FCL-053 and the memory threshold as FCL-054.""")

# BEH paragraph
r(r"""For $T=2$, the relaxation with integer margins and its integer
realization are covered by the nonnegative symmetric-matrix results
of Ben-Shimon, Eisner, and Hoory \cite{bsh}, applied through the
symmetric block representation described in the supplement. We include
this matrix subfamily for completeness and claim no novelty for it.""",
r"""For $T=2$, the symmetric block representation
$A\mapsto\bigl[\begin{smallmatrix}0&A\\A^{\mathsf T}&0\end{smallmatrix}\bigr]$
(supplement, Section~\ref{sec:prior} there) brings the relaxation with integer
margins under the nonnegative symmetric-matrix results of Ben-Shimon,
Eisner, and Hoory~\cite{bsh}, which yield the lower bound. Their
realization theorem concerns simple graphs and does not by itself cover
integer matrices with multiplicities; for $T=2$ the realization criterion
used here is Theorem~\ref{thm:atteinte}. We claim no novelty for the
matrix relaxation itself.""")

# Laplacian energy: c != 0
r(r"""\niv{A, L} For admissible $B,\delta$, the function""",
r"""\niv{A, L} For admissible $B,\delta$ (recall $c=g/V>0$; the
compiled dichotomy assumes $c\ne0$), the function""")

# Theorem instance: define E*, [X] for enclosure
r(r"""The constant in
Section~\ref{sec:C3} is
\[
C_s=\frac{2025}{524288}E^\ast,\qquad
3<E^\ast<4,\qquad
[\mathbb Q(E^\ast):\mathbb Q]=6.
\]""",
r"""The constant in
Section~\ref{sec:C3} is
\[
C_s=\frac{2025}{524288}E^\ast,\qquad
[\mathbb Q(E^\ast):\mathbb Q]=6,
\]
where $E^\ast=(2m/c^2)\,C_s$ with $c=45/128$, that is,
$E^\ast=\min\delta^{\mathsf T}(L_B|_U)^\dagger\delta$ over the seeded
profiles and closed fibers of Theorem~\ref{thm:classe}. The enclosure
$3<E^\ast<4$ is an exact rational check \niv{X} (supplement,
Appendix~A); it is not part of the compiled statement.""")

# Degree theorems: scope wrt C_s
r(r"""This bound applies to
the specified IG/CP regime, not to every
abstract quadratic minimax class.""",
r"""This bound applies to
the specified IG/CP regime, not to every
abstract quadratic minimax class. It is not asserted here that every
class $s$ of the period of Theorem~\ref{thm:global-classes} satisfies
these canonical-profile hypotheses; the bound applies to $C_s$ exactly
for the classes that do.""")
r(r"""in one real number field of degree at most six.
\end{theoreme}""",
r"""in one real number field of degree at most six. As for
Theorem~\ref{thm:32}, the bound concerns the classes satisfying these
hypotheses.
\end{theoreme}""")
r(r"""projected matrix variations to one rational parameter of rank at most
four.""",
r"""projected matrix variations to a one-parameter rational pencil whose
direction has rank at most four.""")

# Methods / prior art
r(r"""For C1, \cite{aaronson} covers the
earlier uniform-bit value, whereas
\cite{kubjas} studies a one-component
diagonal in a neighboring model.""",
r"""For C1, \cite{aaronson} covers the
uniform-bit value at $T=2$, and
Theorem~4.1 of \cite{kubjas}, on the
diagonal of product laws, yields
Proposition~\ref{prop:bit} for every $T$.""")
r(r"""These references locate specific
ingredients without proving the
full causal contract.""",
r"""These references locate specific
ingredients without proving the
full causal contract.

The closest framework is the study of
temporal correlations generated by
finite-state machines.
Budroni--Fagundes--Kleinmann~\cite{bfk}
define the memory cost of a sequence of
input--output correlations and separate
the cases without a clock, with an
external clock, and with initial
randomness; related work concerns the
memory cost of contextuality
\cite{kleinmann}, the maximal probability
of a sequence under a state budget
\cite{vieira}, temporal correlations of
dimension-bounded systems
\cite{hoffmann,spee,mao}, and temporal
correlations with sequential
communication \cite{brierley}. These works
do not treat a minimax total-variation
error against an adversarially prepared
label, nor the integer-tensor value,
the integrality criterion, or the
asymptotic class constants. Within the
targeted search, the candidate
contribution is therefore restricted to
these last items; it remains unestablished
as a priority claim.""")
for a, b in R:
    n = s.count(a)
    if n != 1:
        sys.exit(f"match count {n} for: {a[:80]!r}")
    s = s.replace(a, b)
p.write_text(s)
print(f"applied {len(R)} replacements")
# Second pass (applied separately after the first run): cross-document pointers by name.
# preparation_tv_le pointer -> \path{DegreeSix.GeneralCausal.preparation_tv_le}, subsection "Finite-horizon causal bridge (G041)";
# block-representation pointer -> section "Prior art and scope of the contribution".

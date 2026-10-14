"""Apply the version-0.2 corrections to supplement_v0_2.tex (copied verbatim from supplement_v0_1.tex).
Each replacement must match exactly once. The 262 catalogue entries are left verbatim (they must stay
identical to catalogue_english.json); reviewer notes on entries are added before the catalogue."""
import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text()
R = []
def r(a, b): R.append((a, b))

# --- Provenance: version note
r(r"""The supporting first-party proof notes and Lean sources are included in
\path{manuscripts/lab_review/review_material_v0_1.zip}. This is local review
material, not a preconfigured Lean dependency environment.""",
r"""The supporting first-party proof notes and Lean sources are included in
\path{manuscripts/lab_review/review_material_v0_1.zip}. This is local review
material, not a preconfigured Lean dependency environment. That archive
belongs to version~0.1 and has not been rebuilt for this version.
\par
Version~0.2 incorporates the corrections of the independent local review
\path{experiments/independent_review_opus_20261014/REPORT.md}.
It adds no new theorem and no new formalization. It completes the
exposition of Proposition~\ref{prop:PB} and of the two degree-bound
appendices, separates exact checks from compiled statements where they
had been merged, adds the literature on temporal correlations with bounded
memory, and corrects bibliographic data. The 262 catalogue entries are
reproduced verbatim; reviewer notes on some of them precede the catalogue.""")

# --- Prop 1.2: order of the positivity gain
r(r"""Positivity of the maximizer follows from connectedness: adding $\eta$ to zero coordinates contributes a term of order $\eta^k$, $k<3$, against a normalization cost of $O(\eta^3)$.""",
r"""Positivity of the maximizer follows from connectedness: adding $\eta$ to all zero coordinates, some edge contains both a zero and a positive coordinate, so the polynomial gains a positive term of order $\eta^j$ with $1\le j\le2$, against a normalization cost of $O(\eta^3)$.""")

# --- P0 versus the Lean period; lattice justification
r(r"""In each residue class $s$ modulo the sufficient period $P_0=2700$, the normalized gap has limit""",
r"""In each residue class $s$ modulo the period $P_0=2700$ used for this instance, the normalized gap has limit""")
r(r"""Every profile in this finite set is eventually realizable by~\eqref{eq:CP}. The denominator $90=\lcm(18,30)$ is convenient; the congruences exclude the extra lattice points. This period is not claimed to be minimal.""",
r"""Every profile in this finite set is eventually realizable by~\eqref{eq:CP}. The lattice $(1/45)\mathbb Z$ of Lemma~\ref{lem:near} would suffice; the denominator $90$ is merely convenient, and the congruences exclude the extra lattice points. The period $P_0$ is not claimed to be minimal, and it is distinct from the period $P$ constructed by the general terminal in Section~\ref{sec:d6-class-constant}.""")

# --- PB: details and compiled reference
r(r"""Integer realization conditions are preserved by balancing and by the return; in our instance, the seed and increment described below also verify them directly. Dilation is a comparison device and adds no memory to the final simulator.
\end{proof}""",
r"""Integer realization conditions are preserved by balancing and by the return; in our instance, the seed and increment described below also verify them directly. Dilation is a comparison device and adds no memory to the final simulator.
\end{proof}

\begin{remark}[Details of the balancing argument, and its compiled form]\label{rem:PB-details}
Three steps of the preceding proof are stated briefly; we make them explicit.
\emph{(i) Domain of the potential.} In $\Psi$ the potential $x$ ranges over all real category vectors, without centering, so the domain does not depend on $n$. This gives the same supremum as centered potentials. Indeed, write $x=y+c$ with $c_t$ constant in mode $t$ and $\sum_\tau n_{t,\tau}y_{t,\tau}=0$. In each mode the total category margin of $\beta$ equals $n_{t,\tau}$ and the total mass is $16$, and the charges satisfy $\sum_\tau n_{t,\tau}\dd_\tau=0$. Hence the cross terms between $y$ and $c$ vanish, and the part in $c$ equals $-48\sum_tc_t^2+16(\sum_tc_t)^2\le0$ by Cauchy--Schwarz. The supremum is therefore attained with $c=0$.
\emph{(ii) Symmetry.} The margin constraints, side counts and charges are the same in every mode, so the constraint polytope and $\widehat F$ are invariant under permutations of the three modes. Mixing two population rows with this permutation is therefore admissible.
\emph{(iii) Return.} The statement that the balanced clone profile is a repetition $J_s\eta$ is asserted above, but its divisibility argument is abbreviated. The conclusion of the proposition does not rest on this abbreviation alone. The compiled theorem \path{DegreeSix.Balancing.physical_global_pb} (G003; general form G028) proves $E_*\le F(B,\dd)$, as an extended real, for every profile satisfying the integer degree conditions of the class (natural first-layer degrees within the total margins, mode centering and global high centering) and every feasible coupling $B$. It assumes no symmetry, accessibility, positive rank or finite energy. Together with the certificate of Section~\ref{sec:certificate}, this is the assertion of Proposition~\ref{prop:PB}.
\end{remark}""")

# --- Congruences in a direct form
r(r"""\[
 4q\equiv28\pmod {18},\qquad 2q\equiv14\pmod {30},
\]
that is, $q\equiv7\pmod {45}$.""",
r"""\[
 2q-10\equiv4\pmod 9,\qquad q-5\equiv2\pmod {15},
\]
that is, $q\equiv7\pmod {45}$.""")

# --- epsilon_D
r(r"""where $\epsilon_D>0$ is defined in Theorem~\ref{thm:height}.""",
r"""where $\epsilon_D>0$ denotes the constant $\epsilon_N$ of Theorem~\ref{thm:height} with $N=D$.""")

# --- Prior art: new paragraphs
r(r"""\paragraph{Continuous optimization and symmetry.}""",
r"""\paragraph{The symmetric block representation for two rounds.}
For $T=2$ and $A\in\N^{m\times m}$ with $\sum A_{ij}=n$, the matrix
$B=\bigl[\begin{smallmatrix}0&A\\A\tr&0\end{smallmatrix}\bigr]$ is symmetric
and nonnegative, with integer row sums equal to the row and column sums of $A$,
total sum $2n$, and spectral radius $\rho(B)=\|A\|_2$. It belongs to the
class of~\cite{bsh}, whose relaxation also allows real weights, loops and
nonbipartite supports; their Theorems~1.4--1.5 therefore give a lower bound
for $M(n,m,2)$ without first proving that integer minimizers have balanced
margins. Equality is attained with a bipartite minimizer, which must be
chosen separately. The realization theorem of~\cite{bsh}, Theorem~1.6,
concerns simple graphs: its capacity conditions do not apply to integer
matrices with multiplicities. For $T=2$ the realization criterion used in
the companion article is its own integer-attainment theorem.

\paragraph{The multilinear norm.}
Friedland--Gaubert--Han~\cite{fgh}, Theorem~1.1, treat nonnegative
multilinear forms on products of $\ell_{p}$ spheres, including positivity
and uniqueness of the maximizer under a connectivity condition. With all
exponents equal to $T$ this is the norm used here.

\paragraph{Temporal correlations with bounded memory.}
Budroni--Fagundes--Kleinmann~\cite{bfk} define the memory cost of a
sequence of input--output correlations produced by a finite-state machine,
and distinguish machines without a clock, with an external clock, and with
initial randomness. Earlier and related work concerns the memory cost of
contextuality~\cite{kleinmann}, the maximal probability of a sequence under
a state budget~\cite{vieira}, dimension-bounded temporal
correlations~\cite{hoffmann,spee,mao}, and sequential communication with a
clock~\cite{brierley}. These texts formulate the finite-state framework;
they do not treat the robust total-variation error against an adversarially
prepared label, the integer-tensor value, or the class constants studied
here.

\paragraph{Fixed preparations and composition.}
For the fixed-preparation contract of the companion article,
Kubjas--Rosen~\cite{kubjas}, Theorem~4.1, describe the diagonal entries of
product laws, which gives the uniform-bit value for every $T$; the case
$T=2$ appears in~\cite{aaronson}. Hidden Markov conventions follow
\cite{glasser}. Composition and indistinguishability arguments are compared
with~\cite{maurer,vaudenay}. The path formula of the static/dynamic memory
proposition uses Theorem~2 of~\cite{zhang}.

\paragraph{Continuous optimization and symmetry.}""")

# --- Appendix A upper bound written directly
r(r"""\frac{1504068798217825979}{5\cdot10^{17}}.""", r"""\frac{3008137596435651958}{10^{18}}.""")

# --- D6 class proposition: success notation and natural witness vs actual seed
r(r"""\begin{align*}
 q_n^3(M_{q_n}-\lambda_{q_n})&\longrightarrow C,\\
 q_n^4(1-s_{q_n}/\lambda_{q_n}^{-3})&\longrightarrow3C,\\
 q_n^7(\lambda_{q_n}^{-3}-s_{q_n})&\longrightarrow3C.
\end{align*}
Here $s_q=M_q^{-3}$ is the actual optimized robust success.""",
r"""\begin{align*}
 q_n^3(M_{q_n}-\lambda_{q_n})&\longrightarrow C,\\
 q_n^4(1-\sigma_{q_n}/\lambda_{q_n}^{-3})&\longrightarrow3C,\\
 q_n^7(\lambda_{q_n}^{-3}-\sigma_{q_n})&\longrightarrow3C.
\end{align*}
Here $\sigma_q=M_q^{-3}$ is the actual optimized robust success (written $s_q$ in Section~\ref{sec:main}; the letter $s$ denotes the class here).""")
r(r"""No identity is asserted for an incompatible class, or among all classes.""",
r"""A natural witness in~\eqref{eq:compatible-class} yields an actual seed in the sense of the companion article: the progression $q_0+45Pn$ contains arbitrarily large sizes, at which~\eqref{eq:CP} provides a central integer tensor with the canonical profile. No identity is asserted for an incompatible class, or among all classes.""")

# --- Reading note: reviewer notes on entries
r(r"""Entries FCL-006 and FCL-052 use different resource accounting and
are not invoked by the main text.""",
r"""Entries FCL-006 and FCL-052 use different resource accounting and
are not invoked by the main text. Entry FCL-036 (a persistent seed shared
by encoder and transducer, outside the state budget) is also a different
resource class; the main text invokes it only for comparison, in its
remark on contract and resource dependence.""")
r(r"""FCL-003 and FCL-007 are refuted conjectures. A finite search is not a general impossibility proof.""",
r"""FCL-003 and FCL-007 are refuted conjectures; FCL-055 also refutes a conjecture (repetition of an optimal two-round pair). A finite search is not a general impossibility proof.

\paragraph{Reviewer notes on individual entries (version 0.2).}
The entries below are reproduced verbatim; these notes qualify their reading.
\emph{FCL-062.} Its status text states that the historical open-bridge wording is superseded by G032 and G041; the French registry entry still carries the older ``partial'' wording.
\emph{FCL-077.} The value $27/320$ is the limit along an explicit, non-minimizing direct-sum family. In the class $m=4$, $T=3$, $r=2$, $q\equiv1\pmod3$ both GH divisibilities hold ($k=1$, $a=2q-2$), so the class constant $C_s$ is $0$; the entry illustrates that finite $\Phi$ does not force local equality, not a positive class constant.
\emph{FCL-233.} The degree-$12$ bound concerns aligned optima of the fixed CT29 potential ($m=9$, $T=3$, $r=4$, so $k=1$, $h=3$ and $rf_H=8/3\notin\mathbb Z$). In that class the existential bound of FCL-180 already gives degree at most six for one optimal pair; the two statements have different quantifiers. The same remark applies to the bounds quoted in FCL-242 and FCL-254.""")

# --- Appendix M: remove leftover editorial comment, make dependencies explicit
r(r"""% Proposed insert for the English technical supplement.  This is prose and
% equations only: it adds no theorem or proof environment to the manuscript.
% Source notes: proofs/universal_degree_thirty_two.md (DG54/Q54) and
% proofs/universal_algebraic_witnesses.md (JT55/UW55), with CS as cited below.
""", "")
r(r"""concerns an arbitrary unseeded integer family, a horizon growing with $q$, or an
exactly optimal finite-$q$ kernel.""",
r"""concerns an arbitrary unseeded integer family, a horizon growing with $q$, or an
exactly optimal finite-$q$ kernel. Source notes:
\path{proofs/universal_degree_thirty_two.md} (FCL-222, FCL-223) and
\path{proofs/universal_algebraic_witnesses.md} (FCL-224, FCL-225).
Dependencies are cited by identifier: PB is FCL-140 (compiled for eventual
CP classes in G028), UD is FCL-141, and the support reduction CS is
FCL-146/147 (analytic proof with exact checks, not compiled).
\par
\emph{Scope with respect to the class constants of the article.} The bound
applies to the class constant $C_s$ of the companion article's global
existence theorem whenever the class satisfies the canonical-profile, seed
and step-integrality hypotheses above. It is not asserted here that every
class of the constructed period satisfies them.""")
r(r"""For a fixed canonical profile, the PB and UD reductions have at most
$g\leq2$ mode groups and at most four nonempty categories in each group.""",
r"""For a fixed canonical profile, the PB and UD reductions have at most
$g\leq2$ mode groups and at most four nonempty categories in each group.
The bound $g\le2$ comes from PB: in each mode the number of marked high
states equals $\lfloor rf_H\rfloor$ or $\lceil rf_H\rceil$. The
restriction to invariant potentials and couplings is justified by averaging
over the stabilizer of the profile (permutations of indices within a
category and of modes within a group): the dual objective is concave and
invariant, and $u\mapsto u\tr L_Bu$ is linear in $B$.""")
r(r"""The reference coupling $B_0$
from IG/UD is positive definite on the gauge quotient outside the
already-null exceptional case; hence $Q(u)\geq a\|u\|^2$ for some
$a>0$.""",
r"""The reference coupling $B_0$
from IG/UD has a connected support graph, hence is positive definite on
the gauge quotient, outside the already-null exceptional case $T=2$,
$r=m/2$, where one layer has zero limiting mass and the support splits
into two components. Hence $Q(u)\geq a\|u\|^2$ for some $a>0$.""")
r(r"""choose rational positive-definite quadratics $g_i$ which are jointly
generic for every possible active subset.  Such a choice exists: the
generic conditions for the equality-critical systems are a finite
intersection of nonempty Zariski-open sets, and this intersection meets
the nonempty Euclidean-open set of positive-definite Hessians.""",
r"""choose rational positive-definite quadratics $g_i$ which are jointly
generic for every possible active subset $S=\{i_0,\ldots,i_a\}$. Generic
here means three conditions on the differences
$f_{i_j}-f_{i_0}$ and the objective $f_{i_0}$: (G1) if $a>k$, the differences
have no common zero; (G2) if $a\le k$, the equality-constrained KKT system
is zero-dimensional and reduced, with exactly $N_a$ complex solutions
\cite[Theorem~2.2]{nr}; (G3) the gradients of the differences are linearly
independent at their common zeros (LICQ). Passing to differences is an
invertible linear change of the data, so genericity transfers. Such a choice exists: these
conditions are a finite intersection of nonempty Zariski-open sets, and this
intersection meets the nonempty Euclidean-open set of positive-definite
Hessians, which contains rational points.""")
r(r"""After excluding finitely many further bad specializations, this
identity holds along the rational parameter line.""",
r"""After excluding finitely many further bad specializations, this
identity holds along the rational parameter line: a Gr\"obner basis of the
critical ideal over $\mathbb Q(\varepsilon)$ has finitely many nonzero
rational functions as leading coefficients and denominators, and outside
their zeros and poles specialization preserves the basis, the dimension
$N_a$ of the quotient algebra, and the characteristic polynomial.""")

# --- Appendix N: dependencies, transport derivation, signs, layer 2, absent categories, missing step
r(r"""The dependencies PB, MC, RC, CM, GM-ext, CG, RP, and EP retain the scope
stated in their own technical notes.""",
r"""The dependencies PB, MC, RC, CM, GM-ext, CG, RP, and EP retain the scope
stated in their own technical notes. By catalogue identifier: PB is
FCL-140, GM-ext FCL-133, CG FCL-076/079, RP and EP FCL-139 and FCL-145,
the contrast bounds behind MC FCL-165, RC.1 FCL-169, RC.2 FCL-170, CM
FCL-161/162, CS FCL-146/147, FD FCL-177/178, AW FCL-179, and the
three-round corollary FCL-180.""")
r(r"""The common type contrast and mode constants are radical directions of
the transport variations.  These coordinates do not discard the true
energy space $U$ or its linear charge term $\delta\cdot p$.""",
r"""The common type contrast and mode constants are radical directions of
the transport variations.  These coordinates do not discard the true
energy space $U$ or its linear charge term $\delta\cdot p$. The signs
$x,z,u,w\ge0$, for the contrasts that are defined, come from the global
contrast bounds MC (FCL-165): at the global category-invariant potential,
every defined contrast lies in $[0,1/(T-1)]$.

\emph{Origin of the transport columns and costs.} For a cell $e$, let $P_e$ be
the sum of the three pairwise products of its potentials. Since
$(\sum_{v\in e}p_v)^2=\sum_{v\in e}p_v^2+2P_e$ and the first sum is fixed by
the margins, minimizing $\sum_eB_eP_e$ at fixed margins is equivalent to
maximizing $p\tr L_Bp$. The transports of the active face of the energy dual
are therefore the minimizers of this cost, layer by layer. A layer-one cell
has exactly one high coordinate. If its $S$ coordinate is low, one $A$ mode
is high and the other low; the column is indexed by $(I,J,K)\in\{0,1\}^3$,
the marks of the low $A$ vertex, the high $A$ vertex and the low $S$ vertex.
If its $S$ coordinate is high, both $A$ coordinates are low; the column is
indexed by $(n,L)$, the number $n$ of marked low $A$ vertices and the mark
$L$ of the high $S$ vertex. The margin functionals are
$c_l+\pi I+\kappa J+\rho K$ and $c_h+\pi n+\theta L$, of total rank six.
Subtracting these margin terms and absorbing $xyI$ gives the costs below.""")
r(r"""condition $z\geq\max(x,w)$ in layer two.""",
r"""condition $z\geq\max(x,w)$ in layer two. Precisely, layer two is the
image of layer one under the formal exchange of the two types, which acts
on the moment coordinates by $(x,y,z,u,w)\mapsto(z,-y,x,w,u)$; this is an
identity between moment variations, not an assertion about another
arithmetic class.""")
r(r"""Thus the reduction covers the
\emph{whole active face}; it is not inferred from a finite list of four
later support cards.""",
r"""Thus the reduction covers the
\emph{whole active face}; it is not inferred from a finite list of four
later support cards.

\emph{Absent categories.} If $A$ has at most three occupied categories,
RC.2 (FCL-170) gives rationality directly. Otherwise $A$ has its four
categories. If a category of $S$ is absent, delete its columns; no new
minimal circuit is created. Assigning to the absent category the potential
of the other category of its type gives $u=0$ or $w=0$; this auxiliary
coordinate is not claimed to be a physical contrast. Every retained circuit
is one of the classified circuits, and the column comparisons used for its
exclusion involve only categories present in that circuit. Both types have
positive populations in this regime.""")
r(r"""minimizer $\theta_*$, the stationary solutions form the affine space
$q(\theta_*)+H$, where $H$ is the common rational kernel and $QH=0$.""",
r"""minimizer $\theta_*$, the stationary solutions form the affine space
$q(\theta_*)+H$, where $H$ is the common rational kernel and $QH=0$.
This space contains $p^*$. Indeed, $R$ is convex in $\theta$, being a
supremum of functions affine in $\theta$, and it is a nonconstant rational
function, so its minimizer on the interval is unique. The global
primal optimizer in $F$, which is stationary at $p^*$, therefore
corresponds to the parameter $\theta_*$, and $p^*$ is a stationary solution
at $\theta_*$. The same argument applies at an endpoint.""")

for a, b in R:
    n = s.count(a)
    if n != 1:
        sys.exit(f"match count {n} for: {a[:90]!r}")
    s = s.replace(a, b)
p.write_text(s)
print(f"applied {len(R)} replacements")

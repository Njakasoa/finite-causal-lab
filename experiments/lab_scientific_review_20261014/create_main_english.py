#!/usr/bin/env python3
"""Rebuild the reviewed English article from pinned French and figure sources.

Only prose is translated. The equation labels, mathematical claims, and
historical French source remain available for a line-by-line audit.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "drafts/main006.tex"
FIGURES = HERE / "figures/figures_english.tex"
OUTPUT = HERE / "drafts/main_english001.tex"
SOURCE_SHA = "9eed92d4fc96437eb2fa31ec0b7976d622090b52959d1fe39cabb8982abb32e4"
FIGURES_SHA = "85206cf9669c5cb7d103a7a05e857156cedbe255985a2355fbe83a063871c3f4"
assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == SOURCE_SHA
assert hashlib.sha256(FIGURES.read_bytes()).hexdigest() == FIGURES_SHA
blocks = SOURCE.read_text(encoding="utf-8").split("\n\n")
assert len(blocks) == 63
T: dict[int, str] = {}

T[0] = r"""
\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{amsmath,amssymb,amsthm,booktabs,microtype}
\usepackage{hyperref}
\usepackage[a4paper,margin=30mm]{geometry}
\DeclareFontShape{T1}{lmr}{m}{sc}{<->ssub*lmr/m/n}{}
\linespread{1.25}
\setlength{\emergencystretch}{1em}
\setlength{\parskip}{0.35em}
\setlength{\parindent}{1.2em}
\allowdisplaybreaks
\renewcommand{\labelitemi}{$\bullet$}
\hypersetup{hidelinks}
\theoremstyle{plain}
\newtheorem{theoreme}{Theorem}[section]
\newtheorem{proposition}[theoreme]{Proposition}
\newtheorem{lemme}[theoreme]{Lemma}
\newtheorem{corollaire}[theoreme]{Corollary}
\theoremstyle{definition}
\newtheorem{definition}[theoreme]{Definition}
\newtheorem{exemple}[theoreme]{Example}
\theoremstyle{remark}
\newtheorem{remarque}[theoreme]{Remark}
\newcommand{\TV}{\operatorname{TV}}
\newcommand{\Lab}{\mathsf{L}}
\newcommand{\Act}{\mathsf{A}}
\newcommand{\Obs}{\mathsf{O}}
\newcommand{\Sta}{\mathsf{S}}
\newcommand{\N}{\mathbb{N}}
\newcommand{\R}{\mathbb{R}}
\newcommand{\ceil}[1]{\left\lceil#1\right\rceil}
\newcommand{\floor}[1]{\left\lfloor#1\right\rfloor}
\newcommand{\nT}[1]{\left\lVert#1\right\rVert_T}
\newcommand{\niv}[1]{\textup{\small[#1]}}
\title{Finite Memory and Causal Simulation of a Labelled Source:\\
Exact Values, Integrality Gaps, and Algebraic Boundaries}
\author{}
\date{}
\begin{document}
\maketitle
\begin{abstract}
We study the simulation of a source that retains one of $n$ labels and
responds to an adaptive tester for $T$ rounds. The simulator reads the
label only at initialization, then retains at most $m$ states and uses an
external clock. We distinguish three contracts: approximation of a
diagonal law under a fixed preparation; robust minimax simulation by a
single machine for all preparations and policies; and the asymptotic
integrality gap when $n=mq+r$ and $q$ grows within a congruence class.
Under the robust contract, the error is $1-M(n,m,T)^{-T}$, where $M$ is
the minimum of a multilinear norm over integer tensors. A relaxation
with integer marginals has an explicit value and a complete criterion
for integer attainment. In realizable classes, the gap of order
$q^{-3}$ converges to a quadratic Laplacian energy. One three-round
class has a constant of algebraic degree exactly six. Four rational
applications illustrate an optimal machine, two integrality verdicts,
a memory budget, and a perturbation guarantee. We distinguish analytic
proofs, exact finite checks, and compiled formalization, without
claiming priority from a targeted prior-art review.
\end{abstract}
"""

T[1] = r"""\section{Introduction}"""

T[2] = r"""
An ideal source holds a label $i$ in a finite set $\Lab$ of size $n$.
At each round it answers an action with an observation determined by
$i$; a neutral action simply reads $i$ again. We seek to emulate this
source with a machine that reads $i$ only once and thereafter has only
$m$ private memory states, an external clock, and fresh random draws.
How much memory is required for the law of the resulting transcripts
to remain close to that of the ideal source against \emph{every}
adaptive tester?
"""

T[3] = r"""
The answer depends critically on the contract: is the label
preparation fixed or chosen adversarially, is the machine selected
before or after the policy, and is a persistent random seed supplied
outside the memory budget? This article makes these distinctions
explicit. We separate three contracts (Section~\ref{sec:contrats})
and show, even in the smallest instance, that they have different
values (Remark~\ref{rem:trois-valeurs}).
"""

T[4] = r"""
\paragraph{Results assembled here.}
\begin{itemize}
\item Under the robust contract, the minimax error is exactly $1-M^{-T}$,
  where $M=M(n,m,T)$ minimizes a multilinear norm over integer tensors
  (Theorem~\ref{thm:identite}). The identity persists under state padding,
  measurable tester randomization, and rational approximation
  (Proposition~\ref{prop:robustesse}).
\item The relaxation to real cells with integer marginals has an explicit
  value $\lambda$, a description of \emph{all} its minimizers
  (Theorem~\ref{thm:relaxation}), and an arithmetic criterion for integer
  attainment (Theorem~\ref{thm:atteinte}).
\item For fixed $(m,T,r)$, $q^3(M-\lambda)$ converges on each class of
  a sufficient period to a constant $C_s$
  (Theorem~\ref{thm:global-classes}). In classes identified by an integer
  seed and realizable profiles, this constant minimizes a Laplacian
  energy (Theorem~\ref{thm:classe}); for one reference instance it has
  algebraic degree exactly $6$ (Theorem~\ref{thm:instance}).
\item Algebraic-degree bounds, arithmetic obstructions, and
  counterexamples delimit the current results
  (Section~\ref{sec:frontieres}).
\end{itemize}
We also collect results for the fixed-preparation contract
(Section~\ref{sec:C1}) and general causal tools
(Section~\ref{sec:outils}). Several of the latter are classical or
expected and are presented without a priority claim.
"""

T[5] = r"""
\paragraph{Validation and prior art.}
Each statement carries a validation level (Section~\ref{sec:niveaux}).
The prior-art search was targeted rather than exhaustive
(Section~\ref{sec:methodes}); no priority claim is made. Detailed
proofs, certificates, and the correspondence with formalized
statements are gathered in the technical dossier described in
Section~\ref{sec:niveaux}.
"""

T[6] = ""

T[7] = r"""
\section{Causal framework and three contracts}\label{sec:contrats}
\subsection{Interface and the law being compared}
Let $\Lab=\{1,\ldots,n\}$ be the label set, $\Act$ a finite action
alphabet, $\Obs=\Lab$, and $R:\Lab\times\Act\to\Lab$ the ideal
response. A neutral action $a_0$ satisfies $R(i,a_0)=i$.
The preparation $\rho\in\Delta(\Lab)$ is chosen before play.
The encoder $E(s_0\mid i)$ reads the label only once and initializes
a state $s_0\in\Sta$, with $|\Sta|\le m$. Thereafter the machine has
neither an accessible copy of the label nor a shared persistent seed
outside $\Sta$. At round $t$, the tester selects $a_t$ according to
$\pi_t(\cdot\mid h_{t-1})$; the joint kernel
$Q_t(o_t,s_t\mid s_{t-1},a_t)$ then draws an observation and the next
state. The action precedes the observation, the clock $t$ is external,
and draws from each kernel row are fresh. Behavioral policies have
perfect recall and may depend on the entire transcript
$h_{t-1}=((a_1,o_1),\ldots,(a_{t-1},o_{t-1}))$.
"""

T[8] = r"""
The machine's \emph{marginal} transcript law is
\begin{equation}\label{eq:law-machine}
P_{\rho,\pi}^{E,Q}(h_T)=
\sum_{i,s_0,\ldots,s_T}\rho(i)E(s_0\mid i)
\prod_{t=1}^{T}\pi_t(a_t\mid h_{t-1})
Q_t(o_t,s_t\mid s_{t-1},a_t).
\end{equation}
The ideal law is
\begin{equation}\label{eq:law-ideal}
P_{\rho,\pi}^{\star}(h_T)=
\sum_i\rho(i)\prod_{t=1}^{T}
\pi_t(a_t\mid h_{t-1})\mathbf1_{\{o_t=R(i,a_t)\}}.
\end{equation}
The hidden label is summed out in both laws. The joint law of
$(i,h_T)$ can be useful in a proof for a point-mass preparation,
but it is not the law compared under the contract below.
Total variation is
$\TV(P,Q)=\frac12\sum_h|P(h)-Q(h)|$.
"""

T[10] = r"""
\subsection{Fixed preparation, robustness, and class limits}
Under contract C1, a law $p$ on $\Lab$ is fixed and known when the
simulator is selected. Its initial state law is free but is not encoded
conditionally on a hidden label. With no actions, the target is
$\Delta_p^{(T)}=\sum_i p_i\delta_{(i,\ldots,i)}$.
The machine emits a law $\mu$ to be compared with this target. It does
not read a hidden label at every round; doing so would change the
contract.
"""

T[11] = r"""
Under contract C2, the \emph{same} machine is selected before the
preparation and policy. The robust error is
\begin{equation}\label{eq:contract-c2}
\varepsilon^\star(n,m,T)=
\inf_{\substack{E,Q\\|\Sta|\le m}}
\sup_{\rho\in\Delta(\Lab)}
\sup_{\pi\text{ causal}}
\TV(P_{\rho,\pi}^{E,Q},P_{\rho,\pi}^{\star}).
\end{equation}
The budget means at most $m$ states. Policies may be adaptive; any
private seed they use is independent of the preparation and the
machine.
"""

T[12] = r"""
Under contract C3, $m,T\ge2$ and $0<r<m$ are fixed,
$n=mq+r$, and $q\to\infty$ within a specified congruence class.
Limits in $m$, $T$, and $q$ are not interchanged.
"""

T[13] = r"""
\begin{remarque}[Three contracts, three values]\label{rem:trois-valeurs}
For $n=2,m=1,T=2$, the C1 error for a uniform bit is
$\sqrt2-1$, whereas the robust C2 error is $3/4$.
If a persistent seed shared by the encoder and transducer is supplied
outside the budget, a different resource class gives $1/2$.
The latter value does not belong to \eqref{eq:contract-c2}.
\end{remarque}
"""

T[14] = r"""
\subsection{Validation levels}\label{sec:niveaux}
The marker \niv{A} denotes a written analytic proof;
\niv{X}, an exact finite check; \niv{L}, a statement whose
mathematical scope matches a compiled Lean formalization;
and \niv{Lp}, only a partial formalization. Checking instances
does not establish universal quantifiers. The laboratory's
validation milestones are not a count of independently formalized
claims. The companion PDF supplement contains, in particular,
the degree-six instance proofs and a catalogue of historical
statements. Other local analytic proofs, especially those for C1,
are included in the archive of technical notes. Together these
materials form the technical dossier.
"""

T[15] = r"""
\section{General causal tools}\label{sec:outils}
\begin{proposition}[Contraction and stability]\label{prop:composition}
\niv{A, L} Consider two machines on the same finite alphabets
$\Lab,\Act,\Obs$ and the same aligned state set $\Sta$.
If every encoder row has TV distance at most $\alpha$ and every
\emph{joint} observation--next-state row has TV distance at most
$\beta$, then for every common preparation and behavioral policy,
\begin{equation}\label{eq:stability}
\TV(P_{\rho,\pi}^{E,Q},P_{\rho,\pi}^{\widetilde E,\widetilde Q})
\le\alpha+T\beta.
\end{equation}
The sharper analytic bound
$1-(1-\eta)\prod_t(1-\epsilon_t)$ follows from local errors
$\eta,\epsilon_t$; no general Lean scope is claimed for this
multiplicative variant.
\end{proposition}
\begin{proof}[Argument]
Couple the initial states under the same label. As long as the two
histories agree, make the same action choice and couple the pairs
$(o_t,s_t)$. The probability of a first disagreement is bounded by
the displayed sum, or by the product when survival probabilities
are retained. Marginalizing the states contracts TV. The supplement
details zero-weight histories and the precise Lean scope.
\end{proof}
"""

T[16] = r"""
A policy with an initial private seed is represented by a random
variable $U$ independent of the preparation and machine, together
with a measurable contingent table $(U,h_{t-1})\mapsto a_t$.
The \emph{same} seed is used when comparing the source and the
machine. Conditional bounds, integrated over $U$, apply to marginal
transcript laws. They do not assert a construction of the full
seed--trajectory measure or a general representation of updated
private memory. This is the scope of the available formalization.
"""

T[17] = r"""
\begin{proposition}[Conditioning]\label{prop:cond}
\niv{A} If $\TV(P,Q)\le\delta$ and $P(F),Q(F)>0$, then
$\TV(P(\cdot\mid F),Q(\cdot\mid F))
\le\delta/\max\{P(F),Q(F)\}$.
\end{proposition}
\begin{proof}[Argument]
Suppose $b=Q(F)\ge a=P(F)$. The overlap of $P$ and $Q$ on $F$
is at least $b-\delta$, because their overlap on $F^c$ is at most
$1-b$. Moreover,
$\min\{P(x)/a,Q(x)/b\}\ge\min\{P(x),Q(x)\}/b$
for $x\in F$. Thus the conditional overlap is at least
$1-\delta/b$. The case $a\ge b$ is symmetric.
\end{proof}
"""

T[18] = r"""
\section{Contract C1: fixed preparation}\label{sec:C1}
The target is the diagonal law $\Delta_p^{(T)}$, and the simulator
is a hidden Markov chain with $m$ states. Its initial law $\mu_0$
is free; subsequently the joint kernels $K_t(o,s'\mid s)$ may
depend on time. Fixed latent memory is a distinct subclass,
with laws $\sum_{j=1}^{m}\omega_j\prod_{t=1}^{T}p_{j,t}(o_t)$:
state $j$ is drawn once and never updated. Write $\mu$ for the
emitted law of either class, chosen for the fixed $p$. The overlap
identity
\begin{equation}\label{eq:c1-overlap}
\TV(\mu,\Delta_p^{(T)})
=1-\sum_i\min\{\mu(i,\ldots,i),p_i\}
\end{equation}
follows immediately from
$\TV(P,Q)=1-\sum_x\min\{P(x),Q(x)\}$.
Optimization over admissible hidden Markov models comes after this
identity; it does not grant access to the hidden label during emission.
"""

T[19] = r"""
\begin{proposition}[Uniform bit]\label{prop:bit}
\niv{A} For a uniform bit and a memoryless machine ($m=1$),
$T\ge2$, the minimum real error is
$\frac12-(1-2^{-1/T})^T$; it equals $\sqrt2-1$ when $T=2$.
The rational infimum equals the real infimum but is not attained
when the optimal probabilities are irrational.
\end{proposition}
\begin{proof}[Argument]
The overlap in \eqref{eq:c1-overlap} depends on the two diagonal
masses. Equalizing the output probabilities across rounds reduces
the optimum to one variable. The diagonal-mass ceiling $1/2$ is
saturated at $2(1-t)^T=1$; substitution gives the formula.
The technical dossier treats boundary cases and attainment.
\end{proof}
"""

T[20] = r"""
\begin{theoreme}[One more label than states]\label{thm:mplus1}
\niv{A} Assume $n=m+1$, a uniform target, $T\ge2$, and
time-dependent joint kernels. Write $N=T-1=mk+s$ with
$0\le s<m$, and set $r_j=k+1$ for $s$ indices and $r_j=k$
for the others; let $\ell=\min(m,N)$. There is a unique
$\lambda\in(0,1)$ and unique $t_j\in(0,1)$ for $r_j>0$
such that
\begin{align}
\lambda t_j^{r_j+1}+t_j&=1,&
\lambda+\sum_{j:r_j>0}t_j^{-r_j}&=1+\ell .
\label{eq:oms}
\end{align}
The optimal error is
\begin{equation}\label{eq:oms-value}
\mathcal E=
\frac1{m+1}
-\frac{\lambda}{m+1}\prod_{j:r_j>0}(1-t_j)^{r_j}.
\end{equation}
When $T=mk+1$, this reduces to a scalar equation. Within this
family, updated memory strictly outperforms fixed latent memory
exactly when $m\ge2$ and $T\ge3$.
\end{theoreme}
\begin{proof}[Argument]
Reducing to transition counts per state and applying a discrete
exchange balances the $N$ transitions into counts $r_j$. Interior
stationarity gives \eqref{eq:oms}; monotonicity ensures uniqueness.
Substitution into the objective gives \eqref{eq:oms-value}.
The boundary analysis and comparison with a fixed state are in the
technical dossier.
\end{proof}
"""

T[21] = r"""
Several results complement this family. For $n=3$, $T=3$, a
two-state hidden chain has optimal error $(13\sqrt{13}-41)/18$;
the analytic proof also shows that no entirely rational machine
attains it. This is a C1 value and does not compute the robust
error at the same size. For fixed partitions, diagonal capacity
has a convex program with an exact entropy-type dual; uniform
optimization then reduces to a finite minimization over partition
histograms. Both steps are required: the local dual alone does
not select the globally best partition.
"""

T[22] = r"""
For a sorted nonuniform preparation $p$, an optimum exists that
fills a prefix of the largest caps and then at most one partial
cap. If $p$ majorizes $p'$, the optimal errors obey
$\mathcal E(p)\le\mathcal E(p')$. This is an existence result for
an optimal form, not general uniqueness. For the capacity problem,
fix $K,m,N\ge1$, with $K=mq_c+r_c$ useful labels,
$0\le r_c<m$, $m$ states, and $N$ cuts. The cost $C_{\rm dyn}$
is the minimum total, unnormalized initial mass of an $m$-state
transducer with normalized time-dependent kernels that assigns
mass at least $1$ to each of the $K$ constant words of length
$N+1$. The cost $C_{\rm stat}$ is the same minimum with a fixed
latent state, equivalently a mixture of at most $m$ product laws:
\[
C_{\rm stat}=(m-r_c)q_c^{N+1}
+r_c(q_c+1)^{N+1}.
\]
With the convention $0\log0=0$, set
\[
S_c=(m-r_c)q_c\log q_c+r_c(q_c+1)\log(q_c+1),
\qquad A=K\exp(NS_c/K).
\]
Dynamic capacity satisfies
$A\le C_{\rm dyn}\le 2A/(e\log2)$ and, for fixed $K,m$,
$C_{\rm dyn}/A=1+O(1/N)$. When $K>m$ and $m\nmid K$,
$C_{\rm stat}/C_{\rm dyn}$ grows exponentially with the
capacity horizon. Here $C_{\rm dyn}$, $C_{\rm stat}$, and $A$
are costs in unnormalized initial mass, not physical
probabilities. Such a cost gap does not imply a uniform TV
separation. These results are analytic; the technical dossier
specifies the capacity and preparation models.
"""

T[23] = r"""
\section{Contract C2: exact robust identity}\label{sec:C2}
A schedule assigns each label a word $c=(c_1,\ldots,c_T)\in[m]^T$;
the multiplicities form an integer tensor $A\in\N^{[m]^T}$ of
mass $n$. For $x_t\in\R_{\ge0}^m$ with $\sum_jx_t(j)^T=1$, set
\begin{equation}\label{eq:norm}
\nT{A}=\max_{x_1,\ldots,x_T}
\sum_{c\in[m]^T}A_c\prod_{t=1}^T x_t(c_t),\qquad
M(n,m,T)=\min_{\substack{A\in\N^{[m]^T}\\\sum_cA_c=n}}\nT{A}.
\end{equation}
The minimum exists because the set of integer schedules of mass
$n$ is finite. In the divisible case $n=mq$, testing the constant
vectors $x_t(j)=m^{-1/T}$ in \eqref{eq:norm} gives
$\nT{A}\ge n/m=q$ for every schedule. The diagonal schedule
placing $q$ units on each cell $(j,\ldots,j)$ has norm $q$ by
H\"older's inequality. Hence $M(n,m,T)=q$.
"""

T[24] = r"""
\begin{theoreme}[Robust identity]\label{thm:identite}
\niv{A, L} For $n,m\ge1$, $T\ge2$, and a neutral action that
reads the label, the value of \eqref{eq:contract-c2} is
\begin{equation}\label{eq:identity}
\varepsilon^\star(n,m,T)=1-M(n,m,T)^{-T}.
\end{equation}
In the real-valued model, the infimum is attained by one machine
shared across all preparations and policies. The formula does not
require $0<r<m$.
\end{theoreme}
\begin{proof}[Argument]
For the lower bound on error, use the neutral action and a
point-mass preparation, then optimize the probability of keeping
the correct label at every round. This probability yields the
norm in \eqref{eq:norm}. Conversely, a minimizing schedule
constructs an encoder and label-proposal kernels; the new state
carries the next round's schedule coordinate. For each label,
this provides the success mass needed for the TV bound.
The reduction dominates the \emph{diagonal success masses};
it does not identify the complete transcript laws of the
machine and schedule. Convexity for mixed preparations and
induction over adaptive histories finish the argument.
The formal proof and its link to the actual TV extrema are
in the supplement.
\end{proof}
"""

T[25] = r"""
\begin{proposition}[Budget, private seed, and approximation]
\label{prop:robustesse}
\niv{A, L} Allowing every budget $k\le m$ gives the same value
as allowing exactly $m$ states, by padding with unreachable states.
Identity \eqref{eq:identity} also holds for \emph{integrated} laws
under any measurable contingent table driven by an independent
initial private seed. Finally, rational machines with exactly
normalized rows and preserved zeros approximate the real infimum;
this does not assert rational attainment in general.
\end{proposition}
\begin{proof}[Argument]
Padding changes no reachable history. Conditional on the
independent seed, the theorem's bounds apply to a deterministic
table; integration followed by TV contraction gives the same
marginal bound. For approximation, finite simplices have dense
rational points respecting a fixed support, and
\eqref{eq:stability} makes the approximation uniform in
$\rho,\pi$. The supplement specifies measurability conditions
and the convention of using the same seed in the coupling.
\end{proof}
"""

T[26] = r"""
\begin{proposition}[Static memory and small deficit]
\label{prop:static}
\niv{A} If the state is never updated after encoding, optimal
robust success is $\ceil{n/m}^{-T}$. For the dynamic machine,
if $n>m$ and $D=T(n-m)<n$, an analytic formula gives
\begin{equation}\label{eq:path}
\sigma^\star=1-\varepsilon^\star
=\sigma_L=\frac1{4\cos^2(\pi/(L+2))},
\qquad L=\ceil{\frac{n}{n-D}}.
\end{equation}
For a tolerance $0\le\epsilon<3/4$, let
$K=\max\{a\ge1:\sigma_a\ge1-\epsilon\}$.
The minimum memory is
\begin{equation}\label{eq:min-memory}
m_{\min}=
\ceil{\frac{(T-1)n+\ceil{n/K}}{T}}.
\end{equation}
These analytic formulas are not claimed here as a complete
Lean theorem.
\end{proposition}
\begin{proof}[Argument]
A static state represents a label block of size at least
$\ceil{n/m}$; a balanced partition attains the bound.
When $D<n$, the optimal dynamic schedule decomposes into
paths with balanced sizes. The path's spectral value gives
\eqref{eq:path}; inverting its threshold in $L$ gives
\eqref{eq:min-memory}. The supplement proves optimality
among all admissible schedules and constructs the paths.
\end{proof}
"""

T[28] = r"""
\section{Relaxation with integer marginals}\label{sec:relaxation}
Assume $n=mq+r$, $m,T\ge2$, $q\ge1$, and $0<r<m$.
The relaxation allows nonnegative real cells but retains
\emph{integer} marginals in every mode. Minimizing marginals
have $r$ high indices of margin $q+1$ and $m-r$ low indices
of margin $q$. A cell's layer is the number of its high
coordinates. Define
\begin{equation}\label{eq:gh-data}
k=\floor{\frac{Tr(q+1)}{n}},\qquad
b=Tr(q+1)-nk,\qquad a=n-b,
\qquad \ell=m-r.
\end{equation}
These integers satisfy $0\le k<T$ and $0\le b<n$.
"""

T[29] = r"""
\begin{theoreme}[Value and all minimizers]
\label{thm:relaxation}
\niv{A, L} The relaxed minimum is
\begin{equation}\label{eq:lambda}
\lambda_q=
\max_{z>0}\frac{az^k+bz^{k+1}}{\ell+rz^T}.
\end{equation}
Every minimizer has marginals $q$ or $q+1$, support only on
layers $k$ and $k+1$, and total masses $a$ and $b$ on those
layers. The four constant degrees per index and layer are
\[
\begin{array}{c|cc}
 &\text{layer }k&\text{layer }k+1\\
\text{low index}&
\dfrac{(T-k)a}{T\ell}&
\dfrac{(T-k-1)b}{T\ell}\\[1ex]
\text{high index}&
\dfrac{ka}{Tr}&
\dfrac{(k+1)b}{Tr}
\end{array}
\]
after selecting the high-index sets in each mode.
Conversely, any nonnegative tensor satisfying these conditions
is minimizing, with boundary conventions detailed in the
supplement. No symmetry or connectivity is assumed for
competitors.
\end{theoreme}
\begin{proof}[Argument]
Comparing integer marginals balances them at $q,q+1$.
The spectral inequality under prescribed marginals reduces
to the high-to-low weight ratio $z$ and yields
\eqref{eq:lambda}. Equality forces mass onto only the two
layers around the mean $Tr(q+1)/n$; moving mass from more
distant layers would strictly improve the objective.
Marginal equations and spectral equalities determine each
layer's degrees. The supplement details the equalities,
including $b=0$.
\end{proof}
"""

T[30] = r"""
\begin{theoreme}[Exact integer attainment]
\label{thm:atteinte}
\niv{A, L} Throughout $m,T\ge2$, $q\ge1$, $0<r<m$,
\begin{equation}\label{eq:integer-iff}
M(n,m,T)=\lambda_q
\quad\Longleftrightarrow\quad
Tr\mid ka\quad\text{and}\quad
T(m-r)\mid(T-k)a.
\end{equation}
If either divisibility fails, $M>\lambda_q$.
The criterion and integer realization range over
\emph{all} integer tensors, without first assuming
balanced marginals or restricted support.
\end{theoreme}
\begin{proof}[Argument]
Equality forces an integer tensor onto the face of
Theorem~\ref{thm:relaxation}. Counting integer degrees
on the high and low indices in the two layers yields
the divisibilities. Conversely, the divisibilities
allow the prescribed degrees to be realized by an
integer tensor on admissible support, which belongs
to that face. Both characterization and realization
are compiled in Lean. An older cyclic construction
supplies historical witnesses but is not identified
with the construction in that formalization.
\end{proof}
"""

T[31] = r"""
The matrix case $T=2$ also has a spectral description
and equitable-block criteria. It is related to marginal
and transport methods \cite{gale,courtois}; parameters
and the earlier result covering this subfamily are given
in the supplement. With two states, robust values are
determined analytically for every $n$ at three and four
rounds. For $n=2q$, they are $q^{-3}$ and $q^{-4}$,
respectively. At three rounds with $n=2q+1$, an optimal
schedule has zero corners and balanced cells in intermediate
layers, with a unique admissible positive root. At four
rounds with $n=2q+1$, optimal schedules are classified
up to symmetries; at $n=3$, success is
$(9-\sqrt{17})/32$. A classification of schedules
is not a classification of all realizing kernels.
Root formulas and boundary cases are in the supplement;
no complete formalization of the four-round family is
claimed here.
"""

T[32] = r"""
Formula \eqref{eq:lambda} concerns the multilinear
$\ell_T$ norm, not the spectral radius of a symmetrized
tensor. When \eqref{eq:integer-iff} fails, it does not
by itself determine the size of $M-\lambda_q$.
Exact searches on finite grids do not alter this
distinction.
"""

T[33] = r"""
\section{Contract C3: asymptotic correction by class}
\label{sec:C3}
Fix $m,T\ge2$ and $0<r<m$, and let $q\to\infty$ in
$n=mq+r$. Set
\[
\begin{aligned}
p&=\frac rm,& k&=\floor{Tp},&
\beta&=Tp-k,\\
g&=Tp(1-p),&
V&=T^2p(1-p)-\beta(1-\beta)>0,&
c&=\frac gV.
\end{aligned}
\]
The $k$ in this section agrees with \eqref{eq:gh-data}
for sufficiently large $q$. We call IG the integrality-gap
problem between the integer minimum $M_q$ and the relaxation
$\lambda_q$. The CP criteria of exact central feasibility
and degree periodicity characterize realizable profiles in
a class. An admissible CP class contains a seed $q_0\ge2mT$
and a central integer tensor; persistence requires integer
degree slopes within that class.
"""

T[34] = r"""
\begin{theoreme}[Eventual structure and expansion]
\label{thm:structure}
\niv{A, L} There is a threshold $Q_0$ depending on
$(m,T,r)$ such that, for $q\ge Q_0$, every minimizing
integer tensor has marginals $q$ or $q+1$ and support
on layers $k,k+1$. Moreover,
$0\le M_q-\lambda_q=O(q^{-3})$ and
\[
M_q=q+\frac rm+\frac{g^2}{2Vq}+O(q^{-2}),
\qquad q(z_q-1)\longrightarrow c,
\]
where $z_q$ maximizes \eqref{eq:lambda}.
No minimal threshold, or threshold uniform in $T$,
is asserted.
\end{theoreme}
\begin{proof}[Argument]
The relaxation gives a lower bound, while an integer
witness approaching its face gives an upper bound.
The strict costs of distant marginals or layers
eventually exceed the gap of order $q^{-3}$,
forcing the stated structure. Differentiating
\eqref{eq:lambda} near $z=1$ gives the displayed
expansion. Uniform estimates and constructed
thresholds are recorded in the supplement.
\end{proof}
"""

T[35] = r"""
\subsection{The fiber and profile problem}
To define the limiting energy, a fiber $B$ is a
nonnegative tensor of mass $m$, with margin $1$ at
each index in each mode, supported on layers $k,k+1$
with masses prescribed by $p$ and $\beta$. More
precisely, for every mode and every low or high index,
the layer degrees of $B$ are the limits of the four
degrees in Theorem~\ref{thm:relaxation} after division
by $q$:
\[
\begin{array}{c|cc}
 &\text{layer }k&\text{layer }k+1\\
\text{low index}&
\dfrac{m(T-k)(1-\beta)}{T(m-r)}&
\dfrac{m(T-k-1)\beta}{T(m-r)}\\[1ex]
\text{high index}&
\dfrac{mk(1-\beta)}{Tr}&
\dfrac{m(k+1)\beta}{Tr}.
\end{array}
\]
On the space
\[
U=\left\{x=(x_{t,j}):
\sum_{j=1}^{m}x_{t,j}=0\ \text{for every }t\right\},
\]
define the positive quadratic form
\begin{equation}\label{eq:graph}
\operatorname{Graph}_B(x)
=\sum_{e\in[m]^T}B_e
\sum_{1\le u<v\le T}
(x_{u,e_u}-x_{v,e_v})^2
=x^\top L_Bx.
\end{equation}
A charge profile $\delta$ sums to zero within each mode.
At a class seed, its coordinates are the observed integer
degrees in layer $k$ minus the GH degrees in that layer
at the same $q_0$. The profiles used here thus arise
from \emph{actual integer slopes} of schedules within a
class, followed by centering. Formal offsets with the
same norm are insufficient.
"""

T[36] = r"""
\begin{proposition}[Laplacian energy]
\label{prop:energie}
\niv{A, L} For admissible $B,\delta$, the function
\begin{equation}\label{eq:phi}
\Phi(B,\delta)=\sup_{x\in U}
\left[-\frac cT\delta\cdot x
-\frac{m}{2T^2}x^\top L_Bx\right]
\end{equation}
is finite if and only if
$\delta\perp\ker(L_B|_U)$. In that case,
\begin{equation}\label{eq:pinv}
\Phi(B,\delta)=
\frac{c^2}{2m}
\delta^\top(L_B|_U)^\dagger\delta;
\end{equation}
otherwise it is $+\infty$.
\end{proposition}
\begin{proof}[Argument]
A nonzero linear component on the kernel makes the
supremum infinite. On the orthogonal complement of
the kernel, completing the square in the positive
quadratic form gives the pseudoinverse and the factor
$c^2/(2m)$. This includes disconnected supports.
\end{proof}
"""

T[37] = r"""
For a class containing a seed $q_0$, let
\[
f_L=\left\{\frac{(T-k)a(q_0)}{T(m-r)}\right\},
\qquad
f_H=\left\{\frac{k\,a(q_0)}{Tr}\right\}
\]
be the fractional parts of the GH layer-$k$ degrees
at $q_0$. Canonical profiles have coordinates in
$\{-f_L,1-f_L\}$ at low indices and
$\{-f_H,1-f_H\}$ at high indices, centered charges,
and the prescribed norm
\[
N_0=T\bigl[(m-r)f_L(1-f_L)+r f_H(1-f_H)\bigr].
\]
The fractions $f_L,f_H$ depend on the class, and joint
realizability constraints with $B$ do not reduce to
this norm. A global comparison in the profile problem
reduces competitors, within an actually feasible CP
class, to canonical profiles of the same class and
realizable couplings. Optimality does not follow from
$N_0$ alone: the full profile family, charges, supports,
and saddle conditions enter the minimum. The supplement
gives definitions and the proof of this comparison.
"""

T[38] = r"""
\begin{theoreme}[Global existence by class]
\label{thm:global-classes}
\niv{A, L} There exist a sufficient period $P>0$,
integer data, and a finite profile family, all selected
before the class, such that for every $s<P$ the limit
\[
C_s=\lim_{\substack{q\to\infty\\q\equiv s\pmod P}}
q^3(M_q-\lambda_q)
\]
exists and is finite. The period is not claimed minimal,
and no unrestricted limit across classes is inferred.
\end{theoreme}
\begin{proof}[Argument]
Eventual structure bounds the possible integer
profiles. Stabilizing their congruences over a
sufficient period, then expanding the norm uniformly,
gives a limit for each profile and finally the
minimum over a finite family. The supplement presents
the period construction and boundary cases.
\end{proof}
"""

T[39] = r"""
\begin{theoreme}[Limit on a realizable class]
\label{thm:classe}
\niv{A, L within the stated scope} Let $P>0$ be a
\emph{sufficient} period and $s<P$ a class containing
an actual schedule seed at $q_0\ge2mT$ with
$q_0\equiv s\pmod P$ and integer slopes realizing
the admissible canonical profiles. Let $\Delta_s$
be the finite family of centered charges obtained
from actual offsets of admissible seeds in this
class. Let $\mathcal K_s(\delta)$ be the fiber of
$B$ with the four degrees prescribed above for
which an integer recovery sequence is available.
Then
\[
q^3(M_q-\lambda_q)\longrightarrow
C_s=
\min_{\delta\in\Delta_s}
\min_{B\in\mathcal K_s(\delta)}\Phi(B,\delta)
\quad (q\to\infty,\ q\equiv s\pmod P).
\]
The minimum is attained. These sets include the
class's support, charge, and recovery constraints;
they are not all abstract centered offsets.
Without the seed and its integer slopes, this
formula does not identify the limit.
\end{theoreme}
\begin{proof}[Argument]
Expand the norm on the relaxed face near $z=1$
and balanced marginals. Curvature at the face
boundary controls the deviations of integer
degrees from GH degrees. Lower-order terms
vanish at stationarity, and the first defect
is quadratic of order $q^{-3}$. A subsequence
of integer minimizers has a profile in the
finite family $\Delta_s$ and a limiting
coupling in $\mathcal K_s(\delta)$; lower
semicontinuity of the energy gives the
lower bound. Conversely, the class seed
and its \emph{integer} slopes yield a
schedule sequence for every realizable pair
and recover the value of \eqref{eq:phi}.
Taking the finite minimum gives the upper
bound and the limit. A singular kernel of
$L_B$ is handled by \eqref{eq:pinv}, not
discarded.
\end{proof}
"""

T[40] = r"""
The correction to robust success follows from
\eqref{eq:identity}. In the same class, with
$\sigma_q=M_q^{-T}$,
\[
q^4(1-\sigma_q\lambda_q^T)\to TC_s,
\qquad
q^{T+4}(\lambda_q^{-T}-\sigma_q)\to TC_s.
\]
These formulas change neither the memory budget
nor the order of the game's quantifiers.
"""

T[41] = r"""
\section{Algebraic and arithmetic boundaries}
\label{sec:frontieres}
\begin{theoreme}[Reference class of degree six]
\label{thm:instance}
\niv{A, L} For $(m,T,r)=(16,3,10)$, let
$s$ be a class of the sufficient period $P$
containing an actual seed $q_0$ with
$q_0\equiv s\pmod P$ and
$q_0\equiv7\pmod{45}$. The constant in
Section~\ref{sec:C3} is
\[
C_s=\frac{2025}{524288}E^\ast,\qquad
3<E^\ast<4,\qquad
[\mathbb Q(E^\ast):\mathbb Q]=6.
\]
The exact isolating polynomial, primal witness,
and dual certificate are in the supplement.
Neither a sufficient or minimal period of $45$
nor the same constant in incompatible classes
is asserted.
\end{theoreme}
\begin{proof}[Argument]
Class symmetry reduces the profile problem to
an explicit algebraic branch. A rational interval
isolates the relevant real root, and elimination
gives an irreducible degree-six polynomial.
An admissible primal coupling matches the certified
dual bound. Asymptotic integer recovery in the
compatible class transfers that value to $C_s$.
The supplement presents the certificates and
arithmetic hypotheses used.
\end{proof}
"""

T[42] = r"""
\begin{theoreme}[Degree bound in IG/CP classes]
\label{thm:32}
\niv{A} For classes of the integer--continuous and
canonical-profile problems satisfying the seed
and slope hypotheses of Section~\ref{sec:C3},
the optimal constant and a joint witness can
be chosen in one real extension of $\mathbb Q$
of degree at most $32$. This bound applies to
the specified IG/CP regime, not to every
abstract quadratic minimax class.
\end{theoreme}
\begin{proof}[Argument]
For fixed $(m,T,r)$, the admissible profiles
form a finite set. Face and symmetry reductions
bring each realizable stratum to a stationary
system of bounded rank. Elimination and boundary
analysis give the degree bound. The supplement
specifies the reduction and selection of one
admissible root shared by the value and witness.
\end{proof}
"""

T[43] = r"""
\begin{theoreme}[Three rounds, all admissible parameters]
\label{thm:t3-degree}
\niv{A} For every $m\ge2$ and $0<r<m$, with
$T=3$ fixed and $q\to\infty$ within a CP
class having an admissible canonical profile
as in Section~\ref{sec:C3}, the optimal value
and at least one optimal joint witness lie
in one real number field of degree at most six.
\end{theoreme}
\begin{proof}[Argument]
The analytic proof treats four branches,
with $h=3r-m$: $k=0$ or $2$;
$k=1,h=0$; $k=1,h>0$ with integral
$rf_H$; and $k=1,h>0$ with nonintegral
$rf_H$. Support reduction and stationarity
equations give a root of degree at most six
and a witness rational over that root in
each branch. Boundary conditions are
verified in the supplement.
\end{proof}
"""

T[44] = r"""
A degree-six bound at \emph{all horizons} remains
open. The local catalogue of strict-support
exclusions is also partially open; its closure
obligations do not undermine the three-round
algebraic existence bound. Counts and declared
strata are in the supplement. Likewise, failure
of a weaker divisibility test does not refute the
complete criterion \eqref{eq:integer-iff}.
Singular supports show that finite energy does
not follow from marginals or minimum variance alone.
"""

T[45] = r"""
\section{Four exact applications}\label{sec:exemples}
These examples are mathematical consequences of the preceding
contracts and theorems. Their finite calculations use exact
fractions or integers. Universal quantifiers come from the
theorems, not from enumeration of instances.
"""

T[46] = r"""
\subsection{Three labels with two states}
Take $T=3$, $m=2$, $\Lab=\{0,1,2\}$, actions
$a\in\{0,1,2\}$, and ideal response
$R(i,a)=i+a\pmod3$. Assign the words $110,101,011$
to labels $0,1,2$. If $f_t(i)$ is coordinate $t$,
set $B_{t,s}=\{j:f_t(j)=s\}$ and encode by
$E(s\mid i)=\mathbf1_{\{s=f_1(i)\}}$.
At round $t$ in state $s$, draw $j$ uniformly
from $B_{t,s}$, emit $j+a\pmod3$, and store
$f_{t+1}(j)$, or $0$ at the final round.
With $g_t(j)=f_{t+1}(j)$ for $t<3$ and
$g_3(j)=0$, this gives
\begin{equation}\label{eq:app-machine}
Q_t(y,s'\mid s,a)=
\sum_{j\in B_{t,s}}
\frac{\mathbf1_{\{y=j+a\ (\mathrm{mod}\,3)\}}
\mathbf1_{\{s'=g_t(j)\}}}{|B_{t,s}|}.
\end{equation}
Every block is nonempty, of size one or two,
and all joint rows are rational and exactly
normalized. For each label, the probability
that all three successive proposals are
correct is $\prod_t|B_{t,f_t(i)}|^{-1}=1/4$.
This calculation follows the machine's
transitions even when actions depend on
previously emitted observations.
"""

T[48] = r"""
The schedule tensor has one unit in each
of cells $110,101,011$. In
\eqref{eq:gh-data}, $q=r=1$, $k=2$,
$a=3$, and $b=0$; both divisibilities
in \eqref{eq:integer-iff} hold. The
relaxed formula gives
\[
M=\lambda=\max_{z>0}
\frac{3z^2}{1+z^3}
=\sqrt[3]{4},\qquad z^3=2.
\]
Theorem~\ref{thm:identite} gives robust
success $1/4$ and error $3/4$. The
machine above attains this value against
all preparations and policies. Under
a point-mass preparation \emph{and a
deterministic policy}, the ideal
transcript law is a Dirac mass, and
TV is exactly $3/4$. Mixed preparations
are covered by the causal bridge.
"""

T[49] = r"""
\subsection{Adjacent sizes, opposite integrality verdicts}
Keep $m=2$, $T=3$, $r=1$, and write
$n=2q+1$. At $q=4$,
$(n,k,a,b)=(9,1,3,6)$, and
$3\mid3$, $3\mid6$. A witness tensor
has one unit in each of cells
$100,010,001$, two units in each
of $110,101,011$, and zero elsewhere:
its mass is $9$, with marginals $(4,5)$
in every mode. Hence
\[
M(9,2,3)=\lambda_4=
\max_{z>0}\frac{3z+6z^2}{1+z^3}.
\]
At $q=5$, $(n,k,a,b)=(11,1,4,7)$;
$3\nmid4$ and $3\nmid8$. The integer
criterion, valid for every tensor of
mass $11$, yields $M(11,2,3)>\lambda_5$.
The corresponding robust successes are
$\lambda_4^{-3}$ and
$M(11,2,3)^{-3}<\lambda_5^{-3}$.
This verdict determines neither
$M(11,2,3)$ nor the exact gap size.
"""

T[50] = r"""
\subsection{Sizing twelve labels for one-half tolerance}
Take $n=12$, $T=3$, and a maximum
robust error of $1/2$, hence success
at least $1/2$. At $m=10$,
$D=6<n$ and $L=\ceil{12/(12-6)}=2$;
\eqref{eq:path} gives
$\sigma_2=1/[4\cos^2(\pi/4)]=1/2$.
At $m=9$, $D=9<n$ and $L=4$;
$\sigma_4=1/[4\cos^2(\pi/6)]=1/3$.
Since $\sigma_3<1/2$, the threshold
in \eqref{eq:min-memory} is $K=2$:
\[
m_{\min}=
\ceil{\frac{2\cdot12+\ceil{12/2}}3}
=10.
\]
At the same budget $m=10$, static
memory achieves only
$\ceil{12/10}^{-3}=1/8$.
The fractions and ceilings can be
checked exactly. Minimality of ten
states rests on the \emph{analytic}
proof of \eqref{eq:path}--\eqref{eq:min-memory};
it is not presented as a new Lean
specialization.
"""

T[52] = r"""
\subsection{Perturbing joint kernels while preserving zeros}
Take three labels, two states, three
actions, and $T=3$. For every label,
the baseline encoder row is $(1/2,1/2)$
and the perturbed row is
$(501/1000,499/1000)$, giving
$\alpha=1/1000$. The kernels use only
two pairs, $d_0=(y=0,s'=0)$ and
$d_1=(y=1,s'=1)$. In state $s=0$,
the baseline probabilities of $d_0$
are $1/2,1/4,3/4$ for the three
actions. In the perturbed machine
each increases by $1/5000$, while
the corresponding probability of
$d_1$ decreases by the same amount.
Thus the first row $(1/2,1/2)$
becomes $(2501/5000,2499/5000)$.
In state $s=1$, the baseline
probabilities of $d_0$ are
$1/3,2/3,1/2$ and remain unchanged.
The same tables apply at every round.
"""

T[53] = r"""
The rows are nonnegative and normalized
on observation--state pairs; the other
four pairs remain zero in both machines.
The maximum joint-row TV distance is
$\beta=1/5000$. By \eqref{eq:stability},
for every common preparation and
adaptive policy,
\begin{equation}\label{eq:app-stability}
\TV(P_{\rho,\pi}^{E,Q},
P_{\rho,\pi}^{\widetilde E,\widetilde Q})
\le\frac1{1000}+3\frac1{5000}
=\frac1{625}.
\end{equation}
This bound also holds after integrating
an independent initial private seed
within the scope specified above.
These machines illustrate stability;
they are not assumed minimax.
"""

T[54] = r"""
\section{Methods, scope, and prior art}\label{sec:methodes}
The analytic results establish causal
reductions, spectral equalities,
thresholds, and class limits.
Exact rational checks verify finite
witnesses, normalization, and examples;
they do not replace a proof for every
policy. Compiled Lean modules cover
statements marked \niv{L} in their
precise scope. Compiling a causal bridge
does not automatically formalize every
analytic application of it. The
supplement preserves historical
statements, counterexamples,
certificates, and open obligations.
"""

T[55] = r"""
The prior-art review is targeted.
Flow and convex-order theorems
\cite{gale,courtois} provide
comparisons for marginals and
majorization. Spectral studies
\cite{lu,bsh,cao,zhang} concern
graphs or hypergraphs and their
tensor conventions; they do not
automatically identify our
multilinear norm. Design literature
\cite{sagnol,gpw,zheng,rounding,harman}
provides symmetrization, $c$-optimality
for a fixed profile, and rounding
methods. It does not prove the global
profile minimum of Section~\ref{sec:C3}.
Algebraic degree counts
\cite{nrs,nr,ed,oss} concern, among
other things, generic systems and
zero-dimensionality hypotheses.
Connecting them to degenerate
strata in our problem requires a
separate analytic proof.
"""

T[56] = r"""
For C1, \cite{aaronson} covers the
earlier uniform-bit value, whereas
\cite{kubjas} studies a one-component
diagonal in a neighboring model.
\cite{glasser} informs hidden Markov
state conventions but does not
equate the memory budgets. We
compare composition and
indistinguishability arguments
with \cite{maurer,vaudenay}, and
semilinearity with \cite{ginsburg}.
These references locate specific
ingredients without proving the
full causal contract. Inaccessible
sources remain unverified; silence
in the sources consulted is not
taken as evidence of priority.
"""

T[57] = r"""
\section{Discussion and limitations}\label{sec:discussion}
The three contracts separate resources
and quantifiers. A robust machine
must retain the same memory and
kernels as the preparation or policy
changes, which is why its integer
cost differs from that under a
fixed preparation. The schedule
reduction calculates the value, but
only the causal analysis establishes
performance for actual adaptive
transcripts.
"""

T[58] = r"""
Integer marginals are decisive.
Criterion \eqref{eq:integer-iff}
decides attainment of the relaxation
for every integer tensor without
floating-point calculation. When it
fails, Laplacian energy describes the
correction only in classes with an
admissible seed and integer slopes.
It does not automatically turn a
centered profile into a schedule.
"""

T[59] = r"""
Open problems include a degree-six
bound at every horizon; explicit
identification of constants and
periods for the globally existing
classes with the historical CP
seed and profile families; integer
values in many positive-gap cases;
and extensions to other interfaces
or memory conventions. The
three-round degree-six result
already covers all admissible IG
parameters, so it should not be
listed as open at that horizon.
A bounded search that finds no
bound proves no general
impossibility.
"""

T[60] = r"""
\section{Conclusion}
The robust value of causal simulation
by a finite-state machine is governed
by a multilinear norm over integer
tensors. Its relaxation has an exact
arithmetic attainment criterion,
and its gap has a quadratic limit
on classes realized by actual
schedules. The four applications
show what these results calculate
without changing the contract.
Proof conditions and present
boundaries are documented in the
technical supplement.
"""

T[61] = r"""
\begin{thebibliography}{99}
\bibitem{gale} D. Gale, \emph{A theorem on flows in networks}, Pacific J. Math. 7 (1957), 1073--1082, Section 3. \url{https://msp.org/pjm/1957/7-2/pjm-v7-n2-p04-p.pdf}.
\bibitem{courtois} C. Courtois and M. Denuit, \emph{S-convex extremal distributions with arbitrary discrete support}, J. Math. Inequal. 2 (2008), 197--214, Propositions 3.1 and 4.2. \url{https://files.ele-math.com/articles/jmi-02-18.pdf}.
\bibitem{lu} L. Lu and S. Man, \emph{Connected Hypergraphs with Small Spectral Radius}, arXiv:1402.5402v3, Lemmas 3--4. \url{https://arxiv.org/pdf/1402.5402v3}.
\bibitem{bsh} S. Ben-Shimon, I. Eisner, and S. Hoory, \emph{A New Lower Bound on the Spectral Radius of Graphs with Prescribed Average Degree}, preprint arXiv:2607.17895v1, July 2026. \url{https://arxiv.org/pdf/2607.17895v1}.
\bibitem{cao} S. Cao, S. He, Z. Li, and S. Wang, \emph{Extreme ratio between spectral and Frobenius norms of nonnegative tensors}, arXiv:2206.07879. \url{https://arxiv.org/pdf/2206.07879v1}.
\bibitem{sagnol} G. Sagnol, \emph{Computing optimal designs of multiresponse experiments reduces to second-order cone programming}, J. Statist. Plann. Inference 141 (2011), 1684--1708; consulted copy arXiv:0912.5467v3. \url{https://arxiv.org/pdf/0912.5467v3}.
\bibitem{gpw} A. Giovagnoli, F. Pukelsheim, and H. P. Wynn, \emph{Group invariant orderings and experimental designs}, J. Statist. Plann. Inference 17 (1987), 159--171. \url{https://d-nb.info/1275986579/34}.
\bibitem{nrs} J. Nie, K. Ranestad, and B. Sturmfels, \emph{The Algebraic Degree of Semidefinite Programming}, Mathematical Programming 122 (2010), 379--405; consulted copy arXiv:math/0611562v3. \url{https://arxiv.org/pdf/math/0611562v3}.
\bibitem{nr} J. Nie and K. Ranestad, \emph{Algebraic Degree of Polynomial Optimization}, SIAM J. Optim. 20 (2009), 485--502; consulted copy arXiv:0802.1233v1. \url{https://arxiv.org/pdf/0802.1233v1}.
\bibitem{ed} J. Draisma, E. Horobe\c{t}, G. Ottaviani, B. Sturmfels, and R. R. Thomas, \emph{The Euclidean Distance Degree of an Algebraic Variety}, Foundations of Computational Mathematics 16 (2016), 99--149; consulted copy arXiv:1309.0049v3. \url{https://arxiv.org/pdf/1309.0049v3}.
\bibitem{oss} G. Ottaviani, P.-J. Spaenlehauer, and B. Sturmfels, \emph{Exact Solutions in Structured Low-Rank Approximation}, SIAM J. Matrix Anal. Appl. 35 (2014), 1521--1542. \url{https://members.loria.fr/PJSpaenlehauer/data/papers/OttSpaStu14.pdf}.
\bibitem{zheng} W. Zheng, \emph{Universally optimal designs for two interference models}, Ann. Statist. 43 (2015), 501--518; consulted copy arXiv:1405.6257v2. \url{https://arxiv.org/pdf/1405.6257v2}.
\bibitem{rounding} F. Pukelsheim and S. Rieder, \emph{Efficient Rounding of Approximate Designs}, Biometrika 79 (1992), 763--770. \url{https://www.math.uni-augsburg.de/htdocs/emeriti/pukelsheim/1992c.pdf}.
\bibitem{harman} R. Harman, L. Filová, and S. Rosa, \emph{The polytope of optimal approximate designs: extending the selection of informative experiments}, Statistics and Computing 34 (2024), article 211. \url{https://link.springer.com/article/10.1007/s11222-024-10527-0}.
\bibitem{ginsburg} S. Ginsburg and E. H. Spanier, \emph{Semigroups, Presburger formulas, and languages}, Pacific J. Math. 16 (1966), 285--296, Theorem 1.3. \url{https://msp.org/pjm/1966/16-2/pjm-v16-n2-p09-s.pdf}.
\bibitem{maurer} U. Maurer, \emph{Indistinguishability of Random Systems}, EUROCRYPT 2002, LNCS 2332, 110--132, Sections 3--4. \url{https://crypto.ethz.ch/publications/files/Maurer02.pdf}.
\bibitem{vaudenay} S. Vaudenay, \emph{Introduction to Decorrelation Theory}, author's manual, updated July 15, 2002, Sections 6--7. \url{https://lasec.epfl.ch/events/memo/dec_manual.shtml}.
\bibitem{kubjas} K. Kubjas and Z. Rosen, \emph{Matrix Completion for the Independence Model}, arXiv:1407.3254v2, April 28, 2016, Theorems 2.2 and 4.1. \url{https://arxiv.org/pdf/1407.3254v2}.
\bibitem{glasser} I. Glasser, R. Sweke, N. Pancotti, J. Eisert, and J. I. Cirac, \emph{Expressive power of tensor-network factorizations for probabilistic modeling, with applications from hidden Markov models to quantum machine learning}, arXiv:1907.03741v2, November 29, 2019, Section 3.1 and Supplement 1.1. \url{https://arxiv.org/pdf/1907.03741v2}.
\bibitem{aaronson} B. Aaronson, R. Lo Franco, G. Compagno, and G. Adesso, \emph{Hierarchy and dynamics of trace distance correlations}, arXiv:1307.3953v2, September 14, 2013, Section 3.1, Equations (18)--(19). \url{https://arxiv.org/pdf/1307.3953v2}.
\bibitem{zhang} J. Zhang, J. Li, and H. Guo, \emph{Uniform hypergraphs with the first two smallest spectral radii}, arXiv:1808.08590v1, August 26, 2018, Theorem 2 and definition of the adjacency tensor. \url{https://arxiv.org/pdf/1808.08590}.
\end{thebibliography}
"""

T[62] = r"""\end{document}"""

english_figures = re.findall(
    r"\\begin\{figure\}.*?\\end\{figure\}",
    FIGURES.read_text(encoding="utf-8"), re.S
)
assert len(english_figures) == 4
for index, figure in zip((9, 27, 47, 51), english_figures):
    blocks[index] = figure
expected = set(range(63)) - {9, 27, 47, 51}
assert set(T) == expected, (sorted(expected - set(T)), sorted(set(T) - expected))
for index, translation in T.items():
    blocks[index] = translation.strip()
article = "\n\n".join(block for block in blocks if block)
assert article.count(r"\begin{figure}") == 4
assert article.count(r"\bibitem{") == 21
assert r"\usepackage[french]{babel}" not in article
assert r"\author{}" in article
assert r"\end{document}" in article
OUTPUT.write_text(article + "\n", encoding="utf-8")
print(OUTPUT)
print(hashlib.sha256(OUTPUT.read_bytes()).hexdigest())

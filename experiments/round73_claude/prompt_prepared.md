Review task: audit two mathematical arguments from an already PUBLIC OpenAI manuscript, independently and critically. Respond in French. All material below is public at https://github.com/openai/math/tree/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb . No private repository content, research notes, equations, or files are attached. No tools are available.

Focus on (1) the replica information inequality, its conditional form, matching PAIR laws rather than just marginals, and independence of the auxiliary projection; (2) the fixing-shared-randomness/padding argument, and the difference between average-prior success and one fixed seed working uniformly for every signal. Reconstruct the proof, identify any missing hypotheses, and give minimal finite-alphabet counterexamples to tempting weakened statements. Separate established algebraic information identities from any unverified global Gaussian regression theorem. Suggest one small finite-memory use of the valid lemma, making all assumptions explicit. Do not review the whole paper or claim novelty. Maximum about 2500 words.

PUBLIC SOURCE: preprints/Posterior-replicas-and-conditional-information-in-Gaussian-regression-September-27-2026/build/sections/02-replicas.tex, lines 1–96
```tex
\section{Posterior replicas and exact equal-label measures}
\label{sec:replicas}

The information estimate for a block has two parts. First, a general
identity converts information in one finite message into the loss of
dependence among several signals. Second, exact Gaussian observations give
an explicit law for signals sampled from the same posterior. This section
proves both statements. The subsequent sections estimate how much of that
dependence remains visible after another projection.

All probability spaces used below are standard Borel. Conditional laws mean
measurable regular conditional probabilities, and conditional relative
entropies include integration over the conditioning variable. We write
$\KL(P\Vert Q)$ for relative entropy, with value $+\infty$ when $P$ is
not absolutely continuous with respect to $Q$. Logarithms and entropies are
in nats.

\subsection{Information in a message and loss of correlation}

For a joint law $Q$ of $(S_1,\ldots,S_t)$ with common marginal $p$, its
\emph{total correlation} is
\[
 K=\KL(Q\Vert p^{\otimes t}).
\]
This quantity was introduced by Watanabe~\cite{Watanabe1960}; see
Austin~\cite[Sections 3.3 and 6]{Austin2020} for its measure-theoretic
form and information identities. Let $B$ be independent of the tuple and
let $U_i=\phi_B(S_i)$, where $(B,s)\mapsto\phi_B(s)$ is measurable.
Writing $p_B=(\phi_B)_\#p$, define the correlation visible after projection by
\[
 K'=\E_B\KL\bigl(Q_{U_1,\ldots,U_t\mid B}\Vert p_B^{\otimes t}\bigr).
\]

\begin{lemma}[Replica information inequality]\label{lem:replica-information}
Let $t\ge1$ and suppose $K<\infty$. Let $W$ be finite-valued and suppose
that every pair $(S_i,W)$ has the same law as $(S_1,W)$. In the conclusion
write $S=S_1$. If $B$ is independent of $(S_1,\ldots,S_t,W)$, then
\begin{equation}\label{eq:replica-information}
 t I(S;W\mid B,\phi_B(S))\le H(W)+K-K',\qquad 0\le K'\le K.
\end{equation}
The same statement holds in a conditional experiment when all of these
hypotheses hold there, including the matching pair laws and the independence
of $B$. Equivalently, the left side may use a separate representative of
the common signal--message pair law if it is coupled independently with $B$.
\end{lemma}

\begin{proof}
Let $K_W$ be the average total correlation conditional on $W$, computed
relative to the product of the conditional one-coordinate marginals.
Decomposing the relative entropy of $(S_1,\ldots,S_t,W)$ from
$p^{\otimes t}\otimes Q_W$ in the two orders gives
\begin{equation}\label{eq:replica-chain-before}
 tI(S;W)=I((S_i)_{i=1}^t;W)+K-K_W.
\end{equation}
The relative entropy being decomposed is at most $K+H(W)$, so every
nonnegative chain-rule term in this display is finite. Define $K'_W$ in
the same way after projection, conditionally on $(B,W)$. The corresponding
identity after projection is
\begin{equation}\label{eq:replica-chain-after}
 tI(\phi_B(S);W\mid B)
 =I((U_i)_{i=1}^t;W\mid B)+K'-K'_W.
\end{equation}
Coordinatewise data processing gives $K'\le K$ and $K'_W\le K_W$.
Independence of $B$ and the fact that $\phi_B(S)$ is determined by $(B,S)$
also give
\[
 I(S;W\mid B,\phi_B(S))=I(S;W)-I(\phi_B(S);W\mid B).
\]
Subtracting \eqref{eq:replica-chain-after} from
\eqref{eq:replica-chain-before} therefore gives the exact identity
\[
 tI(S;W\mid B,\phi_B(S))
 =I((S_i)_{i=1}^t;W\mid B,(U_i)_{i=1}^t)
   +(K-K')-(K_W-K'_W).
\]
The conditional tuple-information is at most $H(W)$, and
$K_W-K'_W\ge0$. This proves the inequality.
The remaining assertion is nonnegativity of relative entropy.
\end{proof}

The coupling used in this paper has precisely the pair-law property in the
lemma. Suppose that data $(A,Y)$ are generated from $S$, and that $W$ is
drawn from a kernel of the data, conditionally independently of $S$.
Given the same $(A,Y)$, draw $S_1,\ldots,S_t$ independently from the
posterior law of $S$, independently also of $W$. Conditioning on the data
shows that $(S_i,W)$ has the original signal--message law for every $i$.
We call these signals \emph{posterior replicas}. Equal one-signal marginals
alone would not be sufficient for Lemma~\ref{lem:replica-information}.
The invariance of the joint data--signal law under posterior resampling
is the Nishimori identity; see Lelarge and
Miolane~\cite[Proposition 16]{LelargeMiolane2019} for a general formulation.
When an independent $B$ is added to both experiments, equality of the pair
laws gives equality of the corresponding $(S_i,W,B)$ laws as well, so the
lemma's left side is the information in the original signal--message pair.

We shall use the following entropy test. If $Q\ll R$ are probabilities and
```

PUBLIC SOURCE: preprints/Posterior-replicas-and-conditional-information-in-Gaussian-regression-September-27-2026/build/sections/01-model-endpoint.tex, lines 12–49
```tex
\subsection{Finite-state learners}

\begin{definition}[Finite-state noiseless regression]\label{def:streaming-model}
An unknown unit vector $s\in S^{d-1}$ is fixed before sampling. At index
$j\ge1$ the learner receives
\[
 X_j\sim N(0,I_d),\qquad Y_j=\langle X_j,s\rangle,
\]
where the $X_j$ are independent. It cannot choose a row or revisit an earlier
one. At each index its persistent state has at most $2^M$ values. Its
transition and stopping rule may be any measurable randomized kernel of
the current state and the entire current pair $(X_j,Y_j)$. Computation
within a transition is unrestricted, and every piece of information retained
for later indices must be in the finite state.

The learner stops at an index $\tau\in\{0,\ldots,T\}$, where the integer
$T$ is a prescribed deterministic horizon. Its unit-vector output is drawn
using only the terminal state, the rule at index $\tau$, and fresh randomness.
In particular, the last observation can affect the output only through the
terminal state. Rules may depend on $d$, the target accuracy, and the index,
and may be selected by a shared random seed. The initial state and that
seed are jointly independent of the signal and the entire sample sequence.
Fresh transition and output random variables may also be used; each is
independent of that pair, the signal, the sample sequence, and all earlier
fresh random variables before it is used. Memory is measured in bits,
not real registers.

The construction from the signal, pre-generated sample rows, shared seed,
initialization, and fresh transition and output randomness through the
state path, stopping index, and output must form a jointly measurable
probability experiment. Per-seed measurability of the sample kernels alone
is not a definition of the mixture over seeds.
\end{definition}

For each fixed seed, the transition and stopping coordinates may be
measurable in the completion of the Borel sigma field under
$\lambda(dx,dy)=\gamma_{1,d}(dx)\,dy$ on $\R^d\times\R$, where
$\gamma_{1,d}$ is standard Gaussian probability on $\R^d$.
```

PUBLIC SOURCE: preprints/Posterior-replicas-and-conditional-information-in-Gaussian-regression-September-27-2026/build/sections/01-model-endpoint.tex, lines 285–346
```tex
apply it after passing to the uniform-prior hypothesis of
Theorem~\ref{thm:streaming}.
When a shared seed is present, apply the replacement separately in its
fixed-seed experiments. The original jointly measurable law supplies
well-defined conditional success probabilities and their average. No
jointly measurable selection of the replacement Borel versions is needed.

\begin{lemma}[Fixing randomness and padding the clock]\label{lem:padding}
Consider a learner in Definition~\ref{def:streaming-model} under the uniform
prior. If its average success is at least $p$, some fixed shared-seed
conditional experiment has success at least $p$. Its initialization remains
independent of the signal and samples, and its fixed-seed Borel replacement
has the same success. In this Borel experiment the initialization and all
remaining randomized rules can be represented by data-independent variables
chosen before sampling, followed by deterministic state-based rules. For
every $p'<p$, some realization of those variables gives deterministic rules
with average success at least $p'$.

Padding a learner stopped by $T$ so that its halted states are absorbing,
while retaining the stopping index and postponing the output, uses at most
$(T+2)2^M$ states at every layer. Hence every padded state has entropy at
most
\begin{equation}\label{eq:padded-entropy}
 h_T=M\log2+\log(T+2).
\end{equation}
Extra ignored samples may be generated to complete a last block.
\end{lemma}

\begin{proof}
The original jointly measurable law gives a measurable conditional success
function of the shared seed whose average is the original success. Work on
a common full-measure set of seed values where the conditional law is the
stated fixed-seed experiment and the conditional initialization remains
independent of the signal and rows. The latter property follows from the
joint independence of the initial state and shared seed from the signal and
all rows. Some seed in this set has conditional success at least $p$:
otherwise the strictly positive difference between $p$ and that conditional
success would have a positive integral. Apply
Lemma~\ref{lem:borel-rules} to this one fixed-seed experiment. Its
uniform-prior success is unchanged. This step does not require a jointly
measurable choice of Borel replacements across seeds.

In the resulting fixed-seed Borel experiment, for a finite destination
kernel use an independent uniform variable and
the cumulative coordinate probabilities to choose the destination. There
are only finitely many state/index rules; unused choices can be generated
in advance as well. Similarly pre-generate, for each terminal state/index,
an output with its prescribed distribution, independently of the data.
Together with the conditional initial state, these variables are jointly
independent of the signal and samples. Conditional on their realization,
the initialization and rules are deterministic and state based. The finite
Borel construction is jointly measurable, and averaging its success gives
that of the selected fixed-seed experiment. Some realization therefore has
success at least $p'<p$.

At a layer the active state set has at most $2^M$ values. Each earlier
stopping index contributes a disjoint frozen copy of a state set of that
size, and there are at most $T+1$ stopping indices, including zero. The
stated count follows. The frozen pair retains exactly the information
allowed to determine the postponed output, and ignored fresh samples add
no information to it.
\end{proof}
```

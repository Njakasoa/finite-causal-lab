# Public mathematical problem: weighted rank-one approximation of a 2x2 matrix

Work only on this classical public optimization problem. No application,
repository data, documents, tools, or private examples are supplied. Give rigorous
proofs or explicit counterexamples; do not cite material you have not read.
Reply in French, within approximately 2200 words, taking the time needed.

Let v=(v11,v12,v21,v22) be the entries of a real2x2 matrix, and
q(v)=v11*v22-v12*v21=v^T Dv. Let M be rational symmetric positive definite4x4,
b rational, and consider F(v)=v^T Mv-2b^T v on q(v)=0. Optionally intersect
with a rational polyhedral cone defined by finitely many strict or weak linear
inequalities. This is nearest rank-one approximation in the metric M after
completing the square; M need not be a tensor-product metric.

1. At a nonzero smooth constrained stationary point, derive the Lagrange pencil,
its secular polynomial, the degree bound for an isolated nonsingular multiplier,
and the common field containing v and F(v). Explain cancellations precisely.
Contrast generic metrics with the standard Frobenius metric; a generic complex
critical-point count is not the degree of a selected real optimum.

2. Give an exact completeness strategy for real minima that retains singular
pencils, the vertex0, and all active faces of the rational cone. At a singular
pencil do not silently use an inverse. Explain which cases reduce to rational
linear equations plus one quadric, and which remain bilinear stationarity
problems. State conditional bounds only where proved.

3. Determine rigorously what changes if a rational linear relation is imposed
on v: in particular, restriction of q to the resulting rational linear space
has rank≤2 or factors into rational linear forms. Does factorization imply a
rational minimizer for rational M,b and rational polyhedral constraints, when
an attained minimum exists? Distinguish an isolated degree-six stationary point
from rational feasibility of a single quadric.

The intended output is a reliable algebraic reduction, not a numeric optimizer
or a claim of novelty. Identify any overstrong assertion and its missing
hypothesis. No concrete application-specific equations are requested.

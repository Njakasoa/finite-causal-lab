# Public mathematical review: a rational quadric and linear inequalities

Work only on this standalone public algebra and convexity problem. No tools,
files, repository context or private examples are available or requested.
Seek counterexamples actively; do not treat plausible arguments as proofs.
Do not cite unread papers from memory. Keep the final answer within about
2500 words while allowing enough thought for degeneracies.

Let q(x)=x^T H x+2g^T x+h have rational coefficients, with H positive
semidefinite, and let P be described by finitely many rational affine equalities,
weak inequalities and strict inequalities in R^n. P need not be bounded,
full-dimensional or closed. Suppose some real x in P satisfies q(x)=0.

Is it always possible to choose such an x with all coordinates in a single
real number field of degree at most two over Q? Prove the statement with all
degenerate cases, or give an explicit rational counterexample. Separate the
existence of a real solution, a rational solution, and a quadratic-field solution.

Useful possible routes to examine rather than assume:
- rational points are dense in a nonempty relatively open rational polyhedron;
- a convex rational quadratic program with an attained finite minimum has a
  rational minimizer, including singular Hessians and degenerate active faces;
- if rational feasible points have opposite signs of q, a segment gives a
  quadratic equation, but endpoints must respect all strict inequalities;
- if q has one sign throughout P and a zero occurs, the zero may lie on a
  boundary or a flat face, so the segment argument alone is insufficient;
- an unbounded polyhedron may have lineality, and q may be constant along it.

If the claim is true, explain a finite constructive certificate strategy without
asserting polynomial bit complexity. If it is false, identify a simple corrected
version. Treat negative semidefinite H by changing the sign only when justified.
Also give small examples showing why a rational point cannot always be required.
Determine whether indefinite H changes the answer at all; do not assume failure.
A possible general argument is to restrict to the smallest rational active face
containing a real zero, use a rational line near a nonsingular zero, and handle
zeros with vanishing restricted gradient through a rational affine linear system.
Check whether this actually supplies a common quadratic field while preserving
all weak and strict constraints; repair or refute the argument if necessary.

These are generic classical mathematical definitions. No application-specific
equations, datasets, constraints or numerical examples accompany this prompt.
No novelty claim is requested. Reply in French.

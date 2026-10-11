# Review: optimal value of a max of rational convex quadratics (k ≤ 4)

## Verdict

**The proposition is true, and your proof's strategy is sound.** I found no obstruction. Several steps are stated as "generic" in a way that doesn't yet force the conclusion, so I give a repaired proof below with every quantifier made explicit.

The same skeleton, run without the epigraph lift, gives the sharper bound **32** for k = 4. Sections 3 and 4 give the two proofs.

---

## 1. Known results versus the new argument

**Known (generic) results.** Nie–Ranestad compute the *algebraic degree* of `min f₀ s.t. f₁ = … = f_m = 0` (m ≤ n) for generic data of degrees d₀, …, d_m. The count is

d₁⋯d_m · D_{n−m}(d₀−1, …, d_m−1),

where D_r is the complete homogeneous symmetric polynomial of degree r. For d₀ = 1 and d_i = 2 this gives 2^m·C(n−1, m−1). For d₀ = 2 it gives 2^m·C(n, m). This is a statement about data in a nonempty Zariski-open set.

**Not covered by that theorem.** Your base data is degenerate:
- the constraints t − f_i(y) are linear in t;
- some f_i may be affine or repeated;
- minimizers may be nonunique;
- complex critical loci may be positive-dimensional.

Extending the bound to such data is exactly what the perturbation-and-specialization argument must supply. I do not know a reference that states this non-generic bound, and I can't verify whether Nie–Ranestad state one, so I don't rely on it.

**Algebraicity alone is cheap.** Tarski–Seidenberg shows min F is real algebraic. The whole content is the degree bound.

---

## 2. Step-by-step audit

| Step / quantifier | Status | Comment |
|---|---|---|
| Existence of min F | OK | F is continuous and coercive. Only the value t* is tracked, so nonunique minimizers are harmless. |
| Rational ball in all n coordinates containing an optimum strictly inside | OK | A ball containing x* = (y*, t*) with margin suffices. |
| "Nearby strictly feasible epigraph point" | Redundant | x*_δ = (y*, t*+δ) is itself strictly feasible: g_i(x*_δ) ≥ δ. |
| Rational generic line through a degenerate base | Needs a proof, which is easy | Let Z be the proper Zariski-closed bad set. The set of directions d with {b+εd} ⊂ Z is Zariski closed, since it requires every ε-coefficient of P(b+εd) to vanish for each defining polynomial P of Z. It is proper, because otherwise every point x = b + 1·(x−b) lies in Z. Rational points are Zariski dense, so a good rational d exists. Then E = {ε : b+εd ∈ Z} is **finite**. This finiteness is the property actually used. A merely measure-theoretic or Euclidean-dense notion of "generic ε" would not suffice. |
| "Generic perturbations need not remain convex" | OK, irrelevant | Only compactness and Fritz John are used. |
| Negative definiteness of the ball part | OK | Automatic for \|ε\| small. It gives a uniform bound on the feasible sets K_ε. |
| Convergence v(ε) → t* | OK | The upper bound comes from x*_δ. The lower bound comes from a limit point of minimizers being feasible for the base problem, by joint continuity in (ε, x). |
| "Active gradients independent / KKT qualification" | Not needed | Fritz John at any local minimizer gives rank[∇ℓ, ∇g_A] ≤ \|A\| with no constraint qualification. Nie–Ranestad's critical locus is this rank locus. At good data, V(g_A) is a smooth complete intersection, so the rank locus and the Lagrange-multiplier formulation coincide. |
| ≤ n active constraints | OK for ε ∉ E | n+1 generic quadrics in Cⁿ have no common zero. Include this condition in Z. |
| Empty active set | Excluded | Fritz John with A = ∅ forces ∇ℓ_ε = 0. But ∇ℓ₀ = e_t ≠ 0. |
| Annihilator "over Q(ε)" | **Gap as stated** | You need one polynomial P_A ∈ Q[ε, z] such that P_A(ε, v(ε)) = 0 for *all but finitely many* real ε with active set A. Clearing denominators of an identity over Q(ε) and then specializing at ε_j can fail at finitely many ε, so those must be excluded. Section 3, Step 5 handles this. |
| Degree ≤ 64 for each active set | OK, given Nie–Ranestad | The z-degree is at most the number of complex critical points, since distinct values ≤ distinct points. Each Nie–Ranestad application concerns only the subdata (ℓ, g_A). The projection onto that subdata is a linear surjection, so the preimage of a proper closed set is proper closed. The finitely many A can therefore be handled simultaneously. |
| One active set along a sequence ε_j → 0 | OK | Pigeonhole over finitely many A. Polynomials for different A are never multiplied, so there is no degree blow-up. |
| Remove the ε^r factor and specialize | OK | Write P = ε^r·Q with Q(0, z) ≢ 0. Q is continuous, Q(ε_j, v(ε_j)) = 0, and v(ε_j) → t*, so Q(0, t*) = 0. Q(0, ·) cannot be a nonzero constant, so it has degree in [1, 64]. |
| Value versus coordinates | OK | The eliminant is built for the values ℓ_ε(x), not for coordinates. The perturbed objective ℓ_ε → t. |
| Low dimensions | OK | n = 2, 3, 4 give per-n maxima 4, 8, 24, all below 64. k = 0 is trivial, since then t* is rational. |
| Arithmetic: max over n ≤ 5, 1 ≤ j ≤ n of 2^j·C(n−1, j−1) | OK | For n = 5 the values are 2, 16, 48, **64**, 32. |

**Why this is not merely "limits of bounded-degree algebraic numbers."** Such limits can be anything; rationals converge to π. Here every v(ε_j) is a root of the specialization of **one fixed** P_A ∈ Q[ε, z]. Normalizing away ε^r keeps the limiting polynomial nonzero. That is what makes the limit argument valid.

---

## 3. Repaired proof (bound 64)

**Setup.**
- Let t* = min F, attained at some y*. Set n = k+1 ≤ 5, x = (y, t), and x* = (y*, t*).
- The data space 𝒟 consists of tuples (ℓ, g₁, …, g_{s+1}), where ℓ is affine and each g_i has degree ≤ 2 in x.
- The base point b is:
  - ℓ = t;
  - g_i = t − f_i(y) for i ≤ s;
  - g_{s+1} = ρ² − |x − c|², with c ∈ Qⁿ and ρ ∈ Q chosen so that |x* − c| < ρ − 1.
- The base problem `min ℓ on K = {g_i ≥ 0}` has value t*. Every feasible point has t ≥ F(y) ≥ t*, and x* is feasible.

**Step 1 (good set).** For D ∈ 𝒟 and A ⊂ {1, …, s+1}, define

Crit_A(D) = {x ∈ Cⁿ : g_a(x) = 0 for a ∈ A, rank[∇ℓ, ∇g_a (a ∈ A)] ≤ |A|}.

There is a proper Zariski-closed Z ⊂ 𝒟 such that every D ∉ Z satisfies:
- ∇ℓ ≠ 0;
- V(g_A) = ∅ whenever |A| > n;
- #Crit_A(D) ≤ N_j := 2^j·C(n−1, j−1) ≤ 64 whenever 1 ≤ j = |A| ≤ n.

The last condition uses Nie–Ranestad; for j = n it is just Bézout, since the rank condition is then vacuous. Z is the union of finitely many proper closed sets.

**Step 2 (line).** Choose d ∈ Q^{dim 𝒟} as in the audit table, so that E = {ε : b+εd ∈ Z} is finite. Choose ε₀ > 0 so that for |ε| ≤ ε₀ the quadratic part of g^ε_{s+1} is ≼ −½I. Then every K_ε lies in one fixed compact ball 𝔅.

**Step 3 (minimizers and convergence).**
- For δ ∈ (0, 1), the point x*_δ = (y*, t*+δ) satisfies g_i(x*_δ) ≥ δ for i ≤ s and g_{s+1}(x*_δ) > 0.
- Hence x*_δ ∈ K_ε for |ε| ≤ ε(δ). So K_ε is a nonempty compact set, and a minimizer x_ε of P_ε exists.
- Upper bound: v(ε) ≤ ℓ_ε(x*_δ) → t* + δ.
- Lower bound: any limit point x̄ of the x_ε lies in 𝔅 and in K. So lim inf v(ε) ≥ ℓ₀(x̄) = t̄ ≥ t*.
- Therefore v(ε) → t*.

**Step 4 (critical membership).** Take 0 < |ε| ≤ ε₀ with ε ∉ E, and let A(ε) be the active set at x_ε. Fritz John gives x_ε ∈ Crit_{A(ε)}(b+εd). By Step 1, 1 ≤ |A(ε)| ≤ n.

**Step 5 (one polynomial per active set).** Fix A and define:
- W_A = {(ε, x) : x ∈ Crit_A(b+εd)}, a Zariski-closed set defined over Q;
- Φ(ε, x) = (ε, ℓ_ε(x)), and Γ = Φ(W_A) ⊂ C²;
- C = the Zariski closure of Γ. It is cut out by an elimination ideal computed over Q, so it is defined over Q.

Decompose C into its vertical part (components contained in lines ε = const, plus isolated points) and its horizontal part C_h. Galois permutes components and preserves verticality. So C_h = V(P_A) for some squarefree P_A ∈ Q[ε, z] with no factor depending on ε alone.

Γ is constructible and dense in C_h, so it contains C_h minus a finite set. Hence, for all but finitely many ε:
- every root of P_A(ε, ·) lies in Γ_ε, which has at most N_{|A|} points;
- Γ_ε lies in the root set of P_A(ε, ·).

It follows that deg_z P_A ≤ N_{|A|} ≤ 64. Also, there is a finite set E_A such that P_A(ε, v(ε)) = 0 whenever A(ε) = A and ε ∉ E_A.

**Step 6 (specialization).**
1. Pick A occurring as A(ε_j) for a sequence of real ε_j → 0 with ε_j ∉ E_A.
2. P_A has no ε-only factor, so ε ∤ P_A and P_A(0, z) ≢ 0. (Your step of removing ε^r is automatic here; with any other construction, divide by ε^r.)
3. By continuity, P_A(0, t*) = lim P_A(ε_j, v(ε_j)) = 0.
4. So t* is a root of a nonzero polynomial in Q[z] of degree ≤ 64. That polynomial is nonconstant, so t* is algebraic of degree ≤ 64. ∎

---

## 4. Sharper variant without the epigraph (bound 32)

The epigraph lift wastes degree, because a generic perturbation destroys the linearity in t. Work in y-space instead.

**Setup.**
- Add f_{s+1}(y) = |y − c|² + a, with rational c and a chosen so that |c − y*| < 1 and a < t* − 1.
- Then f_{s+1}(y*) < t*, so F' = max(F, f_{s+1}) still has minimum value t*.
- Also F' ≥ |y − c|² + a. This makes coercivity stable under quadratic perturbation.

This device is necessary. With f₁ = y and f₂ = −y, F = |y| is coercive, but adding −εy² destroys coercivity.

**Argument.**
- Perturb f_i to f_i + εh_i along a rational line, as in Section 3. Minimizers stay in a fixed ball, and the values converge to t*.
- A minimizer of a max of C¹ functions satisfies 0 ∈ conv{∇f_a : a active}. So the gradients ∇f_a, a ∈ A, are linearly dependent.
- Equivalently, y is a critical point of f_{a₁} on {f_{a₁} − f_{a_l} = 0 : l = 2, …, j}. The value is f_{a₁}(y), which is the same for every a ∈ A.
- The map (f_A) ↦ (f_{a₁}, f_{a₁} − f_{a_l}) is a linear isomorphism of data spaces, so generic data maps to generic data.
- Nie–Ranestad with d₀ = 2 and m = j − 1 ≤ k gives at most 2^m·C(k, m) critical points.
- Steps 5–6 then apply verbatim.

**Resulting bounds.** max over m of 2^m·C(k, m):

| k | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Bound | 2 | 4 | 12 | **32** |

**Self-contained alternative to Nie–Ranestad here.** The Lagrange system has m quadrics of bidegree (2, 0) in P^k × P^m. It also has k equations λ₀∇f₀ − Σλ_l∇g_l of bidegree (1, 1). Multihomogeneous Bézout counts the coefficient of α^kβ^m in (2α)^m(α+β)^k, which is 2^m·C(k, m).

At good data the affine critical points are finite, so each is an isolated point of the solution set. The bound therefore follows from the refined Bézout inequality on P^k × P^m.

The same method in epigraph form gives only 2^j·C(n, j), which is 80 for n = 5 and j = 3. So the bound 64 genuinely needs Nie–Ranestad's linear-objective count.

**Sharpness.** I do not claim 32 is attained for rational data. Proving that would need irreducibility of the generic eliminant together with Hilbert irreducibility inside the convexity region.

---

## 5. External results I rely on but cannot verify exactly

**Nie–Ranestad, "Algebraic degree of polynomial optimization."**
- I believe this is SIAM J. Optim. 20 (2009). I cannot confirm the arXiv id 0802.1233 or the numbering Theorem 2.2 / Corollary 2.5.
- What the proof needs is the following form of the result: on a nonempty Zariski-open set of data, the rank-condition critical locus is finite with at most the formula's number of complex points. It must also be confirmed that their "generic" means Zariski-generic. If it meant only Euclidean-dense, the good set would still contain a Zariski-dense open by constructibility, but that should be checked.
- Independent consistency checks match the formula:
  - Riemann–Hurwitz on the genus-17 degree-16 curve gives **64** for n = 5, j = 4.
  - The Euler-characteristic count (−1)^d(χ(X) − χ(X ∩ H)) gives 48 for j = 3 (K3 surface) and 16 for j = 2.
  - Riemann–Hurwitz gives 32 for the quadratic-objective case k = 4, m = 3.
  - The ED degree 2k of a generic quadric gives the m = 1 case.
  
  These checks are not substitutes for the theorem.

**Refined Bézout on multiprojective space.** This is used only for the alternative route in Section 4. It follows from Fulton, *Intersection Theory*, Ch. 12, using positivity for globally generated bundles. I cannot verify the exact example number.

**Standard results.** Fritz John conditions, the necessary condition for minimizers of a max of C¹ functions, Chevalley constructibility, and Galois descent of Zariski closures in characteristic 0.

# Verdict

**The claim is true as stated, including singular A.** I found no real flaw. The intended proof works once three points are made explicit: the existence of the principal submatrix, the reason a zero-padded solution solves the full system, and the reason every exact solution gives the same value as the pseudoinverse.

Implicit assumption: "PSD" means **symmetric** PSD, so K = Kᵀ.

---

## 1. Rationality and the denominator bound

Let r = rank A.

**(a) A nonsingular r×r principal submatrix exists.** Write A = BᵀB with B of size r×n and rank r. Choose an index set I of r linearly independent columns of B. Then A_II = B_Iᵀ B_I is positive definite.

**(b) The zero-padded solution solves the full system.** Since A_II is nonsingular, the rows of A indexed by I are independent. They therefore span the row space. So every row satisfies A_j = Σ_{i∈I} λ_{ji} A_i.

Because c ∈ Range(A), write c = Ay. Then c_j = A_j y = Σ λ_{ji} c_i.

Define x by x_I = A_II⁻¹ c_I and x_j = 0 for j ∉ I. Then

(Ax)_j = A_{jI} x_I = Σ λ_{ji} c_i = c_j.

So Ax = c.

**(c) The pseudoinverse and any exact solution agree.** Let x be any solution of Ax = c, and let z = x − A†c, so z ∈ ker A. Then

z ᵀc = zᵀAy = (Az)ᵀy = 0,

using symmetry of A. Hence xᵀc = cᵀA†c = v, and

v = c_Iᵀ A_II⁻¹ c_I.

**(d) Cramer's rule.** Write c = c′/s with c′ integral. Also A_II⁻¹ = D·K_II⁻¹ and K_II⁻¹ = adj(K_II)/det K_II. This gives

v = D · c′_Iᵀ adj(K_II) c′_I / (s² det K_II).

The numerator is an integer, so the reduced denominator divides s² det K_II.

**(e) Hadamard's inequality** for the positive definite integral matrix K_II gives

0 < det K_II ≤ ∏_{i∈I} K_ii ≤ (hD)^r ≤ (hD)^n,

where the last step uses hD ≥ 1. Therefore

**q := den(v) ≤ s²(hD)^r ≤ s²(hD)^n =: Q.**

**Rank zero.** Here A = 0, so c = 0 and v = 0, with denominator 1 (empty determinant = 1). The bound holds. The hypothesis v ≥ α > 0 is then impossible, so part 2 is vacuous in this case.

## 2. The separation bound (Liouville's argument)

**Lower bound on |P(v)|.** P is irreducible over ℚ of degree d ≥ 2, since α is irrational. So P has no rational root, and P(v) ≠ 0. This also gives v ≠ α, so v > α. The number q^d P(v) is a nonzero integer, hence

|P(v)| ≥ q^(−d) ≥ Q^(−d) = 1 / (s^(2d) h^(nd) D^(nd)).

**Mean-value step.** If v − α ≥ 1, the claim holds. Otherwise α < v < α + 1 < R. The mean-value theorem gives

P(v) = P(v) − P(α) = P′(ξ)(v − α) for some ξ ∈ (α, v).

Since 0 < ξ < R,

|P′(ξ)| ≤ Σ_{i=1}^d i|P_i| R^(i−1) = M.

Also M ≥ d|P_d| > 0. Hence

v − α ≥ |P(v)| / M ≥ 1 / (M s^(2d) h^(nd) D^(nd)).

The constants are correct. P₀ is rightly absent from M, and R^(i−1) is legitimate only because ξ > 0.

**Where the argument would break:**
- If α could be negative, you would need |α| + 1 < R.
- If α were rational, P(v) = 0 would be possible.
- Without PSD, Hadamard's inequality fails. For example, [[0,1],[1,0]] has zero diagonal but determinant −1. Rationality survives, but the h-bound on the denominator does not.

The bound can be sharpened to use (hD)^r, and q divides s² det K_II.

## 3. The field-theoretic statement

Let A ∈ F^{n×n} be **symmetric**, c ∈ F^n, and Ax = c consistent.

- **The value lies in F.** Consistency over any extension is equivalent to consistency over F, because ranks are invariant under field extension (Rouché–Capelli). Gaussian elimination then yields a solution x ∈ F^n, so xᵀc ∈ F.
- **The value is well defined.** The argument in 1(c) works over any field, and characteristic zero is not needed. Equivalently, cᵀGc is the same for every generalized inverse G (any G with AGA = A).
- **Symmetry is essential.** For non-symmetric A, the quantity xᵀc can depend on which solution is chosen.
- **Caveat on "pseudoinverse".** If F ⊄ ℝ, the transpose-based Moore–Penrose inverse may not exist. Example over ℚ(i): A = [[1, i], [i, −1]] satisfies A² = 0, so no pseudoinverse exists. The value is still well defined: for c = (1, i), it equals 1. For F ⊂ ℝ, A† has entries in F (for symmetric A it is a polynomial in A over F).
- **Singular case.** Singularity changes nothing in the above.

**Limits of inferring degrees from the value.** The only valid inference is ℚ(v) ⊆ F. Hence the degree of v divides [F:ℚ] when F is finite over ℚ.

- **Individual coordinates are not forced to have degree d.** Take A = diag(1/√2, 1/√3) and c = (1, 1). Then x = (√2, √3) and v = √2 + √3 has degree 4, yet every coordinate has degree ≤ 2.
- **The value can have lower degree than the coordinates.** A = (1) and c = (√2) give v = 2.
- **Singular A makes the solution non-unique.** Solutions can be shifted by ker A, even by vectors with transcendental coordinates, without changing v. So no degree statement about "the" solution follows unless a canonical choice is fixed, such as A†c or the padded solution above.
- **Rational data forces a rational value.** With rational data, v ∈ ℚ, so v ≠ α for every irrational algebraic α. That is exactly what powers the gap in Part 2.

## Classical tools used

- Principal-minor (rank) property of symmetric/PSD matrices
- Cramer's rule / adjugate
- Moore–Penrose and generalized-inverse identities (AA†A = A, ker A ⊥ Range A)
- Hadamard's inequality
- Liouville's inequality |P(p/q)| ≥ q^(−d)
- Mean-value theorem
- Rank invariance under field extension (Rouché–Capelli)

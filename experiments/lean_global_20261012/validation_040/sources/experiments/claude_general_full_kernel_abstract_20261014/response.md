# Singular-kernel finiteness criterion and exact formula for Φ(B, δ, c)

**Standing hypotheses (S).** m, T ∈ ℤ with m ≥ 1 and T ≥ 1. B_e ≥ 0 for every cell e (zeros allowed). c > 0. δ ∈ H. Section 5 relaxes each of these.

**Notation.**
- Coordinates of V = ℝ^{T×m} are x_{t,i}.
- Π : V → H is the orthogonal projection, (Πx)_{t,i} = x_{t,i} − (1/m)Σ_j x_{t,j}.
- H^⊥ = span{u_1, …, u_T}, where (u_t)_{s,i} = [s = t].
- S = {e : B_e > 0} is the support of B.

---

## 0. The three objects: R, L, L_H

**Weighted incidence map.** Let W = ℝ^{cells × ordered pairs (s,t)}. Define R : V → W by

  (Rx)_{e,(s,t)} = √(B_e/2) · (x_{s,e_s} − x_{t,e_t}).

Then ‖Rx‖² = Q_B(x) by direct expansion. Let R_H = R|_H and define the symmetric bilinear form on H

  b(x,y) = ⟨Rx, Ry⟩,  so b(x,x) = Q_B(x) ≥ 0.

**Full-space Laplacian.** L = RᵀR on V. For a cell e set y_e = (x_{1,e_1}, …, x_{T,e_T}). The identity Σ_{s,t}(y_s − y_t)² = 2T‖Cy‖², with C = I − (1/T)𝟙𝟙ᵀ, gives

  Q_B(x) = T Σ_e B_e ‖C y_e‖² = ⟨x, Lx⟩,
  (Lx)_{t,i} = Σ_{e : e_t = i} B_e Σ_s (x_{t,i} − x_{s,e_s}).

**Restricted operator.** L_H := Π L|_H : H → H. Equivalently L_H = R_H^* R_H, where the adjoint is taken with respect to H's inner product. That adjoint automatically contains Π.

- For x, y ∈ H we have ⟨x, L_H y⟩ = ⟨x, Ly⟩. So L_H is self-adjoint and positive semidefinite on H, and ⟨x, L_H x⟩ = Q_B(x).
- A self-adjoint operator on H is determined by its quadratic form (polarization). So L_H is the *unique* self-adjoint operator on H with Q_B = ⟨·, L_H ·⟩. Every formula below is normalized against exactly this identity.

**L does not preserve H in general.** Take T = m = 2 and B_{(1,1)} = 1 as the only nonzero weight. For x = (a, −a | b, −b) ∈ H we get Lx = (a−b, 0 | b−a, 0), which is not in H. Hence L_H ≠ L|_H.

---

## 1. Kernel

**Proposition 1.** Q_B(x) = 0 ⇔ for every e ∈ S, all x_{t,e_t} (t = 1..T) coincide.

*Proof.*
- Q_B is a finite sum of terms (B_e/2)(x_{s,e_s} − x_{t,e_t})², each ≥ 0 because B_e ≥ 0. A finite sum of nonnegative reals is 0 iff every term is 0.
- If B_e > 0, the term vanishes iff x_{s,e_s} = x_{t,e_t}.
- Cells with B_e = 0 impose nothing. ∎

**Kernel as a subspace.**

  K := {x ∈ V : x_{s,e_s} = x_{t,e_t} for all e ∈ S and all s, t}.

- K is an intersection of kernels of linear functionals, hence a subspace.
- K = ker R = ker L. Since L = RᵀR, we have ⟨x, Lx⟩ = ‖Rx‖², so Lx = 0 ⇔ Rx = 0.

**Combinatorial description.** Form the hypergraph G_S:
- vertex set {(t,i)}, with Tm vertices;
- one hyperedge {(1,e_1), …, (T,e_T)} for each e ∈ S.

Then x ∈ K ⇔ x is constant on each hyperedge ⇔ x is constant on each connected component (by transitivity along paths). So:
- K = span{𝟙_C : C a component};
- dim K = number of components, with uncovered vertices counted as singleton components.

A component may contain several vertices of the same mode.

**Relevant restricted kernel.** For x ∈ H, ⟨x, L_H x⟩ = Q_B(x), so

  ker L_H = K ∩ H = ker R_H.

- For ⊆: L_H x = 0 ⇒ Q_B(x) = 0 ⇒ x ∈ K.
- For ⊇: x ∈ K ⇒ Lx = 0 ⇒ ΠLx = 0.

Write x = Σ_C α_C 𝟙_C. Then x ∈ H iff Σ_C n_{t,C} α_C = 0 for every t, where n_{t,C} = |C ∩ ({t} × [m])|. Hence K ∩ H ≅ ker N with N = (n_{t,C}), and

  dim(K ∩ H) = #components − rank N.

**Which kernel is the wrong one.** The relevant kernel is K ∩ H. It is not ker L = K, and not ΠK. For δ ∈ H we have ⟨δ, Πk⟩ = ⟨δ, k⟩, so "δ ⊥ ΠK" is the same as "δ ⊥ K", which is strictly stronger than needed (Example E1 below).

**Special cases.**

| Case | K | K ∩ H |
|---|---|---|
| B = 0 | V | H (dim T(m−1)) |
| T = 1 (Q_B ≡ 0) | V | H |
| m = 1 | span 𝟙 if B_{(1..1)} > 0 and T ≥ 2; else V | {0} (since H = {0}) |
| G_S connected | span 𝟙_V | {0}, because 𝟙_V has mode sums m ≠ 0 |
| Disconnected | ≥ 2 component indicators | possibly nonzero |

**Example E2 (extra kernel direction).** T = m = 2, S = {(1,1), (2,2)}.
- Components are C₁ = {(1,1), (2,1)} and C₂ = {(1,2), (2,2)}.
- N = [[1,1],[1,1]], so K ∩ H = span k with k = 𝟙_{C₁} − 𝟙_{C₂} = (1, −1 | 1, −1).

**Reference couplings.** The finiteness criterion depends on B only through S. If supp B₀ ⊆ supp B, then K_B ⊆ K_{B₀}, so δ ⊥ K_{B₀} ∩ H implies δ ⊥ K_B ∩ H. The converse fails.

Concretely, let B₀ have full support. Then K_{B₀} ∩ H = {0}, so every δ is orthogonal to it. But δ = k from E2 gives Φ(B, δ, c) = +∞, as shown in §2.

---

## 2. Finiteness criterion

**Theorem 2.** Under (S): Φ < ∞ ⇔ δ ⊥ (K ∩ H). Otherwise Φ = +∞. In every case Φ ≥ J(0) = 0.

**(⇒) Divergence.** Suppose k ∈ K ∩ H and ⟨δ, k⟩ ≠ 0. Since Q_B(sk) = 0,

  J(sk) = −(c/T) s ⟨δ, k⟩.

Since c/T ≠ 0, letting s → −sign⟨δ,k⟩ · ∞ sends J(sk) → +∞.

For E2 with δ = k: J(sk) = −(c/2)·4s → +∞ as s → −∞.

**(⇐) Existence of a normal-equation solution.**

**Lemma A (finite dimension, essential).** Let U be a finite-dimensional real vector space, b a symmetric bilinear form on U with radical N = {v : b(v,·) = 0}, and φ ∈ U* with φ|_N = 0. Then there exists v ∈ U with b(v,·) = φ.

*Proof.* Define A : U → U* by v ↦ b(v,·). Then ker A = N, and range A ⊆ N⁰ (the annihilator of N), by symmetry of b. By rank–nullity and the annihilator-dimension formula (both need finite dimension):

  dim range A = dim U − dim N = dim N⁰.

A subspace with the same finite dimension as a subspace containing it is equal to it, so range A = N⁰ ∋ φ. ∎

**Applying Lemma A.**
- Take U = H, the form b, and φ = ⟨δ,·⟩|_H.
- Since b ≥ 0, b(v,v) = 0 ⇒ Rv = 0 ⇒ b(v,·) = 0. So the radical is N = ker R_H = K ∩ H.
- The hypothesis gives φ|_N = 0, so Lemma A produces v ∈ H with

  (NE) b(v, y) = ⟨δ, y⟩ for all y ∈ H, equivalently L_H v = δ (because δ ∈ H).

Theorem 3 then shows Φ = (c²/2m) Q_B(v) < ∞. ∎

---

## 3. Exact value, all maximizers, Moore–Penrose

**Theorem 3.** Assume (S) and δ ⊥ (K ∩ H). Let v ∈ H be any solution of (NE), and set x̂ = −(cT/m) v. Then:

(a) For every x ∈ H:
  J(x) = (c²/2m) Q_B(v) − (m/2T²) Q_B(x − x̂).

(b) Φ = (c²/2m) Q_B(v) = (c²/2m) ⟨δ, v⟩, and the supremum is attained.

(c) The set of maximizers is exactly x̂ + (K ∩ H).

(d) ⟨δ, v⟩ does not depend on which solution v is chosen.

(e) Moore–Penrose form: Φ = (c²/2m) ⟨δ, L_H⁺ δ⟩, and x_* = −(cT/m) L_H⁺ δ is the unique minimum-norm maximizer. **Both stated formulas are verified.**

(f) Rayleigh form, with no solve required:
  Φ = (c²/2m) · sup_{y ∈ H, Q_B(y) > 0} ⟨δ, y⟩² / Q_B(y).

**Proof of (a).** Expand Q_B(x − x̂) = Q_B(x) − 2b(x̂, x) + Q_B(x̂). Using b(x̂, x) = −(cT/m)⟨δ, x⟩ and Q_B(x̂) = (c²T²/m²) Q_B(v), multiply by m/(2T²):

  (m/2T²) Q_B(x − x̂) = (m/2T²) Q_B(x) + (c/T)⟨δ, x⟩ + (c²/2m) Q_B(v).

Rearranging gives (a). This is a field identity; it needs m ≠ 0 and T ≠ 0.

**Proof of (b) and (c).** Q_B ≥ 0, so J(x) ≤ (c²/2m) Q_B(v), with equality iff Q_B(x − x̂) = 0, i.e. x − x̂ ∈ K ∩ H. Taking y = v in (NE) gives Q_B(v) = b(v,v) = ⟨δ, v⟩.

**Proof of (d).** Let v and v′ both solve (NE). Then b(v − v′, ·) = 0 on H, and

  ⟨δ, v − v′⟩ = b(v, v − v′) = b(v − v′, v) = 0.

The solution set of (NE) is v + K ∩ H.

**Proof of (e).**
- By the spectral theorem on the finite-dimensional space H, L_H⁺ = Σ_{λ>0} λ⁻¹ P_λ.
- L_H L_H⁺ is the orthogonal projection onto range L_H = H ⊖ ker L_H.
- So for δ ⊥ ker L_H, the vector v = L_H⁺ δ solves (NE), and it lies in (ker L_H)^⊥. That makes it the unique minimum-norm solution.
- Then use (b) and (c).

**Trap.** If δ is not orthogonal to K ∩ H, the expression (c²/2m)⟨δ, L_H⁺δ⟩ is still a finite number, but Φ = +∞. The pseudoinverse formula must be guarded by the kernel condition.

**Proof of (f).**
- Φ = sup_{y ∈ H} sup_{s ∈ ℝ} J(sy).
- For Q_B(y) > 0, maximizing the one-variable concave quadratic in s gives c²⟨δ,y⟩²/(2m Q_B(y)).
- For Q_B(y) = 0, the inner supremum is 0 or +∞.
- Under (NE), Cauchy–Schwarz for b gives ⟨δ,y⟩² = b(v,y)² ≤ Q_B(v) Q_B(y), with equality at y = v. ∎

### Why the full-space pseudoinverse is wrong

**Example E1.** T = m = 2, B_{(1,1)} = 1 only, δ = (1, −1 | −1, 1) ∈ H.

- **Direct computation.** H = {(a, −a | b, −b)}, Q_B = (a − b)², and ⟨δ, x⟩ = 2(a − b). With u = a − b, J = −cu − u²/4. The maximum is **Φ = c²**, attained at u = −2c.
- **Kernel condition.** K ∩ H = span(1, −1 | 1, −1), and δ ⊥ K ∩ H, so Φ is finite.
- **Restricted formula.** L_H⁺ δ = δ, so (c²/4)·⟨δ,δ⟩ = (c²/4)·4 = c² ✓. Also x_* = −cδ, which gives u = −2c ✓.
- **Full-space L.** L acts on span(e₁₁ − e₂₁) with eigenvalue 2 and is zero elsewhere. This gives L⁺δ = (½, 0 | −½, 0) and ⟨δ, L⁺δ⟩ = 1, i.e. the value c²/4. **This is wrong by a factor of 4.**
- Moreover δ ∉ range L (δ has an e₁₂ component). The full-space problem sup_V J is actually +∞, obtained by moving x₁₂ freely. So "δ ⊥ ker L" also fails, even though Φ is finite.

**General statement.**
- If δ ∈ range L, then (c²/2m)⟨δ, L⁺δ⟩ = sup_V J ≥ Φ. Equality holds iff some V-maximizer lies in H.
- Sufficient condition for agreement: L(H) ⊆ H. Then L also preserves H^⊥ and L⁺|_H = L_H⁺.
- Correct full-space formula: (ΠLΠ)⁺ = L_H⁺ ⊕ 0_{H^⊥}, so Φ = (c²/2m)⟨δ, (ΠLΠ)⁺ δ⟩.
- Equivalent KKT system: Lx + Σ_t λ_t u_t = −(cT/m)δ, with x ∈ H.

**Coordinate trap.** Suppose H is parametrized non-orthonormally by x = Ey (for example, by eliminating x_{t,m}).
- The correct value is (c²/2m) dᵀ M⁺ d, with d = Eᵀδ and M = EᵀLE.
- The value is basis-invariant. The minimum-norm representative is not: in general E M⁺ Eᵀ ≠ L_H⁺.

---

## 4. Constructive route for Lean

This route avoids any pseudoinverse or spectral API and uses only the weak form (NE). Carry 0 < m and 0 < T as explicit hypotheses: Lean's convention x/0 = 0 lets the formula typecheck, and silently evaluate to 0, when m = 0 or T = 0.

1. **Norm identity.** ‖Rx‖² = Q_B(x). This is finite-sum algebra; it uses √(B_e/2) and B_e ≥ 0.
2. **Form algebra.** b is bilinear and symmetric, and
   - Q_B(x + y) = Q_B(x) + 2b(x,y) + Q_B(y);
   - Q_B(sx) = s² Q_B(x).
3. **Kernel.** Q_B(x) = 0 ⇔ Rx = 0 ⇔ the support equalities of Prop. 1 hold. This uses "a sum of nonnegatives is zero iff each term is zero".
4. **Radical.** For x ∈ H: (∀y ∈ H, b(x,y) = 0) ⇔ Rx = 0. Forward direction: take y = x. Backward: immediate.
5. **Divergence.** If k ∈ H, Rk = 0 and ⟨δ,k⟩ ≠ 0, then J is unbounded above on H.
6. **Lemma A.** Rank–nullity plus dim N⁰ = dim U − dim N, plus "equal finite dimension and inclusion imply equality". This is the only point where finite dimension is used.
   - Alternative proof: φ vanishes on ker R_H, so φ factors as ψ ∘ R_H on range R_H. Extend ψ, apply Riesz in W, then project the representing vector onto range R_H.
7. **Completion of squares.** Identity (a), obtained by `field_simp` and `ring` from items 2 and (NE).
8. **Value, attainment, maximizer set, and independence of v.** Items 3(b)–(d).
9. **Optional.** Moore–Penrose identification (e) and the Rayleigh form (f).

The final theorem reads:

  Φ = (if ∃ k ∈ H, Rk = 0 ∧ ⟨δ,k⟩ ≠ 0 then ⊤ else (c²/2m)⟨δ,v⟩)

for any solution v of (NE), and such a v exists in the second case.

---

## 5. Hypotheses: what fails, and which hypotheses the formula actually needs

**c = 0.**
- J = −(m/2T²)Q_B ≤ 0, so Φ = 0 for every δ.
- The "iff" in Theorem 2 fails: Φ is finite even when δ is not orthogonal to K ∩ H.
- The formula with c² is still correct (it gives 0). The maximizer set becomes K ∩ H.
- The criterion needs only **c ≠ 0**. For c < 0 every statement holds unchanged, with x̂ = −(cT/m)v. So "c > 0" is an interpretive choice, not a mathematical requirement.

**m = 0 or T = 0.**
- In both cases V = ℝ⁰ and Φ = J(0) = 0.
- The coefficients c/T, m/(2T²) and the formula's c²/(2m) are mathematically undefined.
- In Lean they silently become 0, so the "formula" is vacuous.
- The formula requires m, T ≥ 1.

**m = 1 or T = 1 (degenerate but allowed).**
- m = 1: H = {0}, so Φ = 0 and δ = 0 is forced.
- T = 1: Q_B ≡ 0, so Φ < ∞ ⇔ δ = 0.
- Both are consistent with Theorems 2 and 3 (L_H = 0, L_H⁺ = 0).

**B has negative entries.** Prop. 1, the map R, and "δ = 0 ⇒ Φ = 0" all fail.
- B_{(1,1)} = −1 alone (T = m = 2): Q_B = −(a − b)², so Φ = +∞ even at δ = 0.
- **E3:** full support with B_{(1,1)} = −1 and all other weights 1.
  - Q_B|_H = 2(a + b)². This is PSD on H, but its kernel span(1, −1 | −1, 1) is not the support-predicted kernel, which is {0}.
  - For δ = (1, −1 | −1, 1), Φ = +∞.
- General correct statement: Φ < ∞ ⇔ (L_H ⪰ 0 and δ ⊥ ker L_H), and then Theorem 3 holds verbatim.
- So the **formula** needs only L_H ⪰ 0. The **support/component description** of the kernel needs B ≥ 0.

**δ not centered.**
- For x ∈ H, ⟨δ, x⟩ = ⟨Πδ, x⟩. Hence Φ(B, δ, c) = Φ(B, Πδ, c).
- The criterion "δ ⊥ K ∩ H" is unchanged, and (NE) in weak form is unchanged.
- But L_H v = δ has **no** solution in H, because range L_H ⊆ H. One must write L_H v = Πδ, Φ = (c²/2m)⟨Πδ, L_H⁺ Πδ⟩, and x_* = −(cT/m) L_H⁺ Πδ.
- Strict positivity fails: δ ∈ H^⊥ \ {0} gives Φ = 0.
- So centering is needed for type-correctness of L_H⁺δ and for positivity, not for the value.

**Positivity.** Assume c > 0 and δ ∈ H \ {0}.

- Since −εδ ∈ H,
  J(−εδ) = (c/T)ε‖δ‖² − (m/2T²)ε² Q_B(δ),
  which is > 0 for all sufficiently small ε > 0.
- So Φ > 0, whether Φ is finite or +∞.
- When Q_B(δ) > 0 we get the explicit bound Φ ≥ c²‖δ‖⁴ / (2m Q_B(δ)).
- This argument does not even need B ≥ 0. For c < 0, use +εδ instead.
- In the finite case there is a second proof: if Q_B(v) = 0, then b(v,·) = 0, so ⟨δ,·⟩|_H = 0, so δ = 0.

**δ = 0 with B ≥ 0.** J = −(m/2T²)Q_B ≤ 0 = J(0), so Φ = 0. This fails for indefinite B (first bullet of the negative-entries case).

---

## Verdicts

| Claim | Status |
|---|---|
| 1. Kernel characterization | True for B ≥ 0. The relevant kernel is K ∩ H = ker L_H, not ker L or ΠK. |
| 2. Finite ⇔ δ ⊥ K ∩ H | True under (S), for any c ≠ 0. The proof needs Lemma A (finite dimension). |
| 3. Φ = (c²/2m)⟨δ, L_H⁺δ⟩, x_* = −(cT/m)L_H⁺δ | True, guarded by the kernel condition, with Q_B = ⟨x, L_H x⟩ exactly. Maximizers are x_* + K ∩ H. The full-space L⁺ is wrong (E1). |
| Orthogonality to a reference B₀'s kernel | Sufficient iff supp B₀ ⊆ supp B. Not sufficient in general (E2). |
| 5. Positivity | Φ > 0 for nonzero centered δ and any c ≠ 0. Φ = 0 at δ = 0 requires B ≥ 0. |

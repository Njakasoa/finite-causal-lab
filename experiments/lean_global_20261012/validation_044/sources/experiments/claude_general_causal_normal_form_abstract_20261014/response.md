# The calendar bridge for finite causal memory: proofs, regularization, and a Lean dependency plan

## Verdict

The conjectured identity holds as stated, for all n, m ≥ 1 and T ≥ 2:

> **ε\* = 1 − M(n,m,T)^(−T)**

The infimum over machines is attained by an explicit m-state calendar machine. That machine is chosen before p and π. Its guarantee holds for every preparation and every adaptive randomized tester.

The proposed shortcut (item 1) is valid. It makes backward redirection unnecessary. Everything below is a paper proof. **Nothing here has been machine-checked.** The results are standard in flavour: Hölder/Young duality and a coupling-free domination argument. No novelty is claimed.

---

## 0. Conventions and standing hypotheses

- **Index sets.**
  - Labels and actions: L = ℤ/nℤ.
  - States: S, with |S| = m.
  - Rounds: [T] = {0,…,T−1}.
  - History: h_t = (a_0,y_0,…,a_{t−1},y_{t−1}).
  - Transcript: τ = h_T. The transcript contains **neither the label nor the states**.
- **Total variation.** TV(P,P′) = max_{B ⊆ 𝒯} |P(B) − P′(B)| = Σ_τ (P(τ) − P′(τ))⁺. The second equality uses that both are probability vectors on the finite set 𝒯.
- **Tester.** A tester is a seed space (Ω, μ), independent of everything else, together with deterministic maps π_{ω,t} : H_t → L. Define the *strategy weight*
  σ_π(τ) = μ{ω : π_{ω,t}(h_t(τ)) = a_t for all t}.
  This needs ω ↦ π_{ω,t}(h) to be measurable, which is automatic for finite Ω. A behavioral tester π_t(a | h) instead has σ_π(τ) = Π_t π_t(a_t | h_t(τ)).
- **Machine semantics (chain rule).** Define the action-conditioned output kernel
  W_M(y | a, i) := Σ_{s ∈ S^{T+1}} E(s_0|i) Π_t Q_t(y_t, s_{t+1} | s_t, a_t).

**Lemma 0 (factorization).** For every machine M, preparation p and tester π:

- P_M(τ) = σ_π(τ) · Σ_i p(i) W_M(y | a, i)
- P_id(τ) = σ_π(τ) · Σ_i p(i) Π_t 𝟙[y_t = i + a_t]

The **same** σ_π appears in both.

*Proof.* Fix ω. Sequential sampling with fresh randomness (conditional on the current state and current action) gives the joint weight
p(i) E(s_0|i) Π_t 𝟙[a_t = π_{ω,t}(h_t)] Q_t(y_t, s_{t+1} | s_t, a_t).
The indicator product equals 𝟙[ω ∈ Ω_τ] and does not depend on (i, s). Sum over states, then integrate over ω, using independence of ω from (i, machine). ∎

Lemma 0 is where the hypotheses enter:

- Q sees only (t, s, a_t).
- There is no seed shared by E and Q.
- The tester's seed is independent of the label and the machine.

---

## 1. The shortcut: valid for all T ≥ 1 and all encoders

Fix any machine M and the constant-zero tester. Define:

- e_t(s,i) := Σ_{s′} Q_t(i, s′ | s, 0). Each row e_t(s,·) is a probability vector on L, because Q_t(·,·|s,0) is normalized on L × S.
- P_i(M) := W_M((i,…,i) | 0, i).
- f_t(i) ∈ argmax_s e_t(s,i), with ties broken arbitrarily.

**Lemma 1.1 (suffix bound).** Let K_t : S×S → [0,∞) satisfy Σ_{s′} K_t(s,s′) ≤ κ_t for every s, and let E be a probability on S. Then
Σ_{s ∈ S^{T+1}} E(s_0) Π_{t<T} K_t(s_t, s_{t+1}) ≤ Π_t κ_t.

*Proof.* Set V_T ≡ 1 and V_t(s) := Σ_{s′} K_t(s,s′) V_{t+1}(s′). Downward induction gives 0 ≤ V_t ≤ Π_{u≥t} κ_u. Exchanging finite sums, the path sum equals Σ_s E(s) V_0(s) ≤ max V_0. ∎

Apply this with K_t(s,s′) = Q_t(i, s′ | s, 0) and κ_t = e_t(f_t(i), i). This gives
**P_i(M) ≤ Π_t e_t(f_t(i), i)**
for every label, every encoder (randomized or not) and every T.

**Lemma 1.2 (pruning).** For each occupied block (t,s), pick a representative r_t(s) ∈ f_t^{−1}(s). For j ∈ f_t^{−1}(s), set
b_t(s,j) := e_t(s,j) + 𝟙[j = r_t(s)] · Σ_{k ∉ f_t^{−1}(s)} e_t(s,k),
and set b_t(s,j) := 0 off the block. Unused rows are arbitrary.

Then b_t(s,·) is normalized and supported on the block, with b_t(s,j) ≥ e_t(s,j) on the block. The relevant coordinates (t, f_t(i), i) all lie in-block. Hence
**R_i ≥ Π_t e_t(f_t(i),i) ≥ P_i(M)** for every i.

The representative variant always works, because the row mass is exactly 1. Plain renormalization would fail when an occupied block has zero e-mass.

**Corollary 1.3.** min_i P_i(M) ≤ max_b min_i R_i(f^M, b) = ν(A_{f^M})^{−T} ≤ M(n,m,T)^{−T}.

- The middle equality is Theorem 2.6.
- The last inequality holds because A_{f^M} is a mass-n integer tensor.

**Scope.** This domination concerns *only* the zero-action, constant-word success of the original machine. It says nothing about M under adaptive testers, and nothing of that kind is needed. The upper bound is proved for a *different* machine (§3), whose behaviour is action-covariant.

---

## 2. Fixed-calendar equality: max_b min_i R_i = ν(A_f)^(−T)

**Definitions.**

- K_t = {x ∈ [0,∞)^S : Σ_s x(s)^T = 1}, and K = Π_t K_t. Each K_t is compact and nonempty.
- For a real tensor A ≥ 0 on S^T: F_A(x) = Σ_e A(e) Π_t x_t(e_t), and ν(A) := max_K F_A. The maximum is attained because F_A is a continuous polynomial on a compact set.
- **Fiber identity:** F_{A_f}(x) = Σ_{i∈L} w_i(x), where w_i(x) := Π_t x_t(f_t(i)). This holds because A_f(e) = #{i : f(i) = e}.

**Lemma 2.1 (basic facts about ν).**

1. *Monotone.* If A ≤ A′ pointwise, then ν(A) ≤ ν(A′).
2. *Subadditive.* ν(A + B) ≤ ν(A) + ν(B).
3. *All-ones bound.* For the all-ones tensor J, ν(J) ≤ m^T, since x_t(s) ≤ 1 on K_t.
4. *Range.* For an integer A of mass n ≥ 1: 1 ≤ max_e A(e) ≤ ν(A) ≤ n.
   - Lower bound: take x_t = 𝟙_{e_t} for a cell e with A(e) ≥ 1.
   - Upper bound: use x ≤ 1.

So ν > 0 and ν^(−T) ∈ [n^(−T), 1].

**Normalization warning.** F is 1-homogeneous in each block x_t, so ν = max F(x) / Π_t ‖x_t‖_T. By AM–GM, Π_t ‖x_t‖_T ≤ (1/T) Σ_t ‖x_t‖_T^T, so this also equals the maximum under the *global* constraint Σ_t Σ_s x_t(s)^T = **T**.

The global constraint "= 1" gives ν/T instead, which yields a wrong formula. The exponent T in ℓ_T is forced by the T-fold Hölder/AM–GM argument below.

**Lemma 2.2 (AM–GM).** For u_1,…,u_T ≥ 0: Π_t u_t ≤ (1/T) Σ_t u_t^T.

### Proposition 2.3 (upper bound: no emission rule beats ν^(−T))

Claim: for every emission calendar b, min_i R_i ≤ ν(A_f)^(−T).

*Proof.*

1. Let r = min_i R_i. If r = 0 there is nothing to prove, so assume r > 0.
2. Fix x ∈ K and set u_t(i) := x_t(f_t(i)) · b_t(f_t(i), i)^{1/T}.
3. Then Π_t u_t(i) = w_i(x) R_i^{1/T} ≥ r^{1/T} w_i(x).
4. For each t:
   Σ_i u_t(i)^T = Σ_s x_t(s)^T · Σ_{i ∈ f_t^{−1}(s)} b_t(s,i) ≤ Σ_s x_t(s)^T = 1.
   Unoccupied s contribute nothing.
5. By Lemma 2.2: r^{1/T} F_{A_f}(x) ≤ Σ_i (1/T) Σ_t u_t(i)^T ≤ 1.
6. Taking x to be a maximizer gives ν ≤ r^(−1/T). ∎

Zeros are harmless throughout this argument, and there are no denominators.

### Lemma 2.4 (linear maximization on K_t, with the equality case)

Let T ≥ 2, q = T/(T−1), and G ∈ (0,∞)^S. Then for every z ∈ K_t:

- ⟨z, G⟩ ≤ ‖G‖_q, with equality **iff** z = g^{1/(T−1)}, where g := G/‖G‖_q.
- Consequently, any maximizer z satisfies z > 0 and G(s) = ⟨z,G⟩ · z(s)^{T−1} for all s.

*Proof.*

1. Young's inequality: for a, c ≥ 0, ac ≤ a^T/T + c^q/q, with equality iff a^T = c^q.
2. Summing over s with Σ z^T = Σ g^q = 1 gives ⟨z, g⟩ ≤ 1/T + 1/q = 1.
3. Equality forces equality termwise, so z^T = g^q, i.e. z = g^{q/T} = g^{1/(T−1)} > 0.
4. This z lies in K_t and attains the bound.
5. Then z^{T−1} = g = G/‖G‖_q and ⟨z,G⟩ = ‖G‖_q. ∎

T ≥ 2 is used here. For T = 1 the maximizer over the simplex is not unique, and a separate argument would be needed; it is not attempted.

### Proposition 2.5 (regularized construction)

**What must be regularized.** Regularize the **tensor on S^T, on every cell**, including zero cells and cells through unused states:
A^δ := A_f + δJ, with δ > 0.

Regularizing only the label–edge incidence weights (positive weights c_i on existing labels) is not enough. It does not make G_t(s) > 0 on unused states, nor on blocks whose labels all carry other zero coordinates.

*Concrete example.* Take n = 3, m = 2, T = 2, with A_00 = 2 and A_11 = 1.

- F = 2x_0y_0 + x_1y_1 ≤ 2⟨x,y⟩ ≤ 2.
- Equality forces x_1y_1 = 0 and x = y. So the unique maximizer is x = y = e_0.
- The label in cell (1,1) therefore gets KKT weight 0, and its block has x = 0, so the naive recipe is 0/0.
- This persists for any incidence weights with c_0 + c_1 > c_2.

That example happens to be patchable. For T ≥ 3 we do not attempt to rule out a label of zero KKT weight sitting in a positive-weight block, which would give R_i = 0. Tensor regularization makes the whole case analysis unnecessary.

**Construction.** Let x\* maximize F_{A^δ} over K, and let F\* := ν(A^δ) ≥ ν(A_f) ≥ 1.

1. **Positivity.** For each t, s define
   G_t(s) := Σ_{e: e_t = s} A^δ(e) Π_{u≠t} x\*_u(e_u).
   Then G_t(s) ≥ δ Π_{u≠t} Σ_{s′} x\*_u(s′) > 0, because each x\*_u is nonzero (its ℓ_T-norm is 1).
2. **Block optimality.** z ↦ F(x\*_{−t}, z) = ⟨z, G_t⟩, and x\*_t maximizes it on K_t. By Lemma 2.4, x\*_t > 0 and G_t(s) = F\* · x\*_t(s)^{T−1}.
3. **Cell weights.** Put w_e := Π_t x\*_t(e_t) > 0. Then the key identity is
   Σ_{e: e_t = s} A^δ(e) w_e = x\*_t(s) G_t(s) = F\* · x\*_t(s)^T > 0.
4. **Parallel labels.** Each real label i in cell e = f(i) receives the per-unit share
   b̃_t(s,i) := w_{f(i)} / (F\* x\*_t(s)^T), for s = f_t(i).
   For an occupied block (t,s):
   Z_t(s) := Σ_{i ∈ f_t^{−1}(s)} b̃_t(s,i) = Σ_{e_t = s} A_f(e) w_e / (F\* x\*_t(s)^T).
   Since A_f ≤ A^δ, we get Z_t(s) ≤ 1. Since the block contains a real label and w > 0, Z_t(s) > 0.
5. **Discard artificial mass.** Set b_t(s,i) := b̃_t(s,i) / Z_t(s) ≥ b̃_t(s,i).
   - The δ-mass on artificial cells and on empty fibers (A_f(e) = 0) carries no labels and is discarded by this renormalization. Renormalizing only increases the real labels' entries.
   - Unoccupied rows are arbitrary.
6. **Cancellation.** Using Π_t x\*_t(f_t(i))^T = w_{f(i)}^T:
   R_i ≥ Π_t w_{f(i)} / (F\* x\*_t(f_t(i))^T) = w_{f(i)}^T / (F\*^T w_{f(i)}^T) = **ν(A^δ)^(−T)** for every label i.

Every denominator is justified: F\* ≥ 1, x\* > 0, and Z_t(s) > 0 on occupied blocks.

### Theorem 2.6

For every calendar f: max_b min_i R_i = ν(A_f)^(−T), and the maximum is attained.

*Proof.*

1. By Lemma 2.1, ν(A_f) ≤ ν(A^δ) ≤ ν(A_f) + δ m^T. So ν(A^δ) → ν(A_f) as δ → 0.
2. Proposition 2.5 gives sup_b min_i R_i ≥ ν(A_f)^(−T).
3. The feasible set of b is compact: the occupied rows form a product of simplices on blocks, and unused rows do not affect R. The map b ↦ min_i R_i is continuous, so the supremum is a maximum.
4. Proposition 2.3 gives the matching ≤. ∎

This holds with zero cells, unused states, repeated edges and disconnected support. No connectivity of the support is used anywhere.

---

## 3. The calendar machine and the universal bounds

### Calendar realization

**Every mass-n integer tensor arises as some A_f.** List the cells with multiplicity, choose a bijection L ≅ {(e,k) : k < A(e)}, and set f(i) := e. Conversely, Σ_e A_f(e) = n by a fiberwise count. There are finitely many calendars (m^{nT}), so

M(n,m,T) = min_f ν(A_f) is a minimum over a finite nonempty set.

Integrality matters here: labels are atomic. A real-tensor relaxation would be a different quantity.

### The machine M\*

Take f\* attaining M and b\* attaining Theorem 2.6. Then min_i R_i = M^(−T). Fix any f_T (for example f_T := f_{T−1}), and define:

- E(s | i) = 𝟙[s = f_0(i)]
- Q_t(y, s′ | s, a) = b_t(s, y − a) · 𝟙[s′ = f_{t+1}(y − a)]

Properties:

- **Normalized.** Σ_{y,s′} Q_t = Σ_y b_t(s, y − a) = 1, because y ↦ y − a is a bijection of ℤ/n.
- **Within the machine class.**
  - It uses m states and action-before-observation.
  - Q_t reads only (t, s, a).
  - Its randomness is fresh: each draw j ~ b_t(s,·) depends only on the current state.
  - It uses no persistent seed.
- **Built before p and π.** It is fixed before p and π are chosen.

### Per-label domination

**Lemma 3.1.** For all i, all action sequences a, and all y:
W_{M\*}(y | a, i) ≥ R_i Π_t 𝟙[y_t = i + a_t].

*Proof.* If the indicator is 1, keep only the path s_t = f_t(i) and drop the remaining nonnegative terms. That path has weight Π_t b_t(f_t(i), i) = R_i. ∎

For point preparations this is an equality on the ideal support: only that path is possible, because E is a point mass and transitions are deterministic given j = y − a.

### Theorem 3.2 (upper bound)

Claim: for every p and every (randomized, adaptive) π,
TV(P_id, P_{M\*}) ≤ 1 − Σ_i p(i) R_i ≤ 1 − M^(−T).

*Proof.*

1. Let r := Σ_i p(i) R_i.
2. By Lemma 0 and Lemma 3.1:
   P_{M\*}(τ) ≥ σ_π(τ) Σ_i p(i) R_i 𝟙[y = i + a] ≥ (min_i R_i) · P_id(τ) pointwise.
   More finely, P_{M\*}(τ) ≥ σ_π(τ) Σ_i p(i) R_i 𝟙[y = i + a].
3. Hence Σ_τ (P_id − P_{M\*})⁺ ≤ Σ_τ σ_π(τ) Σ_i p(i)(1 − R_i) 𝟙[y = i + a] = 1 − r. The final equality holds because each label's ideal law is normalized. ∎

**How randomized testers are handled.** The seed enters only through σ_π, which is identical in both worlds. Mixing over the tester's seed is a mixture of transcript laws with equal weights in both worlds, and pointwise domination survives mixing. No mixing of machines occurs.

If the seed were recorded in the transcript, the bound would still hold, because it holds conditionally on each ω.

### Theorem 3.3 (lower bound)

Claim: for every machine M and every i,
TV(P_id(δ_i, 0), P_M(δ_i, 0)) ≥ 1 − P_i(M).

*Proof.* The ideal law is the point mass on τ_i = (0,i,…,0,i). Then P_id({τ_i}) − P_M({τ_i}) = 1 − P_i(M). ∎

Combined with Corollary 1.3: ε(M) ≥ 1 − min_i P_i(M) ≥ 1 − M^(−T).

### Main theorem

Combining the two bounds:

1 − M^(−T) ≤ inf_M ε(M) ≤ ε(M\*) ≤ 1 − M^(−T).

| Extremum | Attained? | Why |
|---|---|---|
| ν(A) | yes | compactness of K |
| M(n,m,T) | yes | finite set of calendars |
| max_b min_i R_i | yes | compactness of the emission simplices |
| inf_M ε(M) | yes, by M\* | Theorem 3.2 + lower bound |
| sup_{p,π} TV for M\* | yes | at p = δ_{i\*} with i\* ∈ argmin R_i, for **every** tester π (the TV equals 1 − R_{i\*}, by the equality case of Lemma 3.1) |

Two remarks:

- The quantifier order obtained is the strong one: ∃M ∀p ∀π. Against it stands ∀M ∃(point preparation, zero tester).
- Adaptivity gives the tester no extra power: ε\* = inf_M max_i (1 − P_i(M)).

---

## 4. Lean dependency plan, missing hypotheses, and status

### Hypotheses that must be stated explicitly

1. **T ≥ 2.** Needed for Lemma 2.4. The case T = 1 is plausibly true via a separate argument, but it is not covered here.
2. **No seed shared by E and Q.** This hypothesis is essential.
   - Counterexample if it is dropped: take m = 1, n = 2, and a shared uniform bit λ, with Q outputting λ + a.
   - Then P_i = 1/2 for both labels, so ε = 1/2 < 3/4 = 1 − 2^(−2).
   - In the proof, this hypothesis is used by Lemma 0 / Lemma 1.1.
3. **The clock is free.** Q_t may depend on t, and the calendar machine uses this. Time-homogeneous machines pose a different problem.
4. **What the transcript records.** The transcript excludes the label and the states.
5. **TV definition.** If TV is defined as half-L1, normalization of P_M must be proved. That proof is a suffix recursion.
6. **Label-dependent testers.** π depending on i for point preparations is harmless. The bounds hold for each pair (p, π).

### Suggested layering

| Layer | Content | Notes |
|---|---|---|
| L0 | AM–GM (`Real.geom_mean_le_arith_mean_weighted`); Young (`Real.young_inequality_of_nonneg`); **Young equality case** | The equality case may need a manual proof via `strictConcaveOn_log_Ioi`, plus a separate zero case. Then termwise equality from equality of sums (`Finset.sum_eq_sum_iff_of_le`). |
| L1 | K_t compact; ν as an attained max (`IsCompact.exists_isMaxOn`); monotonicity, subadditivity, ν(J) ≤ m^T, 1 ≤ ν ≤ n; fiber identity (`Finset.card_eq_sum_card_fiberwise`) | Avoid `sSup` junk values by working with the maximizer's existence. |
| L2 | Proposition 2.3 (no division); Lemma 2.4; Proposition 2.5; Theorem 2.6 via a δ → 0 limit plus compactness (`isCompact_stdSimplex`, continuity of `Finset.inf'`) | |
| L3 | Calendar ↔ tensor realization (`Fintype.card_sigma`, `Fintype.equivFinOfCardEq`); finite min (`Finset.exists_min_image`) | |
| L4 | Semantics: define laws as **closed-form forward path sums** (Lemma 0's formula) with σ_π as a black box. Prove normalization by **suffix recursion**, peeling the last round with `Fin.snoc` / `Fin.prod_univ_castSucc`. | A PMF-monad definition gives normalization for free but makes the algebra harder; if used, prove equivalence to the closed form once. |
| L5 | Lemma 1.1 (downward recursion on value functions); Lemma 1.2; Corollary 1.3 | |
| L6 | Lemma 3.1 (`Finset.single_le_sum`); domination ⇒ TV bound; point/zero-tester lower bound | |
| L7 | inf/sup assembly in ℝ with `ciSup_le`, `le_ciSup`, `ciInf_le`, `le_ciInf` | Supply `BddAbove` (TV ≤ 1) and `BddBelow` (≥ 0), and nonemptiness of the machine and tester types. |

**Testers in Lean.** Use behavioral kernels or a finite seed space. A general seed space needs measurability of ω ↦ π_ω and Bochner/lintegral bookkeeping. Kuhn's theorem is *not* required, because Lemma 0 only needs σ_π ≥ 0 together with the factorization.

**Mixtures over p.** These are linear and per-label. Prove domination for each δ_i, then sum. Joint convexity of TV is an alternative route that is not needed.

### Status

Everything above is an analytical argument. None of it has been compiled or machine-checked. The Mathlib lemma names are pointers and should be verified against your Mathlib version.

Sanity checks done by hand:

- **m = 1:** ε\* = 1 − n^(−T).
- **m ≥ n:** ε\* = 0, since ν = 1 for n diagonal unit cells, by Hölder.
- **n = 3, m = 2, T = 2:** here ν is the spectral norm of a 2×2 matrix. The best pattern has three distinct cells, giving ν = φ (the golden ratio), so ε\* = 1 − φ^(−2) = φ − 1 ≈ 0.618.

# Kuhn-type reduction for finite causal testers: proofs, measurable extension, minimax, and Lean plan

## Status

- **Nothing here has been machine-checked.** These are hand proofs that I checked by reasoning only. Any Mathlib identifier I mention is a suggestion, not a verified name.
- **Not novel.** Tasks A and B are an instance of Kuhn's theorem (1953): in a one-player, perfect-recall problem against nature, mixed and behavioral strategies give the same outcomes. `W_μ(h)` is the realization weight of sequence-form / realization-plan theory. Task C is a finite case of measurable mixed strategies (Aumann 1964).
- **Verdict on the suggested path.** It is correct. Seven refinements are listed in §7. The most important one: `V` must be defined directly, not as `W(child)`, because `O` may be empty.

---

## 0. Common setup

**Histories and nodes.**
- `H_k = (A×O)^k`, with `ε` the empty history.
- For `h ∈ H_k` with `k < T`, the child is `h·(a,y) ∈ H_{k+1}`.
- `a_j` and `h_{<j}` denote the j-th recorded action and the length-j prefix.

**Decision nodes.**
- `N = {(k,h) : k<T, h∈H_k}`. It is finite, with `|N| = Σ_{k<T} |A×O|^k`.
- Since `k = |h|`, we have `N ≅ {h : |h| < T}`.
- `D = A^N`. It is finite, and nonempty because `A ≠ ∅`. If `N = ∅` (for example `T = 0`), then `D` is a singleton.
- `Δ(X)` means nonnegative functions on `X` that sum to 1.

**Machine.**
- `E(s|i) ≥ 0` and `Q_k(y,s'|s,a) ≥ 0`.
- Where normalization (`Σ_s E = 1`, `Σ_{y,s'} Q_k = 1`) is actually used, I mark it **[norm]**. The core identities never use it.

**Generalized policies.** Let `p : N → (A → ℝ≥0)`, not necessarily normalized. Special cases:
- a behavioral policy `π`;
- a deterministic table `d`, via `p_d(a|n) = [a = d(n)]`.

**Causal prefix weights** (the joint weight of `(h_k, s_k)`):

```
P^p_i(ε, s)          = E(s|i)
P^p_i(h·(a,y), s')   = Σ_s P^p_i(h,s) · p(a|k,h) · Q_k(y,s'|s,a)      (k = |h| < T)
```

These encode the causal order: the action is read from `h` only (never from `s`), it is chosen before the output, and `(y, s')` is drawn jointly from `(s, a)`.

- By finite distributivity and induction, `P^p_i(h, s_k)` equals the sum over `s_0..s_{k-1}` of the path weight `E(s_0|i) Π_{j<k} p(a_j|j,h_{<j}) Q_j(y_j,s_{j+1}|s_j,a_j)`. So the recursion is the marginal of the actual finite path law.
- Everything below also holds verbatim with the full state path `(s_0..s_k)` in place of `s_k`.
- **Mixed law:** `P^μ_i := Σ_d μ(d) P^d_i`.
- **Preparation:** the joint weight of `(i, h_k, s_k)` is `ρ(i) P_i(h,s)`. The full transcript law is `L_ρ(h) = Σ_i Σ_s ρ(i) P_i(h,s)` for `h ∈ H_T`.

**Environment weight** (all actions forced):
```
G_i(ε,s) = E(s|i),     G_i(h·(a,y), s') = Σ_s G_i(h,s) Q_k(y,s'|s,a).
```
`G` depends only on `(M, i)`. Under [norm], for each fixed action sequence it is the interventional law of outputs and state. It is not a conditional probability.

**Policy weight:** `R_p(ε) = 1` and `R_p(h·(a,y)) = R_p(h) · p(a|k,h)`.

**Lemma F (factorization).** For every `p`, `i`, `k ≤ T`, `h ∈ H_k` and `s`:

  `P^p_i(h,s) = R_p(h) · G_i(h,s)`.

*Proof.* Induction on `k`.
- Base: both sides equal `E(s|i)`.
- Step: `Σ_s R_p(h)G_i(h,s) p(a|h) Q = R_p(h)p(a|h) Σ_s G_i(h,s)Q = R_p(h·(a,y)) G_i(h·(a,y),s')`. ∎

This uses only commutative-semiring algebra. It needs no normalization, no positivity and no nonemptiness.

**Consistent tables.** Define `C(ε) = D` and `C(h·(a,y)) = {d ∈ C(h) : d(k,h) = a}`.
- **Lemma C0:** `R_{p_d}(h) = 1[d ∈ C(h)]` (by induction).
- **Lemma C1:** `d ∈ C(h) ⇔ ∀ j<k, d(j, h_{<j}) = a_j` (by induction, using the prefix identities `(h·(a,y))_{<j} = h_{<j}` for `j ≤ k`). C1 is needed only to match your non-recursive definition.

**Corollaries.**
- `P^d_i(h,s) = 1[d∈C(h)] · G_i(h,s)`.
- `P^μ_i(h,s) = W_μ(h) · G_i(h,s)`, where `W_μ(h) = Σ_{d∈C(h)} μ(d)`.

The second corollary is the exact form of "the unweighted conditional machine prefix sum factors as W times an environment-only path weight".

---

## Task A: mixed → one behavioral policy

**Definitions.** Fix `a0 ∈ A`. For `(k,h) ∈ N`:
- `V_μ(h,a) = Σ_{d∈C(h), d(k,h)=a} μ(d)`. This is defined directly; when `O = ∅` there is no child to define it from.
- `π_μ(a|h) = V/W` if `W(h) > 0`, and `[a = a0]` otherwise.

`π_μ` depends only on `μ`, `T` and `a0`. It never looks at `M`, `i` or `ρ`.

**Lemmas.**

| | Statement | Proof |
|---|---|---|
| A1 | `W(ε) = 1` | `C(ε) = D`, and `μ ∈ Δ(D)` |
| A2 | `W(h·(a,y)) = V(h,a)` for every `y` | definition of `C` |
| A3 | `Σ_a V(h,a) = W(h)` | swap finite sums; `Σ_a [d(k,h)=a] = 1` because tables are total |
| A4 | `0 ≤ V(h,a) ≤ W(h)` | `μ ≥ 0`, sub-sum |
| A5 | `π_μ(·\|h) ∈ Δ(A)` | if `W>0`: A3 gives `W/W = 1`; if `W=0`: `Σ_a [a=a0] = 1` |
| A6 | **`W(h) · π_μ(a\|h) = V(h,a)`** (division-free) | if `W>0`: cancel; if `W=0`: A4 gives `V = 0 = W·π` |
| A7 | `R_{π_μ}(h) = W_μ(h)` for all `k ≤ T`, `h ∈ H_k` | induction: `R(h·(a,y)) = R(h)π = W(h)π =(A6) V =(A2) W(h·(a,y))` |

**Theorem A.** For all weight functions `E, Q` (in particular every causal machine, original or ideal), every `i`, every `k ≤ T`, `h ∈ H_k` and `s`:

  `P^{π_μ}_i(h,s) = R_{π_μ}(h) G_i(h,s) = W_μ(h) G_i(h,s) = P^μ_i(h,s)`.

Multiplying by `ρ(i)` gives equal joint laws of `(i, h_k, s_k)` for every `ρ`. Marginalizing gives equal prefix laws and, at `k = T`, equal full transcript laws. Because `π_μ` is fixed before `M` and `i`, the same policy works simultaneously for the original and ideal machines.

**Edge cases.**
- **`T = 0`.** `N = ∅` and `π_μ` is the empty function. `D = {∗}` and `μ = δ_∗`. Only `k = 0` occurs, where both sides equal `E(s|i)`.
- **Zero-probability histories.** There are two kinds: `W(h) = 0` (the tester never plays `h`'s actions) and `G_i(h,s) = 0` (the environment never produces it). `π_μ` branches only on `W`. No law identity divides by anything. A6 is the only place `W = 0` enters, and the value `a0` is multiplied by `W = 0`.
- **`O = ∅`.** `H_k = ∅` for `k ≥ 1`, and `N = {(0,ε)}` if `T ≥ 1`. If `T ≥ 1` and `S ≠ ∅`, no stochastic `Q_0` exists, so "for every machine" is vacuous. The algebraic Theorem A still holds for arbitrary weight functions, with no nonemptiness hypothesis.
- **`S = ∅` or `L = ∅`.** Both sides are empty sums or vacuous.
- **What is actually needed.** `A ≠ ∅` (for `a0`) and `μ ≥ 0` (for A4) are the only hypotheses used.

**Posterior corollary (proved, not assumed).**
- The joint weight of `(i, d, h_k = h, s_k = s)` is `ρ(i) μ(d) 1[d∈C(h)] G_i(h,s)`.
- If `ρ(i) W(h) G_i(h,s) > 0`, then `P(d | i, h, s) = μ(d) 1[d∈C(h)] / W(h)`. This is independent of `i` and `s`, by cancelling the positive factor `ρ(i) G_i(h,s)`.
- In the same way, `P(a_k = a | i, h, s) = V/W = π_μ(a|h)`.
- When the positivity hypothesis fails, the statement is vacuous. The proof of Theorem A does not use this corollary.

---

## Task B: behavioral → distribution on D

Let `π : N → Δ(A)`, with no positivity assumed. Define the product measure on tables:

  `μ_π(d) = Π_{n∈N} π(d(n)|n)`.

**B1 (normalization).** `Σ_{d∈A^N} Π_n π(d(n)|n) = Π_n Σ_a π(a|n) = 1`. This is distributivity of a finite product over finite sums. If `N = ∅`, both sides equal 1.

**B2 (locality).** If `|h'| ≤ k`, then for every `b`:

  `d ∈ C(h') ⇔ update(d, (k,h), b) ∈ C(h')`.

*Proof.* Induction on `h'`. `C(h')` reads only the nodes `(j, h'_{<j})` with `j < |h'| ≤ k`. Their time coordinate differs from `k`, so they are distinct from `(k,h)`. This is the "different nodes at different times" point. Distinctness is proved by comparing time coordinates, never by comparing histories of different types.

**B3 (splitting, division-free).** Let `n ∈ N` and let `P ⊆ D` be invariant under updates at `n`. Then

  `Σ_{d∈P, d(n)=a} μ_π(d) = π(a|n) · Σ_{d∈P} μ_π(d)`.

*Proof.*
1. Write `μ_π(d) = π(d(n)|n) · r(d)` with `r(d) = Π_{m≠n} π(d(m)|m)`. Then `r` is invariant under updates at `n`.
2. Let `K_b = Σ_{d∈P, d(n)=b} r(d)`. The map `d ↦ update(d,n,b')` is a bijection from the `b`-fiber of `P` to the `b'`-fiber, and it preserves `r`. So `K_b = K` does not depend on `b`.
3. Hence the left side is `π(a|n) K`, and `Σ_P μ_π = Σ_b π(b|n) K = K`. ∎

**B4.** Apply B3 with `P = C(h)` and `n = (k,h)`; B2 supplies the invariance. This gives

  `W_{μ_π}(h·(a,y)) = V_{μ_π}(h,a) = π(a|h) W_{μ_π}(h)`.

With `W(ε) = 1` (B1), induction yields `W_{μ_π}(h) = Π_{j<k} π(a_j | j, h_{<j}) = R_π(h)`. That is, `μ_π(C(h))` equals the product along the recorded path.

**Theorem B.** `P^π_i = R_π G_i = W_{μ_π} G_i = P^{μ_π}_i`, for all machines, all `i` and all `ρ` simultaneously.

**Remarks.**
- `μ ↦ π_μ` is not injective. Values at nodes with `W = 0` are free.
- The round trip satisfies `π_{μ_π} = π` on nodes with `W > 0`.
- Uniqueness: if some machine has `G > 0` everywhere (for example uniform outputs, which needs `O ≠ ∅`), then any equivalent behavioral policy must agree with `π_μ` on `W > 0`.

**Dependent types.**
- `N` is a Σ-type. A table is a function on `N`.
- Avoid ever transporting a history along `k = k'`.
- With the list encoding of §6, a node is just a list with a proof `length < T`. Proof irrelevance then makes node equality reduce to list equality.

---

## Task C: arbitrary measurable private seed

**Assumptions.**
- **(C1)** `(Ω, 𝓕, ℙ)` is a probability space.
- **(C2)** Give `A` the discrete σ-algebra. For each `n ∈ N`, the map `δ_n : Ω → A` is measurable, i.e. `{δ_n = a} ∈ 𝓕` for every `a`.
- **(C3, structural)** `ρ`, `E` and `Q` do not take `ω` as an argument.

No integrability assumption is needed.

**C-a (pushforward).**
- For each `d`, `{δ = d} = ⋂_{n∈N} {δ_n = d(n)}` is a finite intersection of measurable sets. If `N = ∅`, it is all of `Ω`.
- So `δ : Ω → D` is measurable, every subset of `D` being a finite union of singletons.
- The sets `{δ = d}` partition `Ω`, so `μ(d) := ℙ(δ = d)` satisfies `Σ_d μ(d) = ℙ(Ω) = 1` by finite additivity.

**C-b (the actual seeded law).** Let `X = L × S^{T+1} × (A×O)^T` (finite) and `x = (i, s_0, a_0, y_0, …, s_T)`.
- Define the deterministic path weight `p^d_i(x) = E(s_0|i) Π_{j<T} [d(j,h_j) = a_j] Q_j(y_j, s_{j+1} | s_j, a_j)`.
- Define the kernel `κ(ω, x) = ρ(i) p^{δ(ω)}_i(x)`.
- **Derived properties of κ.** `ω ↦ κ(ω,x) = f_x(δ(ω))` is measurable, since every function on discrete `D` is measurable. By [norm], `Σ_x κ(ω,x) = 1`, which together with `κ ≥ 0` gives `0 ≤ κ ≤ 1`. This is how boundedness is derived rather than postulated.
- **The joint law.** Define `Λ(B) = Σ_x ∫ 1_B(ω,x) κ(ω,x) dℙ` on `𝓕 ⊗ 2^X`. It is a probability measure: countable additivity follows from monotone convergence for each `x`, and the total mass is `∫ Σ_x κ = 1`.
- **Λ is the seeded causal process.** Its `Ω`-marginal is `ℙ`. Its conditional law of `x` given `ω` is `κ(ω,·)`: the tester plays `δ(ω)` and the simulator runs fresh kernel draws.
- **Independence is derived.** `Λ(F × {i} × …) = ℙ(F) ρ(i)`, so the seed and the label are independent.

**C-c (integration).**
- `ω ↦ κ(ω,x)` is the simple function `Σ_d f_x(d) 1_{δ=d}`.
- So `Λ(Ω × {x}) = Σ_d μ(d) ρ(i) p^d_i(x)`, by linearity only.
- Summing out the past states and the future rounds (the future sums equal 1 by [norm] and totality of `d`) gives `ρ(i) P^μ_i(h,s)`. By Theorem A this equals `ρ(i) P^{π_μ}_i(h,s)`.
- **Optional bridge.** If the simulator is implemented by independent randomization variables `U` (with `s_0 = e(i, U_0)` and `(y_t, s_{t+1}) = q_t(s_t, a_t, U_{t+1})`), Fubini–Tonelli shows the law equals `Λ`.

**Tester randomness covered by one initial seed.**

1. **Functional form.**
   - *Setup.* Noise variables `ζ, ξ_t, ξ'_t` have an arbitrary joint law, independent of `(i, U)`. Internal state starts at `m_0 = g(ζ)`. Actions are `a_t = f_t(m_t, h_t, ξ_t)`. Updates are `m_{t+1} = g_t(m_t, h_t, a_t, y_t, ξ'_t)`. All maps are measurable, and the state spaces `M_t` are arbitrary.
   - *Seed and table.* Take `ω = (ζ, ξ, ξ')`. Define `δ_{(t,h)}(ω) = f_t(m^h_t(ω), h, ξ_t)`, where `m^h` is the state obtained by running the updates on the actions and outputs recorded in `h`.
   - *Covered pathwise.* `δ_n` is measurable by composition, since `h` is a constant for each node. By induction on rounds, `m_t = m^{h_t}_t` and `a_t = δ_{(t,h_t)}(ω)` on every sample. So the process is exactly a seeded table tester. Tester draws need not even be mutually independent.
2. **Kernel form on arbitrary measurable `M_t`.**
   - *Setup.* `a_t ~ α_t(·|m_t, h_t)` and `m_{t+1} ~ β_t(·|m_t, h_t, a_t, y_t)`, with `β_t` a Markov kernel.
   - *Obstacle.* Turning `β_t` into a function of one seed may need a randomization lemma, which requires standard Borel spaces. Avoid this as follows.
   - *Tester-side measures.* Define `τ_ε = ν_0` and `τ_{h·(a,y)}(B) = ∫ α_k(a|m,h) β_k(B|m,h,a,y) τ_h(dm)`.
   - *Factorization.* By induction, the joint law of `(h_k, s_k, m_k ∈ B)` is `G_i(h,s) τ_h(B)`. Split the integrand as (function of `m`) × (function of `s`).
   - *Behavioral policy.* `R_tester(h) = τ_h(M_k)` satisfies `R_tester(h·(a,y)) = ∫ α(a|m,h) τ_h(dm)`, which is independent of `y` because `β` is normalized. It also satisfies `Σ_a R_tester(h·(a,y)) = R_tester(h)`. So `π(a|h) = ∫ α τ_h / R(h)` (or `a0` if `R = 0`) satisfies `R_π = R_tester`.
   - *Seed.* Task B then turns `π` into a single seed on `D`.
   - *Covered at law level only.* This covers transcript laws, not a pathwise representation of `m_t`.
3. **Not covered.**
   - A seed readable by `E` or `Q_t`.
   - A seed correlated with `i`.
   - Tester updates that read `s` or `i`.

**Counterexample for a seed shared with the machine.**
- *Setup.* `T = 2`, `A = O = {0,1}`. Tables `d_1` and `d_2` agree everywhere except at the off-path node `(1, (1,0))`, which is off-path because `d(0,ε) = 0`.
- *Without sharing.* `d_1` and `d_2` give identical laws for every machine.
- *With sharing.* A machine that reads the table and outputs `y_0 = d(1,(1,0))` separates them.
- *Consequence.* The laws then depend on `μ` beyond its realization-equivalence class, so no reduction to `π_μ` (or to Task C) can hold.

---

## Task D: minimax

**Setting.** Fix an ideal machine `M*`. Define `err_M(τ,ρ) = TV(L^τ_{M,ρ}, L^τ_{M*,ρ})` on `H_T`, where `TV(p,q) = ½ Σ_h |p(h) − q(h)|`.

**D1 (law transfer).** For every seeded tester `σ`, let `π_σ = π_{δ_*ℙ}`. By Tasks C and A, `L^σ_{M,ρ} = L^{π_σ}_{M,ρ}` and `L^σ_{M*,ρ} = L^{π_σ}_{M*,ρ}`, with the same `π_σ` for both machines. Hence `err_M(σ,ρ) = err_M(π_σ,ρ)`.

**D2 (inclusions).**
- A deterministic table `d` is the behavioral policy `p_d`, and also the seeded tester with seed `δ_d`.
- A behavioral `π` is the seeded tester `(D, μ_π, id)` by Task B.

**D3 (linearity and achievable sets).**
- Let `Ḡ_M(h) = Σ_i ρ(i) Σ_s G_{M,i}(h,s)`. Then `L^μ_{M,ρ}(h) = W_μ(h) Ḡ_M(h)`.
- Since `W ≥ 0`: `err_M(μ,ρ) = ½ Σ_h W_μ(h) |Ḡ_M − Ḡ_{M*}| = Σ_d μ(d) err_M(d,ρ)`. This is an exact identity, not just an inequality.
- Let `E_X` be the set of achievable errors for tester class `X`. Then `E_Seed = E_Mix = E_Beh` (using C, Ω = D, A and B), and all three equal the interval `[min_d e_d, max_d e_d]`.
- In particular, `sup_Seed err = sup_Beh err = sup_Mix err = max_d err`, and the supremum is attained.
- Lean note: state this as an equality of sets of reals. That sidesteps the fact that "all probability spaces" is a universe-indexed class.

**D4 (genuine minimax).** For any class `𝓜` of source machines and any set `𝓡` of preparations, with the machine chosen first:

  `inf_{M∈𝓜} sup_{ρ∈𝓡} sup_{τ∈X} err_M(τ,ρ)`

is the same for `X ∈ {Det, Beh, Mix, Seed}`. The reason is that the inner suprema agree for every `(M, ρ)`.

**D5 (two routes for upper bounds).**
- *Realization route.* Suppose `∀ρ ∀π: err_M(π,ρ) ≤ ε(ρ, π)`. Then `err_M(σ,ρ) ≤ ε(ρ, π_σ)`.
- *Averaging route.* Suppose only `∀d: err ≤ ε`. Convexity of TV (here even D3's identity) gives `err_M(σ,ρ) ≤ Σ_d μ(d) ε(ρ,d)`. This needs no behavioral realization at all.
- *Which suffices when.*
  - For an upper bound `ε(ρ)` that is uniform over testers, the averaging argument already suffices.
  - Realization is genuinely needed in three situations. First, for exact per-tester law statements, which transfer every statistic, convex or not. Second, for bounds that depend on the policy. Third, for the reversed order with the tester chosen first.
- *Example: tester chosen first.*
  - *Setup.* `T = 1`, `A = O = {0,1}`. `M*` outputs `y` uniform. `M_b` outputs `y = 0` when `a = b`, and uniform otherwise.
  - *Deterministic testers.* For each `d`, `inf_b err = 0`.
  - *Uniform tester.* The uniform mixed tester, and the uniform behavioral tester realizing it, have `err = ¼` against every `b`.
  - *Conclusion.* `sup_τ inf_M` is ¼ for Beh, Mix and Seed, but 0 for Det. Only realization, applied simultaneously for all `M`, gives Seed = Beh there.

**Caveats.**
- **The observer also sees the seed.** The joint weight of `(d, h)` is `μ(d) 1[d∈C(h)] Ḡ_M(h)`. The likelihood ratio between `M` and `M*` depends only on `h`. So TV (and every f-divergence) of `(seed, transcript)` equals the transcript TV. The error value is unchanged, but the joint law with the seed is not reproduced by `π`, which has no seed. This holds only if the seed is independent of `i` and unread by `M`.
- **Seed correlated with the preparation.** Now `μ = μ_i`, and the law `Σ_i ρ(i) W_{μ_i} Ḡ_{M,i}` does not factor, so no label-blind policy realizes it.
  - *Example.* `L = {0,1}`, `ρ` uniform. `M` outputs `y = i ⊕ a`; `M*` outputs `y` uniform. Every independent tester has `err = 0`, but the tester playing `a = i` has `err = ½`.
  - *Consequence.* Bounds that depend on `ρ` fail. Bounds uniform over point labels survive via `TV ≤ Σ_i ρ(i) TV_i`.
- **Tester forgets past actions.** Kuhn's theorem fails without perfect recall.
  - *Example.* `T = 2`, `|O| = 1`, `μ = ½δ_{d≡0} + ½δ_{d≡1}`. This produces correlated actions `(a,a)`, which no product `π_0 ⊗ π_1` of output-only policies can produce.
  - *What survives.* Seeded testers that remember the seed are still table testers, and worst-case values are still equal by containment and D3. Only the per-tester realization fails. `π_μ` must read the actions recorded in `h`.
- **The machine shares the seed.** This breaks Task C (see the counterexample) and also reverses the move order. In the `M_b` example, a machine that reads `d(0,ε)` and plays `M_{1−d(0,ε)}` gets `err = 0` against every seeded tester.

---

## 6. Lean architecture (unchecked pseudocode)

**Representation choices.**
- Use reversed lists: the newest entry is at the head, and time is the list length.
- Use dependent-if with an "else 0" convention for over-long histories. This removes every length hypothesis: the identities hold for all lists.
- Use `ℝ≥0` for the finite core and `ℝ≥0∞` for the measure part.
- Avoid `PMF`/`tsum`. Use `open Classical` for decidability of `Cons`.

```lean
abbrev Hist  := List (A × O)
abbrev Node  := {h : Hist A O // h.length < T}   -- Fintype via an Equiv with Σ k : Fin T, Fin k → A×O
abbrev Table := Node A O T → A

def Cons (d : Table) : Hist → Prop
  | [] => True
  | (a,_) :: h => Cons d h ∧ ∃ hlt : h.length < T, d ⟨h,hlt⟩ = a

def R (p : Node → A → ℝ≥0) : Hist → ℝ≥0
  | [] => 1
  | (a,_) :: h => R p h * (if hlt : h.length < T then p ⟨h,hlt⟩ a else 0)

def G (M) (i) : Hist → S → ℝ≥0
  | [], s => M.E i s
  | (a,y)::h, s' => ∑ s, G M i h s * M.Q h.length s a y s'

def Pw (M) (p) (i) : Hist → S → ℝ≥0   -- the causal recursion
theorem factor : Pw M p i h s = R p h * G M i h s            -- Lemma F
def W μ h := ∑ d, if Cons d h then μ d else 0
def V μ h a := ∑ d, if Cons d h ∧ ∃ hlt, d ⟨h,hlt⟩ = a then μ d else 0
theorem W_cons : W μ ((a,y)::h) = V μ h a                     -- A2
theorem sum_V  : ∑ a, V μ h a = W μ h                         -- A3
theorem W_mul_pi : W μ h * piMu a0 μ ⟨h,_⟩ a = V μ h a        -- A6
theorem R_piMu : R (piMu a0 μ) h = W μ h                      -- A7, all lists
theorem kuhnA : Pw M (piMu a0 μ) i h s = ∑ d, μ d * Pw M (det d) i h s
theorem cons_update (hn : h.length ≤ n.1.length) :
  Cons (Function.update d n b) h ↔ Cons d h                   -- B2
theorem split (hP : ∀ d b, P (update d n b) ↔ P d) : ...      -- B3
theorem kuhnB : Pw M π i h s = ∑ d, muPi π d * Pw M (det d) i h s
-- Seeded: (P : Measure Ω) [IsProbabilityMeasure P], hδ : ∀ n, Measurable (fun ω => δ ω n)
theorem seeded : ∫⁻ ω, κ (δ ω) x ∂P = ∑ d, P.map δ {d} * κ d x  -- via lintegral_map, lintegral_fintype (names unverified)
theorem err_linear : tv (L μ M) (L μ M*) = ∑ d, μ d * tv (L d M) (L d M*)
```

**Proof notes.**
- Node distinctness: compare `.length` values, then apply the update-at-a-different-point lemma (`Function.update_of_ne`, name unverified).
- B1: a product-of-sums lemma (`Finset.prod_univ_sum`, name unverified).
- The joint measure `Λ` can be stated with `Measure.compProd`, or it can be dropped by taking the `lintegral` as the definition. If you drop it, say explicitly that you did.
- The counterexamples are decidable finite computations.

---

## 7. Corrections and refinements to the suggested path

1. Define `C` recursively so that A2 holds by definition. The "consistent with recorded actions" definition needs C1's prefix bookkeeping.
2. Define `V` directly. `W(child)` cannot define it when `O = ∅`.
3. The `W = 0` case needs `V ≤ W`, which needs `μ ≥ 0`. A6 replaces division everywhere.
4. The "conditional prefix sum" is the μ-mixture `W·G`. `G` is interventional, not conditional.
5. The posterior statement needs `ρ(i) W G > 0` and is not used in the main proof.
6. Normalization of `E` and `Q` is not needed for the law equalities. It is needed for the probability interpretation, for C's boundedness, and for summing out future rounds.
7. The measurable extension is established only via C-a to C-c (pushforward plus the simple-function integral). The finite-table proof alone does not cover it.

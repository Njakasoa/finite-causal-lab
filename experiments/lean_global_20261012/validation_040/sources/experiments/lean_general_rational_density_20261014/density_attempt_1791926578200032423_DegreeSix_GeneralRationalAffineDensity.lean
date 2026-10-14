import DegreeSix.GeneralTensorIGFeasibleMix
import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.Topology.Instances.Real.Lemmas

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.RationalAffine
open scoped BigOperators Topology
open Filter Module

/-- Construct rational-linear maps approximating the identity at every real
number. Each individual basis expansion has finite support. No rational
basis of a constraint kernel is supplied as a premise. -/
theorem exists_linear_approximation_sequence :
    ∃ f : ℕ → (ℝ →ₗ[ℚ] ℚ),
      ∀ x : ℝ, Tendsto (fun n => (f n x : ℝ)) atTop (𝓝 x) := by
  classical
  let b := Basis.ofVectorSpace ℚ ℝ
  have hd (k : Basis.ofVectorSpaceIndex ℚ ℝ) :
      ∃ u : ℕ → ℚ, Tendsto (fun n => (u n : ℝ)) atTop (𝓝 (b k)) := by
    obtain ⟨u, _, _, hu⟩ := Real.exists_seq_rat_strictMono_tendsto (b k)
    exact ⟨u, hu⟩
  choose u hu using hd
  let f : ℕ → (ℝ →ₗ[ℚ] ℚ) := fun n => b.constr ℚ (fun k => u k n)
  refine ⟨f, fun x => ?_⟩
  have hs := tendsto_finsetSum (b.repr x).support (fun k _ =>
    (hu k).const_mul ((b.repr x k : ℚ) : ℝ))
  have hrepr : ∑ k ∈ (b.repr x).support,
      ((b.repr x k : ℚ) : ℝ) * b k = x := by
    simpa only [Finsupp.linearCombination_apply, Finsupp.sum, Rat.smul_def,
      smul_eq_mul] using b.linearCombination_repr x
  rw [hrepr] at hs
  convert hs using 1
  ext n
  simp only [f, Basis.constr_apply, Finsupp.sum, smul_eq_mul,
    Rat.cast_sum, Rat.cast_mul]

/-- A sequence of rational-linear retractions fixes every rational number
exactly and converges pointwise to the identity after casting to ℝ. The
normalizing denominator is nonzero at every selected index. -/
theorem exists_retraction_sequence :
    ∃ f : ℕ → (ℝ →ₗ[ℚ] ℚ),
      (∀ n, f n 1 = 1) ∧
      (∀ x : ℝ, Tendsto (fun n => (f n x : ℝ)) atTop (𝓝 x)) := by
  classical
  obtain ⟨g, hg⟩ := exists_linear_approximation_sequence
  have hp : ∀ᶠ n in atTop, (0 : ℝ) < (g n 1 : ℝ) :=
    (hg 1).eventually (lt_mem_nhds (by norm_num : (0 : ℝ) < 1))
  obtain ⟨N, hN⟩ := eventually_atTop.1 hp
  let f : ℕ → (ℝ →ₗ[ℚ] ℚ) := fun n => (g (n+N) 1)⁻¹ • g (n+N)
  have hne (n : ℕ) : g (n+N) 1 ≠ 0 := by
    have hh := hN (n+N) (by omega)
    exact_mod_cast ne_of_gt hh
  refine ⟨f, ?_, ?_⟩
  · intro n
    simp [f, hne n]
  · intro x
    have hx := (hg x).comp (tendsto_add_atTop_nat N)
    have h1 := (hg 1).comp (tendsto_add_atTop_nat N)
    have hh := h1.inv₀ (by norm_num : (1 : ℝ) ≠ 0)
    have hhx := hh.mul hx
    simpa only [f, LinearMap.smul_apply, smul_eq_mul, Rat.cast_mul,
      Rat.cast_inv, inv_one, one_mul, Function.comp_def] using hhx

/-- A rational-linear map fixing one fixes every rational scalar. -/
theorem linear_retraction_ratCast (f : ℝ →ₗ[ℚ] ℚ) (hf : f 1 = 1) (a : ℚ) :
    f (a : ℝ) = a := by
  have h := f.map_smul a (1 : ℝ)
  simpa only [Rat.smul_def, smul_eq_mul, mul_one, hf] using h

/-- Every rational affine equation is preserved exactly. The finite sum is
on coordinates; the family of equations may have any index type. -/
theorem linear_retraction_preserves_equation {ι : Type*} [Fintype ι]
    (f : ℝ →ₗ[ℚ] ℚ) (hf : f 1 = 1) (a : ι → ℚ) (b : ℚ) (x : ι → ℝ)
    (hx : ∑ i, (a i : ℝ) * x i = (b : ℝ)) :
    ∑ i, a i * f (x i) = b := by
  have he : ∑ i, a i • x i = (b : ℝ) := by
    simpa only [Rat.smul_def, smul_eq_mul] using hx
  calc
    _ = f (∑ i, a i • x i) := by simp only [map_sum, map_smul, smul_eq_mul]
    _ = f (b : ℝ) := congrArg f he
    _ = b := linear_retraction_ratCast f hf b

/-- Exact rational density in a finite-dimensional nonnegative rational
affine fiber. Every zero coordinate is preserved, and every positive
coordinate stays positive at EVERY index. The maps and their rational
parametrization are constructed above, without a supplied kernel basis. -/
theorem nonnegative_affine_fiber_sequence {ι κ : Type*} [Fintype ι]
    (a : κ → ι → ℚ) (b : κ → ℚ) (x : ι → ℝ)
    (hx : ∀ k, ∑ i, (a k i : ℝ) * x i = (b k : ℝ))
    (hx0 : ∀ i, 0 ≤ x i) :
    ∃ q : ℕ → ι → ℚ,
      (∀ n k, ∑ i, a k i * q n i = b k) ∧
      (∀ n i, 0 ≤ q n i) ∧
      (∀ n i, q n i = 0 ↔ x i = 0) ∧
      (∀ n i, 0 < x i → 0 < q n i) ∧
      (∀ i, Tendsto (fun n => (q n i : ℝ)) atTop (𝓝 (x i))) := by
  classical
  obtain ⟨f, hf1, hlim⟩ := exists_retraction_sequence
  have hp : ∀ᶠ n in atTop, ∀ i, 0 < x i → 0 < f n (x i) := by
    apply eventually_all.mpr
    intro i
    by_cases hi : 0 < x i
    · have he := (hlim (x i)).eventually (lt_mem_nhds hi)
      filter_upwards [he] with n hn _
      exact_mod_cast hn
    · exact Eventually.of_forall (fun n h => False.elim (hi h))
  obtain ⟨N, hN⟩ := eventually_atTop.1 hp
  let q : ℕ → ι → ℚ := fun n i => f (n+N) (x i)
  have hpos (n : ℕ) (i : ι) : 0 < x i → 0 < q n i :=
    hN (n+N) (by omega) i
  refine ⟨q, ?_, ?_, ?_, hpos, ?_⟩
  · intro n k
    exact linear_retraction_preserves_equation (f (n+N)) (hf1 (n+N))
      (a k) (b k) x (hx k)
  · intro n i
    rcases (hx0 i).eq_or_lt with hi | hi
    · simp [q, ← hi]
    · exact (hpos n i hi).le
  · intro n i
    constructor
    · intro hi
      by_contra hn
      have hh := hpos n i (lt_of_le_of_ne (hx0 i) (Ne.symm hn))
      rw [hi] at hh
      exact lt_irrefl _ hh
    · intro hi
      simp [q, hi]
  · intro i
    simpa only [q, Function.comp_def] using
      (hlim (x i)).comp (tendsto_add_atTop_nat N)

/-- Arbitrarily close rational points satisfying the original affine
equations, nonnegativity and EXACT equality of the zero supports. -/
theorem nonnegative_affine_fiber_approx {ι κ : Type*} [Fintype ι]
    (a : κ → ι → ℚ) (b : κ → ℚ) (x : ι → ℝ)
    (hx : ∀ k, ∑ i, (a k i : ℝ) * x i = (b k : ℝ))
    (hx0 : ∀ i, 0 ≤ x i) (ε : ℝ) (hε : 0 < ε) :
    ∃ q : ι → ℚ,
      (∀ k, ∑ i, a k i * q i = b k) ∧
      (∀ i, 0 ≤ q i) ∧ (∀ i, q i = 0 ↔ x i = 0) ∧
      (∀ i, |(q i : ℝ) - x i| < ε) := by
  obtain ⟨q, heq, hnonneg, hzero, _, hlim⟩ :=
    nonnegative_affine_fiber_sequence a b x hx hx0
  have hc : ∀ᶠ n in atTop, ∀ i, |(q n i : ℝ) - x i| < ε := by
    apply eventually_all.mpr
    intro i
    simpa only [Metric.mem_ball, Real.dist_eq] using
      (hlim i).eventually (Metric.ball_mem_nhds (x i) hε)
  obtain ⟨n, hn⟩ := hc.exists
  exact ⟨q n, heq n, hnonneg n, hzero n, hn⟩

end DegreeSix.RationalAffine

#print axioms DegreeSix.RationalAffine.exists_linear_approximation_sequence
#print axioms DegreeSix.RationalAffine.exists_retraction_sequence
#print axioms DegreeSix.RationalAffine.linear_retraction_preserves_equation
#print axioms DegreeSix.RationalAffine.nonnegative_affine_fiber_sequence
#print axioms DegreeSix.RationalAffine.nonnegative_affine_fiber_approx

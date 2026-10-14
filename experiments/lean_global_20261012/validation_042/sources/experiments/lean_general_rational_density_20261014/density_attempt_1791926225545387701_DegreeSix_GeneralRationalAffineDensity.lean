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
      algebraMap_eq_ratCast, smul_eq_mul] using b.linearCombination_repr x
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

end DegreeSix.RationalAffine

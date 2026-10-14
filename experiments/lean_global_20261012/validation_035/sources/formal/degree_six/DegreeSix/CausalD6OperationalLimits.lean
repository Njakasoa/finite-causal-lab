import DegreeSix.CausalD6PreparationMinimax

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped Topology
open DegreeSix.Coupling Filter

/-- Success is defined from the original operational minimax, before
    using its now-proved spectral formula. -/
def d6OptimalSuccess (q : ℕ) : ℝ := 1-d6MinimaxError q

/-- The relaxed inverse cube is a tensor benchmark; no relaxed causal
    simulator model is defined or assumed here. -/
def d6RelativeBenchmarkDeficit (q : ℕ) : ℝ :=
  (q : ℝ)^4*(1-d6OptimalSuccess q/(Tensor.relaxedMinimum q)⁻¹^3)

def d6AbsoluteBenchmarkDeficit (q : ℕ) : ℝ :=
  (q : ℝ)^7*((Tensor.relaxedMinimum q)⁻¹^3-d6OptimalSuccess q)

theorem d6_optimal_success_inverse_cube (q : ℕ) :
    d6OptimalSuccess q=(Tensor.integerMinimum q)⁻¹^3 := by
  unfold d6OptimalSuccess
  rw [d6_minimax_spectral_formula]
  simp only [sub_sub_cancel,one_div,inv_pow]

theorem d6_optimal_success_bounds (q : ℕ) : 0 < d6OptimalSuccess q ∧ d6OptimalSuccess q ≤ 1 := by
  constructor
  · rw [d6_optimal_success_inverse_cube]
    exact pow_pos (inv_pos.mpr (Tensor.integer_minimum_positive q)) 3
  · have h := (d6_minimax_error_bounds q).1
    unfold d6OptimalSuccess
    linarith

theorem d6_normalized_operational_success_limit :
    Tendsto (fun q : ℕ => (q : ℝ)^3*d6OptimalSuccess q) atTop (𝓝 (1 : ℝ)) := by
  have h := (Tensor.integer_minimum_first_order.inv₀ (by norm_num : (1 : ℝ) ≠ 0)).pow 3
  have he (q : ℕ) : (Tensor.integerMinimum q/(q : ℝ))⁻¹^3=(q : ℝ)^3*d6OptimalSuccess q := by
    rw [inv_div,div_pow,d6_optimal_success_inverse_cube]
    ring
  simpa only [he,inv_one,one_pow] using h

theorem d6_normalized_operational_success_sequence_limit (q : ℕ → ℕ)
    (hq : Tendsto q atTop atTop) :
    Tendsto (fun n => (q n : ℝ)^3*d6OptimalSuccess (q n)) atTop (𝓝 (1 : ℝ)) :=
  d6_normalized_operational_success_limit.comp hq

theorem d6_relative_benchmark_deficit_eq_tensor (q : ℕ) :
    d6RelativeBenchmarkDeficit q=Tensor.relativeInverseCubeGap q := by
  rw [d6RelativeBenchmarkDeficit,d6_optimal_success_inverse_cube]
  rfl

theorem d6_absolute_benchmark_deficit_eq_tensor (q : ℕ) :
    d6AbsoluteBenchmarkDeficit q=Tensor.absoluteInverseCubeGap q := by
  rw [d6AbsoluteBenchmarkDeficit,d6_optimal_success_inverse_cube]
  rfl

theorem d6_operational_deficit_limits {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) {C : ℝ}
    (hgap : Tendsto (fun n => (q n : ℝ)^3*
      (Tensor.integerMinimum (q n)-Tensor.relaxedMinimum (q n))) l (𝓝 C)) :
    Tendsto (fun n => d6RelativeBenchmarkDeficit (q n)) l (𝓝 (3*C)) ∧
      Tendsto (fun n => d6AbsoluteBenchmarkDeficit (q n)) l (𝓝 (3*C)) := by
  simpa only [d6_relative_benchmark_deficit_eq_tensor,d6_absolute_benchmark_deficit_eq_tensor] using
    Tensor.minimum_inverse_cube_limits q hq hgap

theorem d6_operational_deficit_sequence_limits {θ : ℝ} (hθ : θ∈Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (hmod : ∀ᶠ n in atTop, q n%45=7) :
    Tendsto (fun n => d6RelativeBenchmarkDeficit (q n)) atTop (𝓝 (3*(gamma*pencilEnergy θ))) ∧
      Tendsto (fun n => d6AbsoluteBenchmarkDeficit (q n)) atTop (𝓝 (3*(gamma*pencilEnergy θ))) := by
  simpa only [d6_relative_benchmark_deficit_eq_tensor,d6_absolute_benchmark_deficit_eq_tensor] using
    Tensor.d6_inverse_cube_sequence_limits hθ hf q hq hmod

theorem d6_operational_deficit_full_class_limits {θ : ℝ} (hθ : θ∈Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) :
    Tendsto d6RelativeBenchmarkDeficit (residueFilter 45 7) (𝓝 (3*(gamma*pencilEnergy θ))) ∧
      Tendsto d6AbsoluteBenchmarkDeficit (residueFilter 45 7) (𝓝 (3*(gamma*pencilEnergy θ))) := by
  have hr : d6RelativeBenchmarkDeficit=Tensor.relativeInverseCubeGap :=
    funext d6_relative_benchmark_deficit_eq_tensor
  have ha : d6AbsoluteBenchmarkDeficit=Tensor.absoluteInverseCubeGap :=
    funext d6_absolute_benchmark_deficit_eq_tensor
  rw [hr,ha]
  exact Tensor.d6_inverse_cube_full_class_limits hθ hf

theorem d6_operational_deficit_global_convergence {θ : ℝ} (hθ : θ∈Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) {ε : ℝ} (hε : 0 < ε) :
    ∃ Q : ℕ, ∀ q : ℕ, Q ≤ q → q%45=7 →
      |d6RelativeBenchmarkDeficit q-3*(gamma*pencilEnergy θ)| < ε ∧
        |d6AbsoluteBenchmarkDeficit q-3*(gamma*pencilEnergy θ)| < ε := by
  simpa only [d6_relative_benchmark_deficit_eq_tensor,d6_absolute_benchmark_deficit_eq_tensor] using
    Tensor.d6_inverse_cube_global_convergence hθ hf hε

end DegreeSix.Causal

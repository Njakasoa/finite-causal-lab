import DegreeSix.InverseCubeAlgebra

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped Topology
open DegreeSix.Coupling Filter

/-- Tensor expressions only: equality with operational success is a
    separate causal theorem, not part of these definitions. -/
def relativeInverseCubeGap (q : ℕ) : ℝ :=
  (q : ℝ)^4*(1-(integerMinimum q)⁻¹^3/(relaxedMinimum q)⁻¹^3)

def absoluteInverseCubeGap (q : ℕ) : ℝ :=
  (q : ℝ)^7*((relaxedMinimum q)⁻¹^3-(integerMinimum q)⁻¹^3)

/-- The consequences of any proved actual minimum-gap limit. First order,
    positivity and non-annulations are derived for the actual minima. -/
theorem minimum_inverse_cube_limits {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) {C : ℝ}
    (hgap : Tendsto (fun n => (q n : ℝ)^3*(integerMinimum (q n)-relaxedMinimum (q n))) l (𝓝 C)) :
    Tendsto (fun n => relativeInverseCubeGap (q n)) l (𝓝 (3*C)) ∧
      Tendsto (fun n => absoluteInverseCubeGap (q n)) l (𝓝 (3*C)) := by
  have hu := integer_minimum_first_order.comp hq
  have hv := relaxed_minimum_first_order.comp hq
  constructor
  · have hc := relative_inverse_cube_coefficient_limit hu hv
    have he : (fun n => relativeInverseCubeGap (q n)) =ᶠ[l]
        (fun n => ((q n : ℝ)^3*(integerMinimum (q n)-relaxedMinimum (q n)))*
          (((integerMinimum (q n)/(q n : ℝ))^2+
            (integerMinimum (q n)/(q n : ℝ))*(relaxedMinimum (q n)/(q n : ℝ))+
            (relaxedMinimum (q n)/(q n : ℝ))^2)/(integerMinimum (q n)/(q n : ℝ))^3)) := by
      filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ))] with n hn
      have hn0 : (q n : ℝ) ≠ 0 := by exact_mod_cast (show q n ≠ 0 by omega)
      rw [relativeInverseCubeGap,relative_inverse_cube_factorization hn0
        (ne_of_gt (integer_minimum_positive (q n)))]
      ring
    apply (tendsto_congr' he).mpr
    have hh : Tendsto (fun n => ((q n : ℝ)^3*(integerMinimum (q n)-relaxedMinimum (q n)))*
        (((integerMinimum (q n)/(q n : ℝ))^2+
          (integerMinimum (q n)/(q n : ℝ))*(relaxedMinimum (q n)/(q n : ℝ))+
          (relaxedMinimum (q n)/(q n : ℝ))^2)/(integerMinimum (q n)/(q n : ℝ))^3)) l (𝓝 (C*3)) :=
      hgap.mul hc
    simpa only [mul_comm C 3] using hh
  · have hc := absolute_inverse_cube_coefficient_limit hu hv
    have he : (fun n => absoluteInverseCubeGap (q n)) =ᶠ[l]
        (fun n => ((q n : ℝ)^3*(integerMinimum (q n)-relaxedMinimum (q n)))*
          (((integerMinimum (q n)/(q n : ℝ))^2+
            (integerMinimum (q n)/(q n : ℝ))*(relaxedMinimum (q n)/(q n : ℝ))+
            (relaxedMinimum (q n)/(q n : ℝ))^2)/
            ((integerMinimum (q n)/(q n : ℝ))^3*(relaxedMinimum (q n)/(q n : ℝ))^3))) := by
      filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ))] with n hn
      have hn0 : (q n : ℝ) ≠ 0 := by exact_mod_cast (show q n ≠ 0 by omega)
      rw [absoluteInverseCubeGap,absolute_inverse_cube_factorization hn0
        (ne_of_gt (integer_minimum_positive (q n))) (ne_of_gt (relaxed_minimum_positive (q n)))]
      ring
    apply (tendsto_congr' he).mpr
    have hh : Tendsto (fun n => ((q n : ℝ)^3*(integerMinimum (q n)-relaxedMinimum (q n)))*
        (((integerMinimum (q n)/(q n : ℝ))^2+
          (integerMinimum (q n)/(q n : ℝ))*(relaxedMinimum (q n)/(q n : ℝ))+
          (relaxedMinimum (q n)/(q n : ℝ))^2)/
          ((integerMinimum (q n)/(q n : ℝ))^3*(relaxedMinimum (q n)/(q n : ℝ))^3))) l (𝓝 (C*3)) :=
      hgap.mul hc
    simpa only [mul_comm C 3] using hh

theorem d6_inverse_cube_sequence_limits {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (hmod : ∀ᶠ n in atTop, q n%45=7) :
    Tendsto (fun n => relativeInverseCubeGap (q n)) atTop (𝓝 (3*(gamma*pencilEnergy θ))) ∧
      Tendsto (fun n => absoluteInverseCubeGap (q n)) atTop (𝓝 (3*(gamma*pencilEnergy θ))) :=
  minimum_inverse_cube_limits q hq (integer_minimum_gap_sequence_limit hθ hf q hq hmod)

theorem d6_inverse_cube_full_class_limits {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) :
    Tendsto relativeInverseCubeGap (residueFilter 45 7) (𝓝 (3*(gamma*pencilEnergy θ))) ∧
      Tendsto absoluteInverseCubeGap (residueFilter 45 7) (𝓝 (3*(gamma*pencilEnergy θ))) := by
  have hq : Tendsto (id : ℕ → ℕ) (residueFilter 45 7) atTop :=
    tendsto_id.mono_left inf_le_left
  exact minimum_inverse_cube_limits id hq (d6_integer_minimum_gap_limit hθ hf)

/-- One threshold controls both discrepancies on the whole class. -/
theorem d6_inverse_cube_global_convergence {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) {ε : ℝ} (hε : 0 < ε) :
    ∃ Q : ℕ, ∀ q : ℕ, Q ≤ q → q%45=7 →
      |relativeInverseCubeGap q-3*(gamma*pencilEnergy θ)| < ε ∧
        |absoluteInverseCubeGap q-3*(gamma*pencilEnergy θ)| < ε := by
  obtain ⟨hr,ha⟩ := d6_inverse_cube_full_class_limits hθ hf
  have hh : ∀ᶠ q in residueFilter 45 7,
      |relativeInverseCubeGap q-3*(gamma*pencilEnergy θ)| < ε ∧
        |absoluteInverseCubeGap q-3*(gamma*pencilEnergy θ)| < ε := by
    filter_upwards [(tendsto_order.mp hr).1 (3*(gamma*pencilEnergy θ)-ε) (by linarith),
      (tendsto_order.mp hr).2 (3*(gamma*pencilEnergy θ)+ε) (by linarith),
      (tendsto_order.mp ha).1 (3*(gamma*pencilEnergy θ)-ε) (by linarith),
      (tendsto_order.mp ha).2 (3*(gamma*pencilEnergy θ)+ε) (by linarith)] with q hrl hru hal hau
    exact ⟨abs_lt.mpr ⟨by linarith,by linarith⟩,abs_lt.mpr ⟨by linarith,by linarith⟩⟩
  exact eventually_atTop.mp (Filter.eventually_inf_principal.mp hh)

end DegreeSix.Tensor

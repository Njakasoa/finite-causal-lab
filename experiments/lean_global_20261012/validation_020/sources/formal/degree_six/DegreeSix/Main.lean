import DegreeSix.Algebra
import DegreeSix.RealRoot
import DegreeSix.Pencil

set_option autoImplicit false

namespace DegreeSix
open Polynomial Set

/-- A nonvacuous real degree-six certificate with its isolating interval. -/
theorem physical_degree_six_certificate :
    ∃ θ : ℝ, θ ∈ Ioo lower upper ∧ thetaPoly.aeval θ = 0 ∧
      denPoly.aeval θ ≠ 0 ∧ (minpoly ℚ θ).natDegree = 6 ∧
      (minpoly ℚ (energy θ)).natDegree = 6 ∧
      (minpoly ℚ (constant θ)).natDegree = 6 := by
  obtain ⟨θ, hθ, _⟩ := physical_root_exists_unique
  exact ⟨θ, hθ.1, hθ.2, denominator_ne_zero hθ.2, algebraic_degree_six hθ.2⟩



theorem pencil_energy_degree {θ : ℝ} (hθ : thetaPoly.aeval θ = 0) :
    (minpoly ℚ (pencilEnergy θ)).natDegree = 6 := by
  rw [pencil_energy_eq θ (denominator_ne_zero hθ)]
  exact energy_minpoly_degree hθ

theorem pencil_constant_degree {θ : ℝ} (hθ : thetaPoly.aeval θ = 0) :
    (minpoly ℚ ((2025 / 524288 : ℝ) * pencilEnergy θ)).natDegree = 6 := by
  have hc : (2025 / 524288 : ℝ) * pencilEnergy θ = constant θ := by
    rw [pencil_energy_eq θ (denominator_ne_zero hθ)]
    simp [constant, energy, Algebra.smul_def]
  rw [hc]
  exact (algebraic_degree_six hθ).2.2

/-- The actual matrix energy, at an existing real root in the isolating interval. -/
theorem physical_pencil_certificate :
    ∃ θ : ℝ, θ ∈ Ioo lower upper ∧ thetaPoly.aeval θ = 0 ∧
      (pencil θ).det ≠ 0 ∧ (minpoly ℚ θ).natDegree = 6 ∧
      (minpoly ℚ (pencilEnergy θ)).natDegree = 6 ∧
      (minpoly ℚ ((2025 / 524288 : ℝ) * pencilEnergy θ)).natDegree = 6 := by
  obtain ⟨θ, hθ, _⟩ := physical_root_exists_unique
  refine ⟨θ, hθ.1, hθ.2, ?_, theta_minpoly_degree hθ.2,
    pencil_energy_degree hθ.2, pencil_constant_degree hθ.2⟩
  rw [pencil_det]
  exact div_ne_zero (denominator_ne_zero hθ.2) (by norm_num)

end DegreeSix

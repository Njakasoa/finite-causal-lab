import DegreeSix.Witnesses
import Mathlib.Analysis.Calculus.Deriv.Polynomial
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Topology.Algebra.Polynomial

set_option autoImplicit false

/-! Existence and uniqueness in the manuscript's rational isolating interval.
This uses continuity and a derivative bound; Sturm's algorithm is not assumed. -/

noncomputable section
set_option maxHeartbeats 4000000
set_option maxRecDepth 4096

namespace DegreeSix
open Polynomial Set

def lower : ℝ := 2651617505 / 100000000000
def upper : ℝ := 2651617507 / 100000000000

theorem lower_upper : lower < upper := by norm_num [lower, upper]

theorem lower_sign : 0 < thetaPoly.aeval lower := by
  norm_num [thetaPoly, lower, map_ofNat]

theorem upper_sign : thetaPoly.aeval upper < 0 := by
  norm_num [thetaPoly, upper, map_ofNat]

theorem theta_derivative_negative {x : ℝ} (hx : x ∈ Icc (0 : ℝ) 1) :
    thetaPoly.derivative.aeval x < 0 := by
  have h2 : x ^ 2 ≤ 1 := pow_le_one₀ hx.1 hx.2
  have h3 : x ^ 3 ≤ 1 := pow_le_one₀ hx.1 hx.2
  have h5 : x ^ 5 ≤ 1 := pow_le_one₀ hx.1 hx.2
  have h4 : 0 ≤ x ^ 4 := pow_nonneg hx.1 4
  have he : thetaPoly.derivative.aeval x =
      63180000000 * x ^ 5 - 1655019000000 * x ^ 4 +
      732715200000 * x ^ 3 + 42302314809000 * x ^ 2 -
      18142711001950 * x - 158980023885500 := by
    norm_num [thetaPoly, derivative_add, derivative_mul, derivative_pow, map_ofNat]
    ring
  rw [he]
  linarith only [h2, h3, h5, h4, hx.1]

theorem theta_strictAnti : StrictAntiOn (fun x : ℝ => thetaPoly.aeval x) (Icc 0 1) := by
  apply strictAntiOn_of_deriv_neg (convex_Icc 0 1) thetaPoly.continuousOn_aeval
  intro x hx
  rw [thetaPoly.deriv_aeval]
  exact theta_derivative_negative (interior_subset hx)

/-- There is exactly one real root in the *open* rational interval printed in D6. -/
theorem physical_root_exists_unique :
    ∃! θ : ℝ, θ ∈ Ioo lower upper ∧ thetaPoly.aeval θ = 0 := by
  have hz : (0 : ℝ) ∈ Icc (thetaPoly.aeval upper) (thetaPoly.aeval lower) :=
    ⟨le_of_lt upper_sign, le_of_lt lower_sign⟩
  obtain ⟨θ, hθ, hroot⟩ := intermediate_value_Icc' (le_of_lt lower_upper)
    thetaPoly.continuousOn_aeval hz
  have hlo : lower < θ := lt_of_le_of_ne hθ.1 (by
    intro h; subst θ; exact (ne_of_gt lower_sign) hroot)
  have hhi : θ < upper := lt_of_le_of_ne hθ.2 (by
    intro h; subst θ; exact (ne_of_lt upper_sign) hroot)
  refine ⟨θ, ⟨⟨hlo, hhi⟩, hroot⟩, ?_⟩
  intro y hy
  have hθ01 : θ ∈ Icc (0 : ℝ) 1 := by
    constructor <;> norm_num [lower, upper] at hlo hhi ⊢ <;> linarith
  have hy01 : y ∈ Icc (0 : ℝ) 1 := by
    rcases hy.1 with ⟨hyl, hyu⟩
    constructor <;> norm_num [lower, upper] at hyl hyu ⊢ <;> linarith
  exact theta_strictAnti.injOn hy01 hθ01 (hy.2.trans hroot.symm)

end DegreeSix

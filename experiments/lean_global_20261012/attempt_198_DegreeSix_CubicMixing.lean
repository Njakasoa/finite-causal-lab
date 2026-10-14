import Mathlib.Data.Real.Basic
import Mathlib.Tactic

set_option autoImplicit false
noncomputable section

namespace DegreeSix.Tensor

/-- Exact cubic defect of a two-point mixture, without positivity assumptions. -/
theorem cubic_mix_defect (a x y : ℝ) :
    (1-a)*x^3+a*y^3-((1-a)*x+a*y)^3=
      a*(1-a)*(x-y)^2*((2-a)*x+(1+a)*y) := by ring

theorem cubic_mix_le {a x y : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1)
    (hx : 0 ≤ x) (hy : 0 ≤ y) :
    ((1-a)*x+a*y)^3 ≤ (1-a)*x^3+a*y^3 := by
  have hp : 0 ≤ (2-a)*x+(1+a)*y :=
    add_nonneg (mul_nonneg (by linarith) hx) (mul_nonneg (by linarith) hy)
  have h := mul_nonneg (mul_nonneg (mul_nonneg ha (sub_nonneg.mpr ha')) (sq_nonneg (x-y))) hp
  rw [← cubic_mix_defect] at h
  linarith

/-- Uniform positive coordinates give a quadratic strict-convexity defect. -/
theorem cubic_mix_defect_lower {a x y b : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1)
    (hb : 0 ≤ b) (hx : b ≤ x) (hy : b ≤ y) :
    3*b*a*(1-a)*(x-y)^2 ≤ (1-a)*x^3+a*y^3-((1-a)*x+a*y)^3 := by
  have hpoly : 3*b ≤ (2-a)*x+(1+a)*y := by
    nlinarith [mul_nonneg (by linarith : 0 ≤ 2-a) (sub_nonneg.mpr hx),
      mul_nonneg (by linarith : 0 ≤ 1+a) (sub_nonneg.mpr hy)]
  have hm := mul_le_mul_of_nonneg_left hpoly
    (mul_nonneg (mul_nonneg ha (sub_nonneg.mpr ha')) (sq_nonneg (x-y)))
  rw [cubic_mix_defect]
  nlinarith only [hm]

end DegreeSix.Tensor

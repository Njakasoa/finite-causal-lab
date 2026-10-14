import DegreeSix.GeneralTensorScalarReference
import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Mathlib.Analysis.Calculus.LocalExtr.Basic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- Product over every mode except the selected mode. -/
def otherModeProduct {m T : ℕ} (x : Potential m T) (t : Fin T)
    (e : Cell m T) : ℝ :=
  ∏ s ∈ (Finset.univ : Finset (Fin T)).erase t, x s (e s)

/-- The coefficient of a selected coordinate when the other mode vectors
are fixed. No division by the selected amplitude is used. -/
def modeSlope {m T : ℕ} (A : RealTensor m T) (x : Potential m T)
    (t : Fin T) (i : Fin m) : ℝ :=
  ∑ e, if e t = i then A e * otherModeProduct x t e else 0

/-- Change only coordinate `i` in mode `t`, before renormalization. -/
def additiveVariation {m T : ℕ} (x : Potential m T)
    (t : Fin T) (i : Fin m) (δ : ℝ) : Potential m T :=
  fun s j => x s j + if s = t ∧ j = i then δ else 0

private theorem product_erase_mode {m T : ℕ} (x : Potential m T)
    (t : Fin T) (e : Cell m T) :
    (∏ s, x s (e s)) = otherModeProduct x t e * x t (e t) := by
  exact (Finset.prod_erase_mul (Finset.univ : Finset (Fin T))
    (fun s => x s (e s)) (Finset.mem_univ t)).symm

theorem additive_variation_product {m T : ℕ} (x : Potential m T)
    (t : Fin T) (i : Fin m) (δ : ℝ) (e : Cell m T) :
    (∏ s, additiveVariation x t i δ s (e s)) =
      (∏ s, x s (e s)) +
        if e t = i then δ * otherModeProduct x t e else 0 := by
  rw [product_erase_mode, product_erase_mode]
  have hother : otherModeProduct (additiveVariation x t i δ) t e =
      otherModeProduct x t e := by
    unfold otherModeProduct
    apply Finset.prod_congr rfl
    intro s hs
    have hst : s ≠ t := Finset.ne_of_mem_erase hs
    simp [additiveVariation, hst]
  rw [hother]
  by_cases hi : e t = i
  · rw [hi]
    simp [additiveVariation]
    ring
  · simp [additiveVariation, hi]

theorem evaluate_additive_variation {m T : ℕ} (A : RealTensor m T)
    (x : Potential m T) (t : Fin T) (i : Fin m) (δ : ℝ) :
    evaluate A (additiveVariation x t i δ) =
      evaluate A x + δ * modeSlope A x t i := by
  unfold evaluate modeSlope
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro e _
  rw [additive_variation_product]
  by_cases hi : e t = i
  · simp [hi]
    ring
  · simp [hi]

end DegreeSix.GeneralTensor

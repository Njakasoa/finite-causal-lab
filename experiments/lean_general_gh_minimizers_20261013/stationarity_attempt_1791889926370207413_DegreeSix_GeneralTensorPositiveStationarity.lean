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

/-- The power mass of the varied mode, using that the original mode has
unit mass. -/
def variationMass {m T : ℕ} (x : Potential m T)
    (t : Fin T) (i : Fin m) (δ : ℝ) : ℝ :=
  1 - (x t i) ^ T + (x t i + δ) ^ T

theorem additive_variation_nonnegative {m T : ℕ}
    (x : Potential m T) (hx : x ∈ unitDomain m T)
    (t : Fin T) (i : Fin m) {δ : ℝ} (hδ : 0 ≤ x t i + δ) :
    ∀ s j, 0 ≤ additiveVariation x t i δ s j := by
  intro s j
  by_cases h : s = t ∧ j = i
  · rcases h with ⟨hs, hj⟩
    subst s
    subst j
    simpa [additiveVariation] using hδ
  · simpa [additiveVariation, h] using hx.1 s j

theorem additive_variation_mode_mass {m T : ℕ}
    (x : Potential m T) (hx : x ∈ unitDomain m T)
    (t : Fin T) (i : Fin m) (δ : ℝ) :
    (∑ j, (additiveVariation x t i δ t j) ^ T) =
      variationMass x t i δ := by
  have hterm (j : Fin m) :
      (additiveVariation x t i δ t j) ^ T =
        (x t j) ^ T +
          if j = i then (x t i + δ) ^ T - (x t i) ^ T else 0 := by
    by_cases hj : j = i
    · subst j
      simp [additiveVariation]
    · simp [additiveVariation, hj]
  simp_rw [hterm]
  rw [Finset.sum_add_distrib]
  simp only [Finset.sum_ite_eq', Finset.mem_univ, ite_true, hx.2 t]
  unfold variationMass
  ring

theorem additive_variation_other_mode_mass {m T : ℕ}
    (x : Potential m T) (hx : x ∈ unitDomain m T)
    (t : Fin T) (i : Fin m) (δ : ℝ) (s : Fin T) (hs : s ≠ t) :
    (∑ j, (additiveVariation x t i δ s j) ^ T) = 1 := by
  simpa [additiveVariation, hs] using hx.2 s

theorem variation_mass_pos {m T : ℕ} (hT : 0 < T)
    (x : Potential m T) (hx : x ∈ unitDomain m T)
    (t : Fin T) (i : Fin m) {δ : ℝ} (hδ : 0 < x t i + δ) :
    0 < variationMass x t i δ := by
  rw [← additive_variation_mode_mass x hx t i δ]
  have hvar : ∀ s j, 0 ≤ additiveVariation x t i δ s j :=
    additive_variation_nonnegative x hx t i hδ.le
  have hbound : (additiveVariation x t i δ t i) ^ T ≤
      ∑ j, (additiveVariation x t i δ t j) ^ T :=
    Finset.single_le_sum (fun j _ => pow_nonneg (hvar t j) T)
      (Finset.mem_univ i)
  have hi : additiveVariation x t i δ t i = x t i + δ := by
    simp [additiveVariation]
  rw [hi] at hbound
  exact (pow_pos hδ T).trans_le hbound

def variationRoot {m T : ℕ} (x : Potential m T)
    (t : Fin T) (i : Fin m) (δ : ℝ) : ℝ :=
  (variationMass x t i δ) ^ ((T : ℝ)⁻¹)

theorem variation_root_pos {m T : ℕ} (hT : 0 < T)
    (x : Potential m T) (hx : x ∈ unitDomain m T)
    (t : Fin T) (i : Fin m) {δ : ℝ} (hδ : 0 < x t i + δ) :
    0 < variationRoot x t i δ :=
  Real.rpow_pos_of_pos (variation_mass_pos hT x hx t i hδ) _

theorem variation_root_pow {m T : ℕ} (hT : 0 < T)
    (x : Potential m T) (hx : x ∈ unitDomain m T)
    (t : Fin T) (i : Fin m) {δ : ℝ} (hδ : 0 < x t i + δ) :
    (variationRoot x t i δ) ^ T = variationMass x t i δ := by
  exact power_root hT (variation_mass_pos hT x hx t i hδ).le

/-- Renormalize only the changed mode; all other mode vectors stay fixed. -/
def normalizedVariation {m T : ℕ} (x : Potential m T)
    (t : Fin T) (i : Fin m) (δ : ℝ) : Potential m T :=
  fun s j => if s = t then
    additiveVariation x t i δ s j / variationRoot x t i δ
  else x s j

theorem normalized_variation_mem {m T : ℕ} (hT : 0 < T)
    (x : Potential m T) (hx : x ∈ unitDomain m T)
    (t : Fin T) (i : Fin m) {δ : ℝ} (hδ : 0 < x t i + δ) :
    normalizedVariation x t i δ ∈ unitDomain m T := by
  have hroot := variation_root_pos hT x hx t i hδ
  have hvar : ∀ s j, 0 ≤ additiveVariation x t i δ s j :=
    additive_variation_nonnegative x hx t i hδ.le
  constructor
  · intro s j
    by_cases hs : s = t
    · simpa [normalizedVariation, hs] using div_nonneg (hvar s j) hroot.le
    · simpa [normalizedVariation, hs] using hx.1 s j
  · intro s
    by_cases hs : s = t
    · subst s
      simp only [normalizedVariation, ite_true, div_pow, ← Finset.sum_div]
      rw [additive_variation_mode_mass x hx t i δ,
        variation_root_pow hT x hx t i hδ]
      exact div_self (ne_of_gt (variation_mass_pos hT x hx t i hδ))
    · simpa [normalizedVariation, hs] using hx.2 s

theorem evaluate_normalized_variation {m T : ℕ}
    (A : RealTensor m T) (x : Potential m T)
    (t : Fin T) (i : Fin m) (δ : ℝ) :
    evaluate A (normalizedVariation x t i δ) =
      evaluate A (additiveVariation x t i δ) /
        variationRoot x t i δ := by
  unfold evaluate
  rw [Finset.sum_div]
  apply Finset.sum_congr rfl
  intro e _
  rw [product_erase_mode, product_erase_mode]
  have hother : otherModeProduct (normalizedVariation x t i δ) t e =
      otherModeProduct (additiveVariation x t i δ) t e := by
    unfold otherModeProduct
    apply Finset.prod_congr rfl
    intro s hs
    have hst : s ≠ t := Finset.ne_of_mem_erase hs
    simp [normalizedVariation, additiveVariation, hst]
  rw [hother]
  simp [normalizedVariation]
  ring

end DegreeSix.GeneralTensor

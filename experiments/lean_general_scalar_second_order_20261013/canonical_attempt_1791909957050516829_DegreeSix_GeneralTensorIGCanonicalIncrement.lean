import DegreeSix.GeneralTensorIGRecovery
import DegreeSix.GeneralTensorLayerConstantReference

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators
open DegreeSix.GeneralPopulation.IG

/-- A sufficient period obtained by clearing the two constant layer values.
No minimality of the period is asserted. -/
def igCanonicalPeriod {m T : ℕ} (r : ℕ) (high : Fin m → Bool) : ℕ :=
  (layerCells (T := T) high (layerIndex m T r)).card *
    (layerCells (T := T) high (layerIndex m T r + 1)).card

/-- The canonical limiting reference, with mass m and unit margins. -/
def igCanonicalReference {m T : ℕ} (r : ℕ) (high : Fin m → Bool) : RealTensor m T :=
  constantTwoLayer high (layerIndex m T r)
    (m - layerRemainder m T r : ℕ) (layerRemainder m T r : ℕ)

/-- A literal natural tensor; it is defined without natural division. -/
def igCanonicalIncrement {m T : ℕ} (r : ℕ) (high : Fin m → Bool) : IntegerTensor m T :=
  fun e => if highCount high e = layerIndex m T r then
    (layerCells (T := T) high (layerIndex m T r + 1)).card *
      (m - layerRemainder m T r)
  else if highCount high e = layerIndex m T r + 1 then
    (layerCells (T := T) high (layerIndex m T r)).card * layerRemainder m T r
  else 0

theorem ig_row_high_count_constant {m T : ℕ} (high : Fin m → Bool) (e : Cell m T) :
    rowHighCount (fun _ => high) e = highCount high e := by
  simp only [rowHighCount, highCount]
  exact (Finset.card_filter (fun t : Fin T => high (e t) = true) Finset.univ).symm

theorem ig_row_layer_mass_constant {m T : ℕ} (A : RealTensor m T)
    (high : Fin m → Bool) (j : ℕ) :
    rowLayerMass A (fun _ => high) j = layerMass A high j := by
  simp only [rowLayerMass, layerMass, ig_row_high_count_constant]
  rw [Finset.sum_filter]

theorem ig_row_layer_margin_constant {m T : ℕ} (A : RealTensor m T)
    (high : Fin m → Bool) (j : ℕ) (t : Fin T) (i : Fin m) :
    rowLayerMargin A (fun _ => high) j t i = layerMargin A high j t i := by
  simp only [rowLayerMargin, layerMargin, layerMass, ig_row_high_count_constant]
  rw [Finset.sum_filter]

theorem ig_canonical_period_pos {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (high : Fin m → Bool) (hh : highSize high = r) :
    0 < igCanonicalPeriod (T := T) r high := by
  have hl : 0 < lowSize high := by
    have hs := low_high_sizes high
    omega
  obtain ⟨h0, h1⟩ := adjacent_layer_cells_card_pos high (by omega) hl
    (by omega) (layerIndex m T r) (layer_index_lt (by omega) (by omega) hrm)
  exact Nat.mul_pos h0 h1

/-- Exact feasibility of the canonical limiting reference, including h=0,
k=0 and k=T-1. Each mode has the same designated high labels. -/
theorem ig_canonical_reference_data {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (high : Fin m → Bool) (hh : highSize high = r) :
    (∀ e, 0 ≤ igCanonicalReference (T := T) r high e) ∧
    (∀ e, rowHighCount (fun _ => high) e ≠ layerIndex m T r →
      rowHighCount (fun _ => high) e ≠ layerIndex m T r + 1 →
      igCanonicalReference (T := T) r high e = 0) ∧
    mass (igCanonicalReference (T := T) r high) = (m : ℝ) ∧
    (∀ t i, margin (igCanonicalReference (T := T) r high) t i = 1) ∧
    (∀ t i, rowLayerMargin (igCanonicalReference (T := T) r high)
      (fun _ => high) (layerIndex m T r) t i =
      igLowerDegreeSlope m T r (fun _ => high) t i) := by
  have hl : 0 < lowSize high := by
    have hs := low_high_sizes high
    omega
  have hlow : lowSize high = m - r := by
    have hs := low_high_sizes high
    omega
  have hrem := layer_remainder_lt (T := T) (r := r) (by omega : 0 < m)
  have hsub : ((m - layerRemainder m T r : ℕ) : ℝ) =
      (m : ℝ) - (layerRemainder m T r : ℝ) := Nat.cast_sub hrem.le
  have hk := layer_index_lt (T := T) (r := r) (by omega : 0 < m) (by omega) hrm
  have hd := constant_two_layer_data high (by omega : 0 < T) hl
    (by omega : 0 < highSize high) (layerIndex m T r) hk
    ((m - layerRemainder m T r : ℕ) : ℝ) (layerRemainder m T r : ℝ)
    (Nat.cast_nonneg _) (Nat.cast_nonneg _)
  change (∀ e, 0 ≤ igCanonicalReference (T := T) r high e) ∧ _ at ⊢
  have hs : ∀ e, rowHighCount (fun _ => high) e ≠ layerIndex m T r →
      rowHighCount (fun _ => high) e ≠ layerIndex m T r + 1 →
      igCanonicalReference (T := T) r high e = 0 := by
    intro e he0 he1
    exact hd.2.1 e (by simpa [ig_row_high_count_constant] using he0)
      (by simpa [ig_row_high_count_constant] using he1)
  refine ⟨hd.1, hs, ?_, ?_, ?_⟩
  · rw [row_two_layer_mass _ _ _ hs, ig_row_layer_mass_constant,
      ig_row_layer_mass_constant]
    change layerMass (constantTwoLayer high (layerIndex m T r) _ _) high _ +
      layerMass (constantTwoLayer high (layerIndex m T r) _ _) high _ = _
    rw [hd.2.2.1, hd.2.2.2.1, hsub]
    ring
  · intro t i
    rw [row_two_layer_margin _ _ _ hs, ig_row_layer_margin_constant,
      ig_row_layer_margin_constant]
    by_cases hi : high i = true
    · rw [hd.2.2.2.2.2.2.1 t i hi, hd.2.2.2.2.2.2.2 t i hi, hh, hsub]
      exact high_slopes_sum (m := m) (by omega : 0 < T) hr
    · rw [hd.2.2.2.2.1 t i hi, hd.2.2.2.2.2.1 t i hi, hlow, hsub]
      exact low_slopes_sum (T := T) (by omega : 0 < T) hrm
  · intro t i
    rw [ig_row_layer_margin_constant]
    by_cases hi : high i = true
    · rw [hd.2.2.2.2.2.2.1 t i hi, hh, hsub]
      simp [igLowerDegreeSlope, hi]
    · rw [hd.2.2.2.2.1 t i hi, hlow, hsub]
      simp only [igLowerDegreeSlope, hi, ite_false]
      rw [Nat.cast_sub hk.le]

/-- The explicit natural tensor is exactly P times the limiting reference. -/
theorem ig_canonical_increment_cast {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (high : Fin m → Bool) (hh : highSize high = r) (e : Cell m T) :
    (igCanonicalIncrement (T := T) r high e : ℝ) =
      (igCanonicalPeriod (T := T) r high : ℝ) *
        igCanonicalReference (T := T) r high e := by
  have hl : 0 < lowSize high := by
    have hs := low_high_sizes high
    omega
  obtain ⟨h0, h1⟩ := adjacent_layer_cells_card_pos high (by omega) hl
    (by omega) (layerIndex m T r) (layer_index_lt (by omega) (by omega) hrm)
  have h0n : ((layerCells (T := T) high (layerIndex m T r)).card : ℝ) ≠ 0 :=
    by exact_mod_cast Nat.ne_of_gt h0
  have h1n : ((layerCells (T := T) high (layerIndex m T r + 1)).card : ℝ) ≠ 0 :=
    by exact_mod_cast Nat.ne_of_gt h1
  by_cases he0 : highCount high e = layerIndex m T r
  · have he1 : highCount high e ≠ layerIndex m T r + 1 := by omega
    simp only [igCanonicalIncrement, he0, ite_true, igCanonicalPeriod,
      Nat.cast_mul, igCanonicalReference, constantTwoLayer, Pi.add_apply,
      constantLayer, he1, ite_false, add_zero]
    field_simp
  · by_cases he1 : highCount high e = layerIndex m T r + 1
    · simp only [igCanonicalIncrement, he0, ite_false, he1, ite_true,
        igCanonicalPeriod, Nat.cast_mul, igCanonicalReference, constantTwoLayer,
        Pi.add_apply, constantLayer, zero_add]
      field_simp
    · simp [igCanonicalIncrement, igCanonicalReference, constantTwoLayer,
        constantLayer, he0, he1]

end DegreeSix.GeneralTensor

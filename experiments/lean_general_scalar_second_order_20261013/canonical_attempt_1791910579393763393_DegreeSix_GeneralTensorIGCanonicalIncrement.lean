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
    unfold igCanonicalReference
    by_cases hi : high i = true
    · rw [hd.2.2.2.2.2.2.1 t i hi, hd.2.2.2.2.2.2.2 t i hi, hh, hsub]
      exact high_slopes_sum (m := m) (by omega : 0 < T) hr
    · rw [hd.2.2.2.2.1 t i hi, hd.2.2.2.2.2.1 t i hi, hlow, hsub]
      exact low_slopes_sum (T := T) (by omega : 0 < T) hrm
  · intro t i
    rw [ig_row_layer_margin_constant]
    unfold igCanonicalReference
    by_cases hi : high i = true
    · rw [hd.2.2.2.2.2.2.1 t i hi, hh, hsub]
      simp [igLowerDegreeSlope, hi]
    · rw [hd.2.2.2.2.1 t i hi, hlow, hsub]
      simp [igLowerDegreeSlope, hi, Nat.cast_sub hk.le]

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
  · simp [igCanonicalIncrement, igCanonicalPeriod, igCanonicalReference,
      constantTwoLayer, constantLayer, he0]
    field_simp
  · by_cases he1 : highCount high e = layerIndex m T r + 1
    · simp [igCanonicalIncrement, igCanonicalPeriod, igCanonicalReference,
        constantTwoLayer, constantLayer, he1]
      field_simp
    · simp [igCanonicalIncrement, igCanonicalReference, constantTwoLayer,
        constantLayer, he0, he1]

/-- Derive every increment obligation from a cellwise scaling and exact
normalized reference data. -/
theorem ig_scaled_natural_increment_data {m T r P : ℕ}
    (H : IntegerTensor m T) (B : RealTensor m T)
    (high : Fin T → Fin m → Bool)
    (hscale : ∀ e, (H e : ℝ) = (P : ℝ) * B e)
    (hmass : mass B = (m : ℝ))
    (hmargin : ∀ t i, margin B t i = 1)
    (hsupport : ∀ e, rowHighCount high e ≠ layerIndex m T r →
      rowHighCount high e ≠ layerIndex m T r + 1 → B e = 0)
    (hdegree : ∀ t i, rowLayerMargin B high (layerIndex m T r) t i =
      igLowerDegreeSlope m T r high t i) :
    (∑ e, H e) = m * P ∧
    (∀ t i, naturalMargin H t i = P) ∧
    (∀ e, rowHighCount high e ≠ layerIndex m T r →
      rowHighCount high e ≠ layerIndex m T r + 1 → H e = 0) ∧
    (∀ t i, (naturalRowLayerMargin H high (layerIndex m T r) t i : ℝ) =
      (P : ℝ) * igLowerDegreeSlope m T r high t i) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · have he : ((∑ e, H e : ℕ) : ℝ) = (m : ℝ) * (P : ℝ) := by
      calc
        _ = ∑ e, (P : ℝ) * B e := by simp only [Nat.cast_sum, hscale]
        _ = (P : ℝ) * mass B := by rw [← Finset.mul_sum]; rfl
        _ = _ := by rw [hmass]; ring
    exact_mod_cast he
  · intro t i
    have he : (naturalMargin H t i : ℝ) = (P : ℝ) := by
      calc
        _ = (P : ℝ) * margin B t i := by
          simp only [naturalMargin, margin, Nat.cast_sum, Nat.cast_ite,
            Nat.cast_zero, hscale, Finset.mul_sum, mul_ite, mul_zero]
        _ = _ := by rw [hmargin]; ring
    exact_mod_cast he
  · intro e he0 he1
    have he := hscale e
    rw [hsupport e he0 he1, mul_zero] at he
    exact_mod_cast he
  · intro t i
    calc
      _ = (P : ℝ) * rowLayerMargin B high (layerIndex m T r) t i := by
        simp only [naturalRowLayerMargin, rowLayerMargin, Nat.cast_sum,
          Nat.cast_ite, Nat.cast_zero, hscale, Finset.mul_sum,
          mul_ite, mul_zero, ite_and]
      _ = _ := by rw [hdegree]

/-- The positive period and all concrete natural increment data are derived. -/
theorem ig_canonical_increment_data {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (high : Fin m → Bool) (hh : highSize high = r) :
    0 < igCanonicalPeriod (T := T) r high ∧
    (∑ e, igCanonicalIncrement (T := T) r high e) =
      m * igCanonicalPeriod (T := T) r high ∧
    (∀ t i, naturalMargin (igCanonicalIncrement (T := T) r high) t i =
      igCanonicalPeriod (T := T) r high) ∧
    (∀ e, rowHighCount (fun _ => high) e ≠ layerIndex m T r →
      rowHighCount (fun _ => high) e ≠ layerIndex m T r + 1 →
      igCanonicalIncrement (T := T) r high e = 0) ∧
    (∀ t i, (naturalRowLayerMargin (igCanonicalIncrement (T := T) r high)
      (fun _ => high) (layerIndex m T r) t i : ℝ) =
      (igCanonicalPeriod (T := T) r high : ℝ) *
        igLowerDegreeSlope m T r (fun _ => high) t i) := by
  obtain ⟨_, hs, hmass, hmargin, hdegree⟩ :=
    ig_canonical_reference_data hm hT hr hrm high hh
  exact ⟨ig_canonical_period_pos hm hT hr hrm high hh,
    ig_scaled_natural_increment_data _ _ _
      (ig_canonical_increment_cast hm hT hr hrm high hh)
      hmass hmargin hs hdegree⟩

/-- Zero upper mass contributes no q-proportional upper-layer cells. -/
theorem ig_canonical_increment_zero_upper {m T r : ℕ}
    (high : Fin m → Bool) (hh : layerRemainder m T r = 0)
    (e : Cell m T) (he : rowHighCount (fun _ => high) e = layerIndex m T r + 1) :
    igCanonicalIncrement (T := T) r high e = 0 := by
  rw [ig_row_high_count_constant] at he
  simp [igCanonicalIncrement, he, hh]

end DegreeSix.GeneralTensor

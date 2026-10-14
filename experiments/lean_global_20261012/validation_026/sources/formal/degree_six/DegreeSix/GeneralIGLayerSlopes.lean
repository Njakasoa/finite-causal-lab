import DegreeSix.GeneralCanonicalNorm

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.IG
open scoped BigOperators

def lowSize (m r : ℕ) : ℕ := m - r

def layerIndex (m T r : ℕ) : ℕ := T * r / m

def layerRemainder (m T r : ℕ) : ℕ := T * r % m

/-- Slopes of the lower central layer. Every subtraction in a slope is
performed in the real numbers, not truncated in the natural numbers. -/
def lowSlope0 (m T r : ℕ) : ℝ :=
  ((T : ℝ) - (layerIndex m T r : ℝ)) *
    ((m : ℝ) - (layerRemainder m T r : ℝ)) /
      ((T : ℝ) * (lowSize m r : ℝ))

def highSlope0 (m T r : ℕ) : ℝ :=
  (layerIndex m T r : ℝ) * ((m : ℝ) - (layerRemainder m T r : ℝ)) /
    ((T : ℝ) * (r : ℝ))

/-- Slopes of the upper central layer, with real subtraction also at
k=T-1. These definitions make no claim about the charges. -/
def lowSlope1 (m T r : ℕ) : ℝ :=
  ((T : ℝ) - (layerIndex m T r : ℝ) - 1) * (layerRemainder m T r : ℝ) /
    ((T : ℝ) * (lowSize m r : ℝ))

def highSlope1 (m T r : ℕ) : ℝ :=
  ((layerIndex m T r : ℝ) + 1) * (layerRemainder m T r : ℝ) /
    ((T : ℝ) * (r : ℝ))

theorem low_size_pos {m r : ℕ} (hrm : r < m) : 0 < lowSize m r :=
  Nat.sub_pos_of_lt hrm

theorem low_size_real {m r : ℕ} (hrm : r < m) :
    (lowSize m r : ℝ) = (m : ℝ) - (r : ℝ) := by
  exact Nat.cast_sub (Nat.le_of_lt hrm)

theorem layer_index_lt {m T r : ℕ} (hm : 0 < m) (hT : 0 < T) (hrm : r < m) :
    layerIndex m T r < T := by
  exact (Nat.div_lt_iff_lt_mul hm).mpr (Nat.mul_lt_mul_of_pos_left hrm hT)

theorem layer_remainder_lt {m T r : ℕ} (hm : 0 < m) :
    layerRemainder m T r < m := Nat.mod_lt (T * r) hm

theorem layer_division (m T r : ℕ) :
    T * r = layerIndex m T r * m + layerRemainder m T r := by
  simpa only [layerIndex, layerRemainder, Nat.mul_comm] using (Nat.div_add_mod (T * r) m).symm

theorem layer_division_real (m T r : ℕ) :
    (T : ℝ) * (r : ℝ) = (layerIndex m T r : ℝ) * (m : ℝ) +
      (layerRemainder m T r : ℝ) := by
  exact_mod_cast layer_division m T r

/-- All four IG layer slopes are nonnegative. The k=T-1 boundary is
included because T-k-1 is then exactly zero in the real numbers. -/
theorem layer_slopes_nonnegative {m T r : ℕ} (hm : 0 < m) (hT : 0 < T)
    (hr : 0 < r) (hrm : r < m) :
    0 ≤ lowSlope0 m T r ∧ 0 ≤ highSlope0 m T r ∧
      0 ≤ lowSlope1 m T r ∧ 0 ≤ highSlope1 m T r := by
  have hT' : 0 < (T : ℝ) := by exact_mod_cast hT
  have hr' : 0 < (r : ℝ) := by exact_mod_cast hr
  have hl' : 0 < (lowSize m r : ℝ) := by exact_mod_cast low_size_pos hrm
  have hk : (layerIndex m T r : ℝ) + 1 ≤ (T : ℝ) := by
    exact_mod_cast Nat.succ_le_of_lt (layer_index_lt hm hT hrm)
  have hh : (layerRemainder m T r : ℝ) < (m : ℝ) := by
    exact_mod_cast layer_remainder_lt hm
  have hkm : 0 ≤ (T : ℝ) - (layerIndex m T r : ℝ) := by linarith
  have hk1 : 0 ≤ (T : ℝ) - (layerIndex m T r : ℝ) - 1 := by linarith
  have hmh : 0 ≤ (m : ℝ) - (layerRemainder m T r : ℝ) := by linarith
  unfold lowSlope0 highSlope0 lowSlope1 highSlope1
  exact ⟨div_nonneg (mul_nonneg hkm hmh) (le_of_lt (mul_pos hT' hl')),
    div_nonneg (mul_nonneg (Nat.cast_nonneg _) hmh) (le_of_lt (mul_pos hT' hr')),
    div_nonneg (mul_nonneg hk1 (Nat.cast_nonneg _)) (le_of_lt (mul_pos hT' hl')),
    div_nonneg (mul_nonneg (by positivity) (Nat.cast_nonneg _))
      (le_of_lt (mul_pos hT' hr'))⟩

theorem low_slopes_sum {m T r : ℕ} (hT : 0 < T) (hrm : r < m) :
    lowSlope0 m T r + lowSlope1 m T r = 1 := by
  have hTne : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hlne : (lowSize m r : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt (low_size_pos hrm)
  have hd := layer_division_real m T r
  have hl := low_size_real hrm
  unfold lowSlope0 lowSlope1
  field_simp [hTne, hlne]
  nlinarith

theorem high_slopes_sum {m T r : ℕ} (hT : 0 < T) (hr : 0 < r) :
    highSlope0 m T r + highSlope1 m T r = 1 := by
  have hTne : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hrne : (r : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hr
  have hd := layer_division_real m T r
  unfold highSlope0 highSlope1
  field_simp [hTne, hrne]
  nlinarith

theorem lower_layer_mass {m T r : ℕ} (hT : 0 < T) (hr : 0 < r) (hrm : r < m) :
    (lowSize m r : ℝ) * lowSlope0 m T r + (r : ℝ) * highSlope0 m T r =
      (m : ℝ) - (layerRemainder m T r : ℝ) := by
  have hTne : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hrne : (r : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hr
  have hlne : (lowSize m r : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt (low_size_pos hrm)
  unfold lowSlope0 highSlope0
  field_simp [hTne, hrne, hlne]
  ring

theorem upper_layer_mass {m T r : ℕ} (hT : 0 < T) (hr : 0 < r) (hrm : r < m) :
    (lowSize m r : ℝ) * lowSlope1 m T r + (r : ℝ) * highSlope1 m T r =
      (layerRemainder m T r : ℝ) := by
  have hTne : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hrne : (r : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hr
  have hlne : (lowSize m r : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt (low_size_pos hrm)
  unfold lowSlope1 highSlope1
  field_simp [hTne, hrne, hlne]
  ring

theorem layer_slopes_unit_interval {m T r : ℕ} (hm : 0 < m) (hT : 0 < T)
    (hr : 0 < r) (hrm : r < m) :
    lowSlope0 m T r ∈ Set.Icc 0 1 ∧ highSlope0 m T r ∈ Set.Icc 0 1 ∧
      lowSlope1 m T r ∈ Set.Icc 0 1 ∧ highSlope1 m T r ∈ Set.Icc 0 1 := by
  obtain ⟨hl0, hh0, hl1, hh1⟩ := layer_slopes_nonnegative hm hT hr hrm
  have hl := low_slopes_sum hT hrm
  have hh := high_slopes_sum (m := m) hT hr
  exact ⟨⟨hl0, by linarith⟩, ⟨hh0, by linarith⟩,
    ⟨hl1, by linarith⟩, ⟨hh1, by linarith⟩⟩

/-- When h=0, the whole unit margin is in the lower layer. This is a
statement about slopes only and imposes no condition on profile charges. -/
theorem zero_remainder_slopes {m T r : ℕ} (hT : 0 < T) (hr : 0 < r)
    (hrm : r < m) (hh : layerRemainder m T r = 0) :
    lowSlope0 m T r = 1 ∧ highSlope0 m T r = 1 ∧
      lowSlope1 m T r = 0 ∧ highSlope1 m T r = 0 := by
  have hl1 : lowSlope1 m T r = 0 := by simp [lowSlope1, hh]
  have hh1 : highSlope1 m T r = 0 := by simp [highSlope1, hh]
  have hl0 := low_slopes_sum hT hrm
  have hh0 := high_slopes_sum (m := m) hT hr
  rw [hl1, add_zero] at hl0
  rw [hh1, add_zero] at hh0
  exact ⟨hl0, hh0, hl1, hh1⟩

theorem zero_index_high_lower_slope {m T r : ℕ} (hk : layerIndex m T r = 0) :
    highSlope0 m T r = 0 := by simp [highSlope0, hk]

theorem last_index_low_upper_slope {m T r : ℕ} (hT : 0 < T)
    (hk : layerIndex m T r = T - 1) : lowSlope1 m T r = 0 := by
  have hk' : (layerIndex m T r : ℝ) = (T : ℝ) - 1 := by
    rw [hk, Nat.cast_sub (Nat.succ_le_of_lt hT), Nat.cast_one]
  have hz : (T : ℝ) - (layerIndex m T r : ℝ) - 1 = 0 := by linarith
  simp only [lowSlope1, hz, zero_mul, zero_div]

/-- A two-layer/two-side interface; side 0 is low and side 1 is high. -/
def sideSlope (m T r : ℕ) (layer side : Fin 2) : ℝ :=
  if side = 0 then (if layer = 0 then lowSlope0 m T r else lowSlope1 m T r)
  else (if layer = 0 then highSlope0 m T r else highSlope1 m T r)

theorem side_slope_unit_interval {m T r : ℕ} (hm : 0 < m) (hT : 0 < T)
    (hr : 0 < r) (hrm : r < m) (layer side : Fin 2) :
    sideSlope m T r layer side ∈ Set.Icc 0 1 := by
  have h := layer_slopes_unit_interval hm hT hr hrm
  fin_cases layer <;> fin_cases side
  · simpa [sideSlope] using h.1
  · simpa [sideSlope] using h.2.1
  · simpa [sideSlope] using h.2.2.1
  · simpa [sideSlope] using h.2.2.2

theorem side_slopes_sum {m T r : ℕ} (hT : 0 < T) (hr : 0 < r)
    (hrm : r < m) (side : Fin 2) :
    sideSlope m T r 0 side + sideSlope m T r 1 side = 1 := by
  fin_cases side
  · simpa [sideSlope] using low_slopes_sum hT hrm
  · simpa [sideSlope] using high_slopes_sum hT hr

/-- Summary in the original IG parameter range m,T≥2 and 0<r<m. -/
theorem ig_layer_slopes (m T r : ℕ) (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m) :
    0 < lowSize m r ∧ layerIndex m T r < T ∧ layerRemainder m T r < m ∧
      T * r = layerIndex m T r * m + layerRemainder m T r ∧
      (∀ layer side, sideSlope m T r layer side ∈ Set.Icc 0 1) ∧
      (∀ side, sideSlope m T r 0 side + sideSlope m T r 1 side = 1) ∧
      ((lowSize m r : ℝ) * lowSlope0 m T r + (r : ℝ) * highSlope0 m T r =
        (m : ℝ) - (layerRemainder m T r : ℝ)) ∧
      ((lowSize m r : ℝ) * lowSlope1 m T r + (r : ℝ) * highSlope1 m T r =
        (layerRemainder m T r : ℝ)) := by
  have hm' : 0 < m := by omega
  have hT' : 0 < T := by omega
  exact ⟨low_size_pos hrm, layer_index_lt hm' hT' hrm, layer_remainder_lt hm',
    layer_division m T r, side_slope_unit_interval hm' hT' hr hrm,
    side_slopes_sum hT' hr hrm, lower_layer_mass hT' hr hrm, upper_layer_mass hT' hr hrm⟩

end DegreeSix.GeneralPopulation.IG

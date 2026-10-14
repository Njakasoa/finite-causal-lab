import DegreeSix.GeneralTensorGHStabilization
import DegreeSix.GeneralIGLayerSlopes

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open DegreeSix.GeneralPopulation.IG

/-- The positive numerator of the fixed-format scalar curvature.  Its
natural expression keeps the endpoint cases and a zero layer remainder. -/
def scalarVarianceNumerator (m T r : ℕ) : ℕ :=
  m * ((m - layerRemainder m T r) * layerIndex m T r *
      (T - layerIndex m T r) +
    layerRemainder m T r * (layerIndex m T r + 1) *
      (T - layerIndex m T r - 1))

def scalarVariance (m T r : ℕ) : ℝ :=
  (scalarVarianceNumerator m T r : ℝ) / (m : ℝ) ^ 2

def scalarFirstDerivative (m T r : ℕ) : ℝ :=
  (T : ℝ) * (r : ℝ) * ((m - r : ℕ) : ℝ) / (m : ℝ) ^ 2

def scalarRootSlope (m T r : ℕ) : ℝ :=
  scalarFirstDerivative m T r / scalarVariance m T r

def scalarMeanCorrection (m T r : ℕ) : ℝ :=
  (scalarFirstDerivative m T r) ^ 2 / (2 * scalarVariance m T r)

theorem scalar_variance_numerator_pos {m T r : ℕ}
    (hm : 0 < m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    0 < scalarVarianceNumerator m T r := by
  let k := layerIndex m T r
  let h := layerRemainder m T r
  have hk : k < T := layer_index_lt hm (by omega) hrm
  have hh : h < m := layer_remainder_lt hm
  have hmk : 0 < m - h := Nat.sub_pos_of_lt hh
  have hTk : 0 < T - k := Nat.sub_pos_of_lt hk
  apply Nat.mul_pos hm
  change 0 < (m - h) * k * (T - k) + h * (k + 1) * (T - k - 1)
  by_cases hk0 : k = 0
  · have hd : T * r = h := by
      have hd' : T * r = k * m + h := layer_division m T r
      simpa only [hk0, zero_mul, zero_add] using hd'
    have hh0 : 0 < h := by rw [← hd]; positivity
    have htail : 0 < T - k - 1 := by omega
    exact lt_of_lt_of_le (Nat.mul_pos (Nat.mul_pos hh0 (by omega)) htail)
      (Nat.le_add_left _ _)
  · have hfirst : 0 < (m - h) * k * (T - k) :=
      Nat.mul_pos (Nat.mul_pos hmk (by omega)) hTk
    exact lt_of_lt_of_le hfirst (Nat.le_add_right _ _)

/-- The elementary variance formula in EL.9, with all subtraction on the
right interpreted in the reals. -/
theorem scalar_variance_numerator_formula {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r < m) :
    (scalarVarianceNumerator m T r : ℝ) =
      (T : ℝ) ^ 2 * (r : ℝ) * ((m : ℝ) - (r : ℝ)) -
        (layerRemainder m T r : ℝ) *
          ((m : ℝ) - (layerRemainder m T r : ℝ)) := by
  have hk := layer_index_lt hm hT hrm
  have hh := layer_remainder_lt (T := T) (r := r) hm
  have htail : 1 ≤ T - layerIndex m T r := by omega
  have hd := layer_division_real m T r
  simp only [scalarVarianceNumerator, Nat.cast_mul, Nat.cast_add,
    Nat.cast_one, Nat.cast_sub hh.le, Nat.cast_sub hk.le,
    Nat.cast_sub htail]
  linear_combination
    ((T : ℝ) * (r : ℝ) +
      (layerIndex m T r : ℝ) * (m : ℝ) +
      (layerRemainder m T r : ℝ) -
      (m : ℝ) * (T : ℝ)) * hd

theorem scalar_variance_pos {m T r : ℕ}
    (hm : 0 < m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    0 < scalarVariance m T r := by
  unfold scalarVariance
  exact div_pos (by exact_mod_cast scalar_variance_numerator_pos hm hT hr hrm)
    (by positivity)

theorem scalar_first_derivative_pos {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hr : 0 < r) (hrm : r < m) :
    0 < scalarFirstDerivative m T r := by
  have hl : 0 < m - r := Nat.sub_pos_of_lt hrm
  unfold scalarFirstDerivative
  positivity

theorem scalar_root_slope_pos {m T r : ℕ}
    (hm : 0 < m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    0 < scalarRootSlope m T r :=
  div_pos (scalar_first_derivative_pos hm (by omega) hr hrm)
    (scalar_variance_pos hm hT hr hrm)

theorem scalar_mean_correction_pos {m T r : ℕ}
    (hm : 0 < m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    0 < scalarMeanCorrection m T r := by
  exact div_pos (sq_pos_of_pos (scalar_first_derivative_pos hm (by omega) hr hrm))
    (mul_pos (by norm_num) (scalar_variance_pos hm hT hr hrm))

theorem scalar_variance_fraction_formula {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r < m) :
    scalarVariance m T r =
      (T : ℝ) ^ 2 * ((r : ℝ) / (m : ℝ)) *
        (1 - (r : ℝ) / (m : ℝ)) -
      ((layerRemainder m T r : ℝ) / (m : ℝ)) *
        (1 - (layerRemainder m T r : ℝ) / (m : ℝ)) := by
  unfold scalarVariance
  rw [scalar_variance_numerator_formula hm hT hrm]
  have hmne : (m : ℝ) ≠ 0 := by positivity
  field_simp [hmne]
  <;> ring

theorem scalar_first_derivative_fraction_formula {m T r : ℕ}
    (hm : 0 < m) (hrm : r < m) :
    scalarFirstDerivative m T r =
      (T : ℝ) * ((r : ℝ) / (m : ℝ)) *
        (1 - (r : ℝ) / (m : ℝ)) := by
  unfold scalarFirstDerivative
  rw [Nat.cast_sub hrm.le]
  have hmne : (m : ℝ) ≠ 0 := by positivity
  field_simp [hmne]
  <;> ring

/-- These are parameter identifications only; the general asymptotic
limits require the separate scalar expansion. -/
theorem scalar_parameters_d6 :
    scalarVariance 16 3 10 = 2 ∧
    scalarFirstDerivative 16 3 10 = 45 / 64 ∧
    scalarRootSlope 16 3 10 = 45 / 128 ∧
    scalarMeanCorrection 16 3 10 = 2025 / 16384 := by
  norm_num [scalarVariance, scalarFirstDerivative, scalarRootSlope,
    scalarMeanCorrection, scalarVarianceNumerator, layerIndex, layerRemainder]

end DegreeSix.GeneralTensor

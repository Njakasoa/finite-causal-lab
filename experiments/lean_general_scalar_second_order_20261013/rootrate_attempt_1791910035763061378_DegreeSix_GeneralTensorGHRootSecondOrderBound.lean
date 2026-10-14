import DegreeSix.GeneralTensorScalarRootLimit

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open DegreeSix.GeneralPopulation.IG

/-- Public power difference estimate, valid at both endpoints of `[1,2]`. -/
theorem gh_root_power_difference_bound (z : ℝ) (j : ℕ)
    (hz1 : 1 ≤ z) (hz2 : z ≤ 2) :
    z ^ j - 1 ≤ (j : ℝ) * (2 : ℝ) ^ j * (z - 1) := by
  induction j with
  | zero => simp
  | succ j ih =>
    have hd : 0 ≤ z - 1 := by linarith
    have hpow : 1 ≤ z ^ j := one_le_pow₀ hz1
    have hp2 : 1 ≤ (2 : ℝ) ^ j := one_le_pow₀ (by norm_num)
    have hm : z * (z ^ j - 1) ≤ 2 * (z ^ j - 1) := by
      nlinarith [mul_nonneg (sub_nonneg.mpr hz2)
        (sub_nonneg.mpr hpow)]
    have hi : 2 * (z ^ j - 1) ≤
        2 * ((j : ℝ) * (2 : ℝ) ^ j * (z - 1)) := by nlinarith [ih]
    rw [pow_succ, pow_succ, Nat.cast_succ]
    nlinarith [mul_nonneg (sub_nonneg.mpr hp2) hd]

/-- Public quadratic power remainder, without derivatives. -/
theorem gh_root_power_quadratic_bound (z : ℝ) (j : ℕ)
    (hz1 : 1 ≤ z) (hz2 : z ≤ 2) :
    z ^ j ≤ 1 + (j : ℝ) * (z - 1) +
      (j : ℝ) ^ 2 * (2 : ℝ) ^ j * (z - 1) ^ 2 := by
  induction j with
  | zero => simp
  | succ j ih =>
    let d : ℝ := z - 1
    let C : ℝ := (j : ℝ) ^ 2 * (2 : ℝ) ^ j
    have hd : 0 ≤ d := by dsimp [d]; linarith
    have hC : 0 ≤ C := by dsimp [C]; positivity
    have hp : 1 ≤ (2 : ℝ) ^ j := one_le_pow₀ (by norm_num)
    have hbern : 0 ≤ z ^ j - 1 - (j : ℝ) * d := by
      have h := one_add_mul_sub_le_pow (by linarith : (-1 : ℝ) ≤ z) j
      dsimp [d]
      linarith
    have hrem : z ^ j - 1 - (j : ℝ) * d ≤ C * d ^ 2 := by
      dsimp [C, d]
      linarith [ih]
    have hcoeff : 2 * C + (j : ℝ) ≤
        ((j : ℝ) + 1) ^ 2 * (2 : ℝ) ^ (j + 1) := by
      have haux : 0 ≤ (4 * (j : ℝ) + 2) * ((2 : ℝ) ^ j - 1) := by
        positivity
      have hstep : (j : ℝ) ≤ (4 * (j : ℝ) + 2) * (2 : ℝ) ^ j := by
        nlinarith [haux]
      calc
        2 * C + (j : ℝ) ≤
            2 * C + (4 * (j : ℝ) + 2) * (2 : ℝ) ^ j := by linarith
        _ = ((j : ℝ) + 1) ^ 2 * (2 : ℝ) ^ (j + 1) := by
          dsimp [C]
          rw [pow_succ]
          ring
    have hscale : z * (z ^ j - 1 - (j : ℝ) * d) ≤
        2 * C * d ^ 2 := by
      have hmul := mul_le_mul_of_nonneg_left hrem (by linarith : 0 ≤ z)
      have htwo : z * (z ^ j - 1 - (j : ℝ) * d) ≤
          2 * (z ^ j - 1 - (j : ℝ) * d) := by
        nlinarith [mul_nonneg (sub_nonneg.mpr hz2) hbern]
      nlinarith
    have hlast : (2 * C + (j : ℝ)) * d ^ 2 ≤
        (((j : ℝ) + 1) ^ 2 * (2 : ℝ) ^ (j + 1)) * d ^ 2 :=
      mul_le_mul_of_nonneg_right hcoeff (sq_nonneg d)
    have hrec : z ^ (j + 1) - 1 - ((j : ℝ) + 1) * d =
        z * (z ^ j - 1 - (j : ℝ) * d) + (j : ℝ) * d ^ 2 := by
      rw [pow_succ]
      dsimp [d]
      ring
    rw [Nat.cast_succ]
    dsimp [d] at *
    nlinarith [hscale, hlast, hrec]

/-- The integral variance numerator is at least one full factor of m. -/
theorem scalar_variance_numerator_ge_m {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    m ≤ scalarVarianceNumerator m T r := by
  have hV := scalar_variance_numerator_pos (by omega : 0 < m) hT hr hrm
  apply Nat.le_of_dvd hV
  refine ⟨((m - layerRemainder m T r) * layerIndex m T r *
      (T - layerIndex m T r) +
    layerRemainder m T r * (layerIndex m T r + 1) *
      (T - layerIndex m T r - 1)), ?_⟩
  rfl

/-- The layer secant slope is exactly the Euclidean remainder minus m. -/
theorem gh_root_secant_identity {m T r : ℕ} (hrm : r < m) :
    (r : ℝ) * ((T : ℝ) - (layerIndex m T r : ℝ) - 1) -
      ((m-r : ℕ) : ℝ) * ((layerIndex m T r : ℝ) + 1) =
      (layerRemainder m T r : ℝ) - (m : ℝ) := by
  rw [Nat.cast_sub hrm.le]
  linear_combination layer_division_real m T r

/-- Exact finite-scale linearized stationarity identity (A). No estimate or
asymptotic argument enters this equation. -/
theorem finite_gh_root_linear_identity {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2*m*T ≤ q) (z : ℝ)
    (hroot : ghStationarity T (finiteGHK m T r q) (m-r) r
      (finiteGHA m T r q) (finiteGHB m T r q) z = 0) :
    (scalarVarianceNumerator m T r : ℝ) * (q : ℝ) * (z - 1) -
        (T : ℝ) * (r : ℝ) * ((m-r : ℕ) : ℝ) =
      -((T : ℝ) * (r : ℝ) * ((m-r : ℕ) : ℝ)) * (q : ℝ) *
          (z ^ T - 1 - (T : ℝ) * (z - 1)) +
        ((m : ℝ) - (layerRemainder m T r : ℝ)) *
          (r * (T - layerIndex m T r) : ℕ) * (z - 1) -
        (r : ℝ) * ((T : ℝ) - (layerIndex m T r : ℝ) - 1) *
          (finiteGHB m T r q : ℝ) * (z - 1) * (z ^ T - 1) := by
  have hqpos : 0 < q := lt_of_lt_of_le
    (Nat.mul_pos (Nat.mul_pos (by omega : 0 < 2) (by omega : 0 < m))
      (by omega : 0 < T)) hq
  have hqne : (q : ℝ) ≠ 0 := by exact_mod_cast (ne_of_gt hqpos)
  have hk := finite_gh_index_stabilizes hm hT hr hrm hq
  have hb := finite_gh_upper_mass_stabilizes hm hT hr hrm hq
  have hbR : (finiteGHB m T r q : ℝ) =
      (layerRemainder m T r : ℝ) * (q : ℝ) +
        (r * (T - layerIndex m T r) : ℕ) := by
    exact_mod_cast hb
  have hv := scalar_variance_numerator_formula
    (by omega : 0 < m) (by omega : 0 < T) hrm
  have hvar : (scalarVarianceNumerator m T r : ℝ) =
      (T : ℝ) * ((T : ℝ) * (r : ℝ) * ((m-r : ℕ) : ℝ)) -
        (layerRemainder m T r : ℝ) *
          ((m : ℝ) - (layerRemainder m T r : ℝ)) := by
    rw [Nat.cast_sub hrm.le] at hv
    calc
      _ = (T : ℝ) ^ 2 * (r : ℝ) * ((m : ℝ) - (r : ℝ)) -
          (layerRemainder m T r : ℝ) *
            ((m : ℝ) - (layerRemainder m T r : ℝ)) := hv
      _ = _ := by ring
  have hslope := gh_root_secant_identity (T := T) hrm
  have hgeom := scalar_geometric_sum_identity T z
  have hrootid := finite_gh_root_geometric_identity hm hT
    (show 1 ≤ q by omega) hr hrm z hroot
  rw [hk] at hrootid
  have hcore : (T : ℝ) * (r : ℝ) * ((m-r : ℕ) : ℝ) =
      ((T : ℝ) * (r : ℝ) * ((m-r : ℕ) : ℝ)) * (q : ℝ) *
          (z ^ T - 1) +
        (finiteGHB m T r q : ℝ) * (z - 1) *
          ((r : ℝ) * z ^ T *
              ((T : ℝ) - (layerIndex m T r : ℝ) - 1) -
            ((m-r : ℕ) : ℝ) * ((layerIndex m T r : ℝ) + 1)) := by
    calc
      _ = (q : ℝ) * (z - 1) *
          ((T : ℝ) * ((m-r : ℕ) : ℝ) * (r : ℝ) *
              scalarGeometricSum T z +
            ((finiteGHB m T r q : ℝ) / (q : ℝ)) *
              ((r : ℝ) * z ^ T *
                  ((T : ℝ) - (layerIndex m T r : ℝ) - 1) -
                ((m-r : ℕ) : ℝ) * ((layerIndex m T r : ℝ) + 1))) :=
        by simpa only [mul_comm, mul_left_comm, mul_assoc] using hrootid
      _ = _ := by rw [← hgeom]; field_simp [hqne]; ring
  have hinner : (r : ℝ) * z ^ T *
          ((T : ℝ) - (layerIndex m T r : ℝ) - 1) -
        ((m-r : ℕ) : ℝ) * ((layerIndex m T r : ℝ) + 1) =
      ((layerRemainder m T r : ℝ) - (m : ℝ)) +
        (r : ℝ) * ((T : ℝ) - (layerIndex m T r : ℝ) - 1) *
          (z ^ T - 1) := by
    linear_combination hslope
  rw [hinner] at hcore
  linear_combination -hcore +
    ((q : ℝ) * (z - 1)) * hvar -
    ((layerRemainder m T r : ℝ) - (m : ℝ)) * (z - 1) * hbR

end DegreeSix.GeneralTensor

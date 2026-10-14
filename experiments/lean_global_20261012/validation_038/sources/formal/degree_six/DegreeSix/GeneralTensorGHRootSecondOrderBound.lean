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

/-- Bernoulli supplies the lower bound omitted from the one-sided
quadratic estimate. -/
theorem gh_root_power_remainder_bounds (z : ℝ) (j : ℕ)
    (hz1 : 1 ≤ z) (hz2 : z ≤ 2) :
    0 ≤ z ^ j - 1 - (j : ℝ) * (z - 1) ∧
      z ^ j - 1 - (j : ℝ) * (z - 1) ≤
        (j : ℝ) ^ 2 * (2 : ℝ) ^ j * (z - 1) ^ 2 := by
  constructor
  · have h := one_add_mul_sub_le_pow (by linarith : (-1 : ℝ) ≤ z) j
    linarith
  · linarith [gh_root_power_quadratic_bound z j hz1 hz2]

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
    calc
      _ = (T : ℝ) ^ 2 * (r : ℝ) * ((m : ℝ) - (r : ℝ)) -
          (layerRemainder m T r : ℝ) *
            ((m : ℝ) - (layerRemainder m T r : ℝ)) := hv
      _ = _ := by rw [Nat.cast_sub hrm.le]; ring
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
      _ = _ := by rw [← hgeom]; field_simp [hqne]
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

/-- Reciprocal-scale error for every true positive finite GH root. -/
theorem finite_gh_root_scaled_error_bound {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2*m*T ≤ q) (z : ℝ) (hz : 1 < z)
    (hroot : ghStationarity T (finiteGHK m T r q) (m-r) r
      (finiteGHA m T r q) (finiteGHB m T r q) z = 0)
    (hvalue : finiteGHScalar m T r q z = relaxedMinimum m T q r) :
    |(q : ℝ) * (z - 1) - scalarRootSlope m T r| ≤
      3 * (m : ℝ) * (T : ℝ) ^ 3 * (2 : ℝ) ^ T / (q : ℝ) := by
  let M : ℝ := m
  let TT : ℝ := T
  let Q : ℝ := q
  let RR : ℝ := r
  let LL : ℝ := (m-r : ℕ)
  let HH : ℝ := layerRemainder m T r
  let K : ℝ := layerIndex m T r
  let B0 : ℝ := (r * (T - layerIndex m T r) : ℕ)
  let B : ℝ := finiteGHB m T r q
  let V : ℝ := scalarVarianceNumerator m T r
  let P : ℝ := (2 : ℝ) ^ T
  let C : ℝ := TT * RR * LL
  let d : ℝ := z - 1
  let W : ℝ := z ^ T - 1
  let E : ℝ := W - TT * d
  let tail : ℝ := TT - K - 1
  have hqposN : 0 < q := lt_of_lt_of_le
    (Nat.mul_pos (Nat.mul_pos (by omega : 0 < 2) (by omega : 0 < m))
      (by omega : 0 < T)) hq
  have hq1 : 1 ≤ q := by omega
  have hQpos : 0 < Q := by dsimp [Q]; exact_mod_cast hqposN
  have hQge : 1 ≤ Q := by dsimp [Q]; exact_mod_cast hq1
  have hQne : Q ≠ 0 := ne_of_gt hQpos
  have hMpos : 0 < M := by dsimp [M]; exact_mod_cast (show 0 < m by omega)
  have hTTge : 2 ≤ TT := by dsimp [TT]; exact_mod_cast hT
  have hPge : 1 ≤ P := by dsimp [P]; exact one_le_pow₀ (by norm_num : (1 : ℝ) ≤ 2)
  have hVge : M ≤ V := by
    dsimp [M, V]
    exact_mod_cast scalar_variance_numerator_ge_m hm hT hr hrm
  have hVpos : 0 < V := lt_of_lt_of_le hMpos hVge
  have hupper := finite_gh_root_lt_one_add_inv hm hT hq1 hr hrm
    z hz hroot hvalue
  have hzin : z ≤ 2 := by
    have hfrac : 1 / Q ≤ 1 := (div_le_one hQpos).mpr hQge
    dsimp [Q] at hfrac
    linarith
  have hd0 : 0 ≤ d := by dsimp [d]; linarith
  have hdle : d ≤ 1 / Q := by dsimp [d, Q]; linarith
  have hW0 : 0 ≤ W := by
    dsimp [W]
    exact sub_nonneg.mpr (one_le_pow₀ hz.le)
  have hWle : W ≤ TT * P / Q := by
    have hp := gh_root_power_difference_bound z T hz.le hzin
    calc
      W ≤ TT * P * d := by simpa only [W, TT, P, d] using hp
      _ ≤ TT * P * (1 / Q) := by gcongr
      _ = TT * P / Q := by ring
  have hEb := gh_root_power_remainder_bounds z T hz.le hzin
  have hE0 : 0 ≤ E := by simpa only [E, W, TT, d] using hEb.1
  have hEle : E ≤ TT ^ 2 * P / Q ^ 2 := by
    have hd2 : d ^ 2 ≤ (1 / Q) ^ 2 := by gcongr
    calc
      E ≤ TT ^ 2 * P * d ^ 2 := by
        simpa only [E, W, TT, P, d] using hEb.2
      _ ≤ TT ^ 2 * P * (1 / Q) ^ 2 := by gcongr
      _ = TT ^ 2 * P / Q ^ 2 := by ring
  have hk : layerIndex m T r < T := layer_index_lt
    (by omega : 0 < m) (by omega : 0 < T) hrm
  have htail0 : 0 ≤ tail := by
    dsimp [tail, TT, K]
    have hkc : (layerIndex m T r : ℝ) + 1 ≤ (T : ℝ) := by
      exact_mod_cast (Nat.succ_le_of_lt hk)
    linarith
  have htaille : tail ≤ TT := by
    dsimp [tail, TT, K]
    have hkn : (0 : ℝ) ≤ (layerIndex m T r : ℝ) := Nat.cast_nonneg _
    linarith
  have hB0nat : r * (T - layerIndex m T r) ≤ m * T :=
    Nat.mul_le_mul hrm.le (Nat.sub_le T _)
  have hB0le : B0 ≤ M * TT := by
    dsimp [B0, M, TT]
    exact_mod_cast hB0nat
  have hBnat : finiteGHB m T r q ≤ m*q + m*T := by
    rw [finite_gh_upper_mass_stabilizes hm hT hr hrm hq]
    exact Nat.add_le_add
      (Nat.mul_le_mul_right q (Nat.le_of_lt
        (layer_remainder_lt (T := T) (r := r) (by omega : 0 < m))))
      hB0nat
  have hBbase : B ≤ M * (Q + TT) := by
    have hbR : (finiteGHB m T r q : ℝ) ≤ ((m*q + m*T : ℕ) : ℝ) := by
      exact_mod_cast hBnat
    dsimp [B, M, Q, TT]
    push_cast at hbR
    nlinarith [hbR]
  have hqt : Q + TT ≤ Q * (TT + 1) := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hQge) (by positivity : 0 ≤ TT)]
  have hBcap : B ≤ M * Q * (TT + 1) := by
    nlinarith [mul_le_mul_of_nonneg_left hqt hMpos.le]
  have hHlt : HH < M := by
    dsimp [HH, M]
    exact_mod_cast layer_remainder_lt (T := T) (r := r)
      (by omega : 0 < m)
  have hMH0 : 0 ≤ M - HH := by linarith
  have hMHle : M - HH ≤ M := by
    have hh0 : 0 ≤ HH := by dsimp [HH]; positivity
    linarith
  have hC0 : 0 ≤ C := by dsimp [C, TT, RR, LL]; positivity
  have hCle : C ≤ M ^ 2 * TT := by
    have hRle : RR ≤ M := by dsimp [RR, M]; exact_mod_cast hrm.le
    have hLle : LL ≤ M := by
      dsimp [LL, M]
      exact_mod_cast Nat.sub_le m r
    dsimp [C]
    calc
      TT * RR * LL ≤ TT * M * M := by gcongr
      _ = M ^ 2 * TT := by ring
  let U1 : ℝ := C * Q * E
  let U2 : ℝ := (M - HH) * B0 * d
  let U3 : ℝ := RR * tail * B * d * W
  have hU10 : 0 ≤ U1 := by dsimp [U1]; positivity
  have hU20 : 0 ≤ U2 := by dsimp [U2, B0]; positivity
  have hU30 : 0 ≤ U3 := by dsimp [U3, RR, B]; positivity
  have hU1le : U1 ≤ M ^ 2 * TT ^ 3 * P / Q := by
    dsimp [U1]
    calc
      C * Q * E ≤ (M ^ 2 * TT) * Q * (TT ^ 2 * P / Q ^ 2) := by
        gcongr
      _ = M ^ 2 * TT ^ 3 * P / Q := by field_simp [hQne]
  have hU2le : U2 ≤ M ^ 2 * TT / Q := by
    dsimp [U2]
    calc
      (M - HH) * B0 * d ≤ M * (M * TT) * (1 / Q) := by gcongr
      _ = M ^ 2 * TT / Q := by ring
  have hU3le : U3 ≤ M ^ 2 * TT ^ 2 * (TT + 1) * P / Q := by
    have hRle : RR ≤ M := by dsimp [RR, M]; exact_mod_cast hrm.le
    dsimp [U3]
    calc
      RR * tail * B * d * W ≤
          M * TT * (M * Q * (TT + 1)) * (1 / Q) * (TT * P / Q) := by
        gcongr
      _ = M ^ 2 * TT ^ 2 * (TT + 1) * P / Q := by
        field_simp [hQne]
  have hcoeff : M ^ 2 * TT ^ 3 * P + M ^ 2 * TT +
      M ^ 2 * TT ^ 2 * (TT + 1) * P ≤ 3 * M ^ 2 * TT ^ 3 * P := by
    have hTT1 : 1 ≤ TT - 1 := by linarith
    have hTTsq : TT ≤ TT ^ 2 := by nlinarith
    have haux : TT ≤ TT ^ 2 * (TT - 1) * P := by
      calc
        TT ≤ TT ^ 2 := hTTsq
        _ = TT ^ 2 * 1 * 1 := by ring
        _ ≤ TT ^ 2 * (TT - 1) * P := by gcongr
    nlinarith [mul_le_mul_of_nonneg_left haux (sq_nonneg M)]
  have hA := finite_gh_root_linear_identity hm hT hr hrm hq z hroot
  have hA' : V * Q * d - C = -U1 + U2 - U3 := by
    convert hA using 1
    all_goals dsimp [V, Q, d, C, U1, U2, U3, M, TT, RR, LL, HH, K,
      B0, B, E, W, tail]
    all_goals ring
  have habs : |V * Q * d - C| ≤ U1 + U2 + U3 := by
    rw [hA']
    have ha : |-U1 + U2 - U3| ≤ |-U1 + U2| + U3 := by
      simpa only [sub_eq_add_neg, abs_neg, abs_of_nonneg hU30] using
        (abs_add_le (-U1 + U2) (-U3))
    have hb := abs_add_le (-U1) U2
    rw [abs_neg, abs_of_nonneg hU10, abs_of_nonneg hU20] at hb
    linarith
  have hsum : U1 + U2 + U3 ≤ 3 * M ^ 2 * TT ^ 3 * P / Q := by
    calc
      U1 + U2 + U3 ≤ M ^ 2 * TT ^ 3 * P / Q +
          M ^ 2 * TT / Q +
          M ^ 2 * TT ^ 2 * (TT + 1) * P / Q := by
        linarith [hU1le, hU2le, hU3le]
      _ = (M ^ 2 * TT ^ 3 * P + M ^ 2 * TT +
          M ^ 2 * TT ^ 2 * (TT + 1) * P) / Q := by ring
      _ ≤ 3 * M ^ 2 * TT ^ 3 * P / Q := by gcongr
  have hratio : Q * d - C / V = (V * Q * d - C) / V := by
    field_simp [ne_of_gt hVpos]
  have hquotient : C / V = scalarRootSlope m T r := by
    change ((T : ℝ) * (r : ℝ) * ((m-r : ℕ) : ℝ)) /
      (scalarVarianceNumerator m T r : ℝ) = scalarRootSlope m T r
    have hmne : (m : ℝ) ≠ 0 := by
      exact_mod_cast (ne_of_gt (show 0 < m by omega))
    have hVne : (scalarVarianceNumerator m T r : ℝ) ≠ 0 := by
      exact_mod_cast (ne_of_gt (scalar_variance_numerator_pos
        (by omega : 0 < m) hT hr hrm))
    unfold scalarRootSlope scalarFirstDerivative scalarVariance
    field_simp [hmne, hVne]
  rw [← hquotient]
  change |Q * d - C / V| ≤ 3 * M * TT ^ 3 * P / Q
  rw [hratio, abs_div, abs_of_pos hVpos]
  calc
    |V * Q * d - C| / V ≤ (3 * M ^ 2 * TT ^ 3 * P / Q) / V := by
      gcongr; linarith [habs, hsum]
    _ ≤ (3 * M ^ 2 * TT ^ 3 * P / Q) / M := by gcongr
    _ = 3 * M * TT ^ 3 * P / Q := by field_simp [ne_of_gt hMpos]

/-- Quantitative root rate for the explicitly constructed GH root. -/
theorem finite_gh_positive_root_scaled_error_bound {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2*m*T ≤ q) :
    |(q : ℝ) * (finiteGHPositiveRoot hm hT hr hrm q - 1) -
        scalarRootSlope m T r| ≤
      3 * (m : ℝ) * (T : ℝ) ^ 3 * (2 : ℝ) ^ T / (q : ℝ) := by
  have hqpos : 0 < q := lt_of_lt_of_le
    (Nat.mul_pos (Nat.mul_pos (by omega : 0 < 2) (by omega : 0 < m))
      (by omega : 0 < T)) hq
  have hs := finite_gh_positive_root_spec hm hT hr hrm
    (show 1 ≤ q by omega)
  exact finite_gh_root_scaled_error_bound hm hT hr hrm hq
    (finiteGHPositiveRoot hm hT hr hrm q) hs.1 hs.2.1 hs.2.2

end DegreeSix.GeneralTensor

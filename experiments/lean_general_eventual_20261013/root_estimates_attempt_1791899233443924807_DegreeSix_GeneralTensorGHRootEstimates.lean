import DegreeSix.GeneralTensorGHMinimizers
import DegreeSix.GeneralTensorGHBounds

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor

/-- The two coordinate stationarity identities obtained directly from GH.4.
They remain valid at the empty upper layer and at the endpoint indices. -/
private theorem gh_root_coordinate_identities
    (T k l r a b : ℕ) (z : ℝ) (hl : 0 < l) (hr : 0 < r)
    (hz : 0 < z)
    (hroot : ghStationarity T k l r a b z = 0) :
    let L : ℝ := ((T : ℝ) - (k : ℝ)) * (a : ℝ) +
      ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ) * z
    let H : ℝ := (k : ℝ) * (a : ℝ) + ((k : ℝ) + 1) * (b : ℝ) * z
    let R : ℝ := ((a : ℝ) * z ^ k + (b : ℝ) * z ^ (k + 1)) /
      ((l : ℝ) + (r : ℝ) * z ^ T)
    (T : ℝ) * (l : ℝ) * R = z ^ k * L ∧
      (T : ℝ) * (r : ℝ) * z ^ T * R = z ^ k * H := by
  dsimp
  have hl0 : (0 : ℝ) < (l : ℝ) := by exact_mod_cast hl
  have hr0 : (0 : ℝ) < (r : ℝ) := by exact_mod_cast hr
  have hD : (0 : ℝ) < (l : ℝ) + (r : ℝ) * z ^ T := by positivity
  have hpow : z ^ (k + 1) = z ^ k * z := pow_succ z k
  have hs : (l : ℝ) * ((k : ℝ) * (a : ℝ) +
      ((k : ℝ) + 1) * (b : ℝ) * z) =
      (r : ℝ) * z ^ T *
        (((T : ℝ) - (k : ℝ)) * (a : ℝ) +
          ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ) * z) := by
    simpa only [ghStationarity, sub_eq_zero] using hroot
  constructor
  · rw [hpow]
    field_simp [ne_of_gt hD]
    nlinarith [congrArg (fun v : ℝ => z ^ k * v) hs]
  · rw [hpow]
    field_simp [ne_of_gt hD]
    nlinarith [congrArg (fun v : ℝ => z ^ k * v) hs]

/-- Exact incidence identities in the two complementary row groups. -/
theorem finite_gh_incidence_sums {m T r q : ℕ}
    (hm : 0 < m) (hq : 0 < q) (hrm : r < m) :
    let k := finiteGHK m T r q
    let a := finiteGHA m T r q
    let b := finiteGHB m T r q
    (((T : ℝ) - (k : ℝ)) * (a : ℝ) +
      ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ)) =
        (T : ℝ) * ((m - r : ℕ) : ℝ) * (q : ℝ) ∧
    ((k : ℝ) * (a : ℝ) + ((k : ℝ) + 1) * (b : ℝ)) =
        (T : ℝ) * (r : ℝ) * ((q : ℝ) + 1) := by
  dsimp
  have hab : (finiteGHA m T r q : ℝ) + (finiteGHB m T r q : ℝ) =
      (m : ℝ) * (q : ℝ) + (r : ℝ) := by
    have h := finite_gh_mass_sum (T := T) (r := r) hm hq
    unfold finiteGHN at h
    exact_mod_cast h
  have hinc : (finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) +
      ((finiteGHK m T r q : ℝ) + 1) * (finiteGHB m T r q : ℝ) =
        (T : ℝ) * (r : ℝ) * ((q : ℝ) + 1) := by
    have h := finite_gh_high_incidence (T := T) (r := r) hm hq
    unfold finiteGHH at h
    have h' : (finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) +
      ((finiteGHK m T r q : ℝ) + 1) * (finiteGHB m T r q : ℝ) =
        (T : ℝ) * ((r : ℝ) * ((q : ℝ) + 1)) := by exact_mod_cast h
    simpa only [mul_assoc] using h'
  constructor
  · rw [Nat.cast_sub hrm.le]
    linear_combination (T : ℝ) * hab - hinc
  · exact hinc

/-- The positive GH root stays within one reciprocal margin of one.
The proof uses the low row equation when `k>0` and the high row equation
when `k=0`; both cases include `b=0`. -/
theorem finite_gh_root_lt_one_add_inv {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) (z : ℝ) (hz : 1 < z)
    (hroot : ghStationarity T (finiteGHK m T r q)
      (m - r) r (finiteGHA m T r q) (finiteGHB m T r q) z = 0)
    (hvalue : finiteGHScalar m T r q z = relaxedMinimum m T q r) :
    z < 1 + 1 / (q : ℝ) := by
  let k := finiteGHK m T r q
  let a := finiteGHA m T r q
  let b := finiteGHB m T r q
  let l := m - r
  let R := finiteGHScalar m T r q z
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hq0 : 0 < q := by omega
  have hl : 0 < l := by dsimp [l]; omega
  have hk : k < T := finite_gh_k_lt hT0 hm0 hrm hq0
  have hz0 : 0 < z := by linarith
  have hqR : (q : ℝ) < R := by
    change (q : ℝ) < finiteGHScalar m T r q z
    rw [hvalue]
    exact finite_gh_relaxed_minimum_gt_q hm hT hq hr hrm
  have hRq : R < (q : ℝ) + 1 := by
    change finiteGHScalar m T r q z < (q : ℝ) + 1
    rw [hvalue]
    exact finite_gh_relaxed_minimum_lt_q_succ hm hT hq hr hrm
  have hinc := finite_gh_incidence_sums (T := T) (r := r) hm0 hq0 hrm
  have hcoord := gh_root_coordinate_identities T k l r a b z hl hr hz0 hroot
  change (((T : ℝ) - (k : ℝ)) * (a : ℝ) +
      ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ)) =
      (T : ℝ) * (l : ℝ) * (q : ℝ) ∧
    ((k : ℝ) * (a : ℝ) + ((k : ℝ) + 1) * (b : ℝ)) =
      (T : ℝ) * (r : ℝ) * ((q : ℝ) + 1) at hinc
  change (T : ℝ) * (l : ℝ) * R = z ^ k *
      (((T : ℝ) - (k : ℝ)) * (a : ℝ) +
        ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ) * z) ∧
    (T : ℝ) * (r : ℝ) * z ^ T * R = z ^ k *
      ((k : ℝ) * (a : ℝ) + ((k : ℝ) + 1) * (b : ℝ) * z) at hcoord
  have hqreal : (0 : ℝ) < (q : ℝ) := by exact_mod_cast hq0
  have hTr : (0 : ℝ) < (T : ℝ) * (r : ℝ) := by positivity
  have hTl : (0 : ℝ) < (T : ℝ) * (l : ℝ) := by positivity
  have hqz : (q : ℝ) * z < (q : ℝ) + 1 := by
    by_cases hk0 : k = 0
    · have hb : (b : ℝ) = (T : ℝ) * (r : ℝ) * ((q : ℝ) + 1) := by
        simpa [hk0] using hinc.2
      have hzT : z ^ T = z ^ (T - 1) * z := by
        have he : T - 1 + 1 = T := by omega
        calc
          z ^ T = z ^ (T - 1 + 1) := by rw [he]
          _ = z ^ (T - 1) * z := pow_succ z (T - 1)
      have hhigh : z ^ (T - 1) * R = (q : ℝ) + 1 := by
        have he : ((T : ℝ) * (r : ℝ) * z) * (z ^ (T - 1) * R) =
            ((T : ℝ) * (r : ℝ) * z) * ((q : ℝ) + 1) := by
          calc
            _ = (T : ℝ) * (r : ℝ) * z ^ T * R := by rw [hzT]; ring
            _ = (b : ℝ) * z := by simpa [hk0] using hcoord.2
            _ = _ := by rw [hb]; ring
        exact mul_left_cancel₀ (ne_of_gt (mul_pos hTr hz0)) he
      have hpow : z ≤ z ^ (T - 1) :=
        le_self_pow₀ hz.le (by omega : T - 1 ≠ 0)
      have hpos : 0 < z ^ (T - 1) := pow_pos hz0 _
      nlinarith [mul_pos (sub_pos.mpr hqR) hpos]
    · have hkpos : 0 < k := Nat.pos_of_ne_zero hk0
      have hcoeff : 0 ≤ (T : ℝ) - (k : ℝ) - 1 := by
        have hle : (k : ℝ) + 1 ≤ (T : ℝ) := by
          exact_mod_cast (Nat.succ_le_of_lt hk)
        linarith
      have hLle : (T : ℝ) * (l : ℝ) * (q : ℝ) ≤
          ((T : ℝ) - (k : ℝ)) * (a : ℝ) +
            ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ) * z := by
        rw [← hinc.1]
        nlinarith [mul_nonneg hcoeff (Nat.cast_nonneg b),
          mul_nonneg (sub_nonneg.mpr hz.le) (Nat.cast_nonneg b)]
      have hpow0 : 0 ≤ z ^ k := pow_nonneg hz0.le _
      have hRpow : (q : ℝ) * z ^ k ≤ R := by
        have hprod : ((T : ℝ) * (l : ℝ)) * ((q : ℝ) * z ^ k) ≤
            ((T : ℝ) * (l : ℝ)) * R := by
          nlinarith [mul_le_mul_of_nonneg_left hLle hpow0, hcoord.1]
        by_contra h
        have hbad : 0 < ((T : ℝ) * (l : ℝ)) *
            ((q : ℝ) * z ^ k - R) :=
          mul_pos hTl (sub_pos.mpr (lt_of_not_ge h))
        nlinarith
      have hzpow : z ≤ z ^ k := le_self_pow₀ hz.le hkpos.ne'
      nlinarith [mul_le_mul_of_nonneg_left hzpow hqreal.le]
  have hqne : (q : ℝ) ≠ 0 := ne_of_gt hqreal
  have hfrac : 1 + 1 / (q : ℝ) = ((q : ℝ) + 1) / (q : ℝ) := by
    field_simp
  rw [hfrac]
  exact (lt_div_iff₀ hqreal).2 (by nlinarith [hqz])

/-- A uniform geometric estimate on the interval `[1,2]`. -/
private theorem gh_power_difference_bound (z : ℝ) (n : ℕ)
    (hz1 : 1 ≤ z) (hz2 : z ≤ 2) :
    z ^ n - 1 ≤ (n : ℝ) * (2 : ℝ) ^ n * (z - 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hd : 0 ≤ z - 1 := by linarith
    have hpow : 1 ≤ z ^ n := one_le_pow₀ hz1
    have hp2 : 1 ≤ (2 : ℝ) ^ n := one_le_pow₀ (by norm_num)
    have hm : z * (z ^ n - 1) ≤ 2 * (z ^ n - 1) := by
      nlinarith [mul_nonneg (sub_nonneg.mpr hz2)
        (sub_nonneg.mpr hpow)]
    have hi : 2 * (z ^ n - 1) ≤
        2 * ((n : ℝ) * (2 : ℝ) ^ n * (z - 1)) := by nlinarith [ih]
    rw [pow_succ, pow_succ, Nat.cast_succ]
    nlinarith [mul_nonneg (sub_nonneg.mpr hp2) hd]

/-- The algebraic gap behind the positive GH root. Its assumptions are the
two exact incidence sums, encoded in the shifted root equation. -/
private theorem gh_root_gap_algebra (TT L H Q W D LB HB : ℝ)
    (hTT : 0 < TT) (hL : 0 < L) (hH : 0 < H) (hQ : 0 < Q)
    (hW : 1 ≤ W) (hD : 0 ≤ D) (hLB : 0 ≤ LB)
    (hLBle : LB ≤ TT * L * Q) (hHB : 0 ≤ HB)
    (hroot : L * (TT * H * (Q + 1) + HB * D) =
      H * W * (TT * L * Q + LB * D)) :
    1 ≤ Q * ((W - 1) + W * D) := by
  have hC : 0 < TT * L * H := by positivity
  have hR : 0 ≤ H * W := by positivity
  have hsep : TT * L * H ≤
      H * ((W - 1) * (TT * L * Q) + W * LB * D) := by
    nlinarith [mul_nonneg hL.le (mul_nonneg hHB hD)]
  have hterm : H * W * LB * D ≤ H * W * (TT * L * Q) * D := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hLBle)
      (mul_nonneg hR hD)]
  have hprod : TT * L * H ≤
      (TT * L * H) * (Q * ((W - 1) + W * D)) := by
    nlinarith [hsep, hterm]
  by_contra h
  have hbad : 0 < (TT * L * H) *
      (1 - Q * ((W - 1) + W * D)) :=
    mul_pos hC (sub_pos.mpr (lt_of_not_ge h))
  nlinarith

/-- GH.4, together with exact finite-q incidence, quantitatively separates
every positive root from the balanced point before any power estimate. -/
theorem finite_gh_root_gap {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) (z : ℝ) (hz : 1 < z)
    (hroot : ghStationarity T (finiteGHK m T r q)
      (m - r) r (finiteGHA m T r q) (finiteGHB m T r q) z = 0) :
    1 ≤ (q : ℝ) * ((z ^ T - 1) + z ^ T * (z - 1)) := by
  let k := finiteGHK m T r q
  let a := finiteGHA m T r q
  let b := finiteGHB m T r q
  let l := m - r
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hq0 : 0 < q := by omega
  have hl : 0 < l := by dsimp [l]; omega
  have hk : k < T := finite_gh_k_lt hT0 hm0 hrm hq0
  have hinc := finite_gh_incidence_sums (T := T) (r := r) hm0 hq0 hrm
  change (((T : ℝ) - (k : ℝ)) * (a : ℝ) +
      ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ)) =
      (T : ℝ) * (l : ℝ) * (q : ℝ) ∧
    ((k : ℝ) * (a : ℝ) + ((k : ℝ) + 1) * (b : ℝ)) =
      (T : ℝ) * (r : ℝ) * ((q : ℝ) + 1) at hinc
  have hs : (l : ℝ) * ((k : ℝ) * (a : ℝ) +
      ((k : ℝ) + 1) * (b : ℝ) * z) =
      (r : ℝ) * z ^ T *
        (((T : ℝ) - (k : ℝ)) * (a : ℝ) +
          ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ) * z) := by
    simpa only [ghStationarity, sub_eq_zero] using hroot
  have hshift : (l : ℝ) *
      ((T : ℝ) * (r : ℝ) * ((q : ℝ) + 1) +
        ((k : ℝ) + 1) * (b : ℝ) * (z - 1)) =
      (r : ℝ) * z ^ T *
        ((T : ℝ) * (l : ℝ) * (q : ℝ) +
          ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ) * (z - 1)) := by
    nlinarith [congrArg (fun v : ℝ => (l : ℝ) * v) hinc.2,
      congrArg (fun v : ℝ => (r : ℝ) * z ^ T * v) hinc.1]
  have hkc : (k : ℝ) + 1 ≤ (T : ℝ) := by
    exact_mod_cast (Nat.succ_le_of_lt hk)
  have hbase : 0 ≤ (T : ℝ) - (k : ℝ) := by linarith
  have htail : 0 ≤ (T : ℝ) - (k : ℝ) - 1 := by linarith
  have hLB : 0 ≤ ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ) := by positivity
  have hLBle : ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ) ≤
      (T : ℝ) * (l : ℝ) * (q : ℝ) := by
    nlinarith [mul_nonneg hbase (Nat.cast_nonneg a), hinc.1]
  have hD : 0 ≤ z - 1 := by linarith
  have hW : 1 ≤ z ^ T := one_le_pow₀ hz.le
  have hTT : (0 : ℝ) < (T : ℝ) := by exact_mod_cast hT0
  have hL : (0 : ℝ) < (l : ℝ) := by exact_mod_cast hl
  have hH : (0 : ℝ) < (r : ℝ) := by exact_mod_cast hr
  have hQ : (0 : ℝ) < (q : ℝ) := by exact_mod_cast hq0
  exact gh_root_gap_algebra (T : ℝ) (l : ℝ) (r : ℝ) (q : ℝ)
    (z ^ T) (z - 1)
    (((T : ℝ) - (k : ℝ) - 1) * (b : ℝ))
    (((k : ℝ) + 1) * (b : ℝ))
    hTT hL hH hQ hW hD hLB hLBle (by positivity) hshift

/-- Explicit reciprocal-scale lower separation of the GH root. -/
theorem finite_gh_root_inv_q_lower {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) (z : ℝ) (hz : 1 < z)
    (hroot : ghStationarity T (finiteGHK m T r q)
      (m - r) r (finiteGHA m T r q) (finiteGHB m T r q) z = 0)
    (hvalue : finiteGHScalar m T r q z = relaxedMinimum m T q r) :
    1 / (((T : ℝ) + 1) * (2 : ℝ) ^ T) ≤ (q : ℝ) * (z - 1) := by
  have hupper := finite_gh_root_lt_one_add_inv hm hT hq hr hrm z hz hroot hvalue
  have hqreal : (1 : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq
  have hqpos : (0 : ℝ) < (q : ℝ) := by linarith
  have hzin : z ≤ 2 := by
    have hinv : 1 / (q : ℝ) ≤ 1 := (div_le_iff₀ hqpos).2 (by nlinarith)
    linarith
  have hgeom := gh_power_difference_bound z T hz.le hzin
  have hpow : z ^ T ≤ (2 : ℝ) ^ T := by gcongr
  have hdelta : 0 ≤ z - 1 := by linarith
  have hgap := finite_gh_root_gap hm hT hq hr hrm z hz hroot
  have hterm : z ^ T * (z - 1) ≤ (2 : ℝ) ^ T * (z - 1) :=
    mul_le_mul_of_nonneg_right hpow hdelta
  have hbound : 1 ≤ (q : ℝ) * (((T : ℝ) + 1) * (2 : ℝ) ^ T) * (z - 1) := by
    nlinarith [mul_le_mul_of_nonneg_left
      (add_le_add hgeom hterm) hqpos.le]
  have hC : 0 < ((T : ℝ) + 1) * (2 : ℝ) ^ T := by positivity
  apply (div_le_iff₀ hC).2
  nlinarith [hbound]

/-- A deliberately coarse quadratic remainder for powers on `[1,2]`.
The `n² 2^n` constant avoids any analytic derivative assumptions. -/
private theorem gh_power_quadratic_bound (z : ℝ) (n : ℕ)
    (hz1 : 1 ≤ z) (hz2 : z ≤ 2) :
    z ^ n ≤ 1 + (n : ℝ) * (z - 1) +
      (n : ℝ) ^ 2 * (2 : ℝ) ^ n * (z - 1) ^ 2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    let d : ℝ := z - 1
    let C : ℝ := (n : ℝ) ^ 2 * (2 : ℝ) ^ n
    have hd : 0 ≤ d := by dsimp [d]; linarith
    have hd1 : d ≤ 1 := by dsimp [d]; linarith
    have hC : 0 ≤ C := by dsimp [C]; positivity
    have hn : 0 ≤ (n : ℝ) := Nat.cast_nonneg _
    have hp : 1 ≤ (2 : ℝ) ^ n := one_le_pow₀ (by norm_num)
    have hbern : 0 ≤ z ^ n - 1 - (n : ℝ) * d := by
      have h := one_add_mul_sub_le_pow (by linarith : (-1 : ℝ) ≤ z) n
      dsimp [d]
      linarith
    have hrem : z ^ n - 1 - (n : ℝ) * d ≤ C * d ^ 2 := by
      dsimp [C, d]
      linarith [ih]
    have hcoeff : 2 * C + (n : ℝ) ≤
        ((n : ℝ) + 1) ^ 2 * (2 : ℝ) ^ (n + 1) := by
      have haux : 0 ≤ (4 * (n : ℝ) + 2) * ((2 : ℝ) ^ n - 1) := by
        positivity
      have hstep : (n : ℝ) ≤ (4 * (n : ℝ) + 2) * (2 : ℝ) ^ n := by
        nlinarith [haux]
      calc
        2 * C + (n : ℝ) ≤
            2 * C + (4 * (n : ℝ) + 2) * (2 : ℝ) ^ n := by linarith
        _ = ((n : ℝ) + 1) ^ 2 * (2 : ℝ) ^ (n + 1) := by
          dsimp [C]
          rw [pow_succ]
          ring
    have hscale : z * (z ^ n - 1 - (n : ℝ) * d) ≤
        2 * C * d ^ 2 := by
      have hmul := mul_le_mul_of_nonneg_left hrem (by linarith : 0 ≤ z)
      have htwo : z * (z ^ n - 1 - (n : ℝ) * d) ≤
          2 * (z ^ n - 1 - (n : ℝ) * d) := by
        nlinarith [mul_nonneg (sub_nonneg.mpr hz2) hbern]
      nlinarith
    have hlast : (2 * C + (n : ℝ)) * d ^ 2 ≤
        (((n : ℝ) + 1) ^ 2 * (2 : ℝ) ^ (n + 1)) * d ^ 2 :=
      mul_le_mul_of_nonneg_right hcoeff (sq_nonneg d)
    have hrec : z ^ (n + 1) - 1 - ((n : ℝ) + 1) * d =
        z * (z ^ n - 1 - (n : ℝ) * d) + (n : ℝ) * d ^ 2 := by
      rw [pow_succ]
      dsimp [d]
      ring
    rw [Nat.cast_succ]
    dsimp [d] at *
    nlinarith [hscale, hlast, hrec]

/-- The finite GH numerator has a uniform second-order remainder.
No stationarity is used here, only the exact masses and incidence count. -/
theorem finite_gh_numerator_quadratic_bound {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) (z : ℝ)
    (hz1 : 1 ≤ z) (hz2 : z ≤ 2) :
    (finiteGHA m T r q : ℝ) * z ^ (finiteGHK m T r q) +
      (finiteGHB m T r q : ℝ) * z ^ (finiteGHK m T r q + 1) ≤
      ((m * q + r : ℕ) : ℝ) +
      ((T * r * (q + 1) : ℕ) : ℝ) * (z - 1) +
      ((m * q + r : ℕ) : ℝ) *
        ((T : ℝ) ^ 2 * (2 : ℝ) ^ T) * (z - 1) ^ 2 := by
  let k := finiteGHK m T r q
  let a := finiteGHA m T r q
  let b := finiteGHB m T r q
  let C : ℝ := (T : ℝ) ^ 2 * (2 : ℝ) ^ T
  have hm0 : 0 < m := by omega
  have hq0 : 0 < q := by omega
  have hk : k < T := finite_gh_k_lt (by omega) hm0 hrm hq0
  have hkT : k ≤ T := hk.le
  have hk1T : k + 1 ≤ T := Nat.succ_le_of_lt hk
  have hCk : (k : ℝ) ^ 2 * (2 : ℝ) ^ k ≤ C := by
    dsimp [C]
    gcongr <;> norm_num <;> omega
  have hCk1 : ((k + 1 : ℕ) : ℝ) ^ 2 * (2 : ℝ) ^ (k + 1) ≤ C := by
    dsimp [C]
    gcongr <;> norm_num <;> omega
  have hd2 : 0 ≤ (z - 1) ^ 2 := sq_nonneg _
  have hpk : z ^ k ≤ 1 + (k : ℝ) * (z - 1) + C * (z - 1) ^ 2 := by
    have h := gh_power_quadratic_bound z k hz1 hz2
    nlinarith [mul_le_mul_of_nonneg_right hCk hd2]
  have hpk1 : z ^ (k + 1) ≤
      1 + ((k + 1 : ℕ) : ℝ) * (z - 1) + C * (z - 1) ^ 2 := by
    have h := gh_power_quadratic_bound z (k + 1) hz1 hz2
    nlinarith [mul_le_mul_of_nonneg_right hCk1 hd2]
  have hmass : a + b = m * q + r := by
    simpa only [a, b, finiteGHN] using
      finite_gh_mass_sum (T := T) (r := r) hm0 hq0
  have hinc : k * a + (k + 1) * b = T * r * (q + 1) := by
    simpa only [k, a, b, finiteGHH, mul_assoc] using
      finite_gh_high_incidence (T := T) (r := r) hm0 hq0
  have hmassR : (a : ℝ) + (b : ℝ) = ((m * q + r : ℕ) : ℝ) := by
    exact_mod_cast hmass
  have hincR : (k : ℝ) * (a : ℝ) + ((k + 1 : ℕ) : ℝ) * (b : ℝ) =
      ((T * r * (q + 1) : ℕ) : ℝ) := by exact_mod_cast hinc
  change (a : ℝ) * z ^ k + (b : ℝ) * z ^ (k + 1) ≤ _
  calc
    _ ≤ (a : ℝ) * (1 + (k : ℝ) * (z - 1) + C * (z - 1) ^ 2) +
        (b : ℝ) * (1 + ((k + 1 : ℕ) : ℝ) * (z - 1) +
          C * (z - 1) ^ 2) := by
      exact add_le_add (mul_le_mul_of_nonneg_left hpk (Nat.cast_nonneg a))
        (mul_le_mul_of_nonneg_left hpk1 (Nat.cast_nonneg b))
    _ = ((m * q + r : ℕ) : ℝ) +
        ((T * r * (q + 1) : ℕ) : ℝ) * (z - 1) +
        ((m * q + r : ℕ) : ℝ) * C * (z - 1) ^ 2 := by
      rw [← hmassR, ← hincR]
      ring

/-- A quotient estimate using the cancellation of first-order terms.
The parameters represent the total mass, high count, horizon and margin. -/
private theorem gh_quotient_mean_upper
    (M R TT Q N Num Den C d : ℝ)
    (hM : 0 < M) (hR : 0 ≤ R) (hRM : R ≤ M)
    (hTT : 0 ≤ TT) (hQ : 1 ≤ Q) (hC : 0 ≤ C)
    (hd : 0 ≤ d) (hdQ : Q * d ≤ 1)
    (hN : N = M * Q + R)
    (hNum : Num ≤ N + TT * (R * (Q + 1)) * d + N * C * d ^ 2)
    (hDen : M + R * TT * d ≤ Den) :
    Num / Den ≤ Q + R / M + (TT + 2 * C) / Q := by
  have hQpos : 0 < Q := by linarith
  have hNpos : 0 ≤ N := by rw [hN]; positivity
  have hDenPos : 0 < Den := by
    have hterm : 0 ≤ R * TT * d := by positivity
    linarith
  have hNs : N ≤ 2 * M * Q := by
    rw [hN]
    have hMQ : M ≤ M * Q := by nlinarith [mul_nonneg hM.le (sub_nonneg.mpr hQ)]
    linarith
  have hRprod : R * (M - R) ≤ M ^ 2 := by
    nlinarith [mul_nonneg hR (sub_nonneg.mpr hRM)]
  have hdiff : M * Num - N * Den ≤
      TT * R * (M - R) * d + M * N * C * d ^ 2 := by
    have hmulN := mul_le_mul_of_nonneg_left hNum hM.le
    have hmulD := mul_le_mul_of_nonneg_left hDen hNpos
    nlinarith [hmulN, hmulD]
  have hterm1 : TT * R * (M - R) * d ≤ TT * M ^ 2 / Q := by
    have hfirst : TT * R * (M - R) * d ≤ TT * M ^ 2 * d := by
      have hh := mul_le_mul_of_nonneg_left hRprod (mul_nonneg hTT hd)
      nlinarith [hh]
    have hsecond : TT * M ^ 2 * d ≤ TT * M ^ 2 / Q := by
      apply (le_div_iff₀ hQpos).2
      have hmq := mul_le_mul_of_nonneg_left hdQ
        (mul_nonneg hTT (sq_nonneg M))
      nlinarith [hmq]
    exact hfirst.trans hsecond
  have hNd : N * d ≤ 2 * M := by
    have h1 := mul_le_mul_of_nonneg_right hNs hd
    have h2 := mul_le_mul_of_nonneg_left hdQ (mul_nonneg (by norm_num : (0:ℝ) ≤ 2) hM.le)
    nlinarith [h1, h2]
  have hterm2 : M * N * C * d ^ 2 ≤ 2 * M ^ 2 * C / Q := by
    have h1 : N * d ^ 2 ≤ 2 * M * d := by
      have hh := mul_le_mul_of_nonneg_right hNd hd
      nlinarith [hh]
    have h2 : M * N * C * d ^ 2 ≤ 2 * M ^ 2 * C * d := by
      have hh := mul_le_mul_of_nonneg_left h1 (mul_nonneg hM.le hC)
      nlinarith [hh]
    have h3 : 2 * M ^ 2 * C * d ≤ 2 * M ^ 2 * C / Q := by
      apply (le_div_iff₀ hQpos).2
      have hh := mul_le_mul_of_nonneg_left hdQ
        (by positivity : 0 ≤ 2 * M ^ 2 * C)
      nlinarith [hh]
    exact h2.trans h3
  have herror : M * Num - N * Den ≤ M ^ 2 * ((TT + 2 * C) / Q) := by
    calc
      _ ≤ TT * R * (M - R) * d + M * N * C * d ^ 2 := hdiff
      _ ≤ TT * M ^ 2 / Q + 2 * M ^ 2 * C / Q :=
        add_le_add hterm1 hterm2
      _ = M ^ 2 * ((TT + 2 * C) / Q) := by ring
  have hMD : M ^ 2 ≤ M * Den := by
    have hterm : 0 ≤ R * TT * d := by positivity
    nlinarith [mul_le_mul_of_nonneg_left hDen hM.le]
  have hE : 0 ≤ (TT + 2 * C) / Q := by positivity
  have hfinal : M * Num ≤
      (N + M * ((TT + 2 * C) / Q)) * Den := by
    nlinarith [mul_le_mul_of_nonneg_right hMD hE, herror]
  have hmean : Q + R / M = N / M := by
    rw [hN]
    field_simp
  have hfinalQ : M * Num * Q ≤
      (N * Q + M * (TT + 2 * C)) * Den := by
    have hh := mul_le_mul_of_nonneg_right hfinal hQpos.le
    have hc : ((TT + 2 * C) / Q) * Q = TT + 2 * C :=
      div_mul_cancel₀ _ (ne_of_gt hQpos)
    nlinarith [hh]
  rw [hmean]
  field_simp [ne_of_gt hM, ne_of_gt hDenPos]
  nlinarith [hfinalQ]

/-- Explicit all-q upper estimate of the finite GH scalar value. The
quadratic constant is coarse but independent of the number of states. -/
theorem finite_gh_scalar_le_mean_add_error {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) (z : ℝ)
    (hz1 : 1 ≤ z) (hzupper : z ≤ 1 + 1 / (q : ℝ)) :
    finiteGHScalar m T r q z ≤
      (q : ℝ) + (r : ℝ) / (m : ℝ) +
        ((T : ℝ) + 2 * (T : ℝ) ^ 2 * (2 : ℝ) ^ T) / (q : ℝ) := by
  have hmpos : (0 : ℝ) < (m : ℝ) := by exact_mod_cast (by omega : 0 < m)
  have hqpos : (0 : ℝ) < (q : ℝ) := by exact_mod_cast (by omega : 0 < q)
  have hqone : (1 : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq
  have hrnonneg : (0 : ℝ) ≤ (r : ℝ) := Nat.cast_nonneg _
  have hrmreal : (r : ℝ) ≤ (m : ℝ) := by exact_mod_cast hrm.le
  have hz2 : z ≤ 2 := by
    have hinv : 1 / (q : ℝ) ≤ 1 := (div_le_iff₀ hqpos).2 (by nlinarith)
    linarith
  have hd : 0 ≤ z - 1 := by linarith
  have hdQ : (q : ℝ) * (z - 1) ≤ 1 := by
    have hh := mul_le_mul_of_nonneg_left hzupper hqpos.le
    have hc : (q : ℝ) * (1 / (q : ℝ)) = 1 := by field_simp
    nlinarith [hh]
  have hn : ((m * q + r : ℕ) : ℝ) = (m : ℝ) * (q : ℝ) + (r : ℝ) := by
    push_cast
    ring
  have hnum := finite_gh_numerator_quadratic_bound
    hm hT hq hr hrm z hz1 hz2
  have hbern : 1 + (T : ℝ) * (z - 1) ≤ z ^ T :=
    one_add_mul_sub_le_pow (by linarith : (-1 : ℝ) ≤ z) T
  have hden : (m : ℝ) + (r : ℝ) * (T : ℝ) * (z - 1) ≤
      ((m - r : ℕ) : ℝ) + (r : ℝ) * z ^ T := by
    rw [Nat.cast_sub hrm.le]
    nlinarith [mul_le_mul_of_nonneg_left hbern hrnonneg]
  have hQ := gh_quotient_mean_upper
    (m : ℝ) (r : ℝ) (T : ℝ) (q : ℝ) (((m * q + r : ℕ) : ℝ))
    ((finiteGHA m T r q : ℝ) * z ^ (finiteGHK m T r q) +
      (finiteGHB m T r q : ℝ) * z ^ (finiteGHK m T r q + 1))
    (((m - r : ℕ) : ℝ) + (r : ℝ) * z ^ T)
    ((T : ℝ) ^ 2 * (2 : ℝ) ^ T) (z - 1)
    hmpos hrnonneg hrmreal (by positivity) hqone (by positivity)
    hd hdQ hn (by
      convert hnum using 1 <;> push_cast <;> ring) hden
  simpa only [finiteGHScalar, mul_assoc] using hQ

/-- All quantitative GH-root estimates on the true real tensor minimum.
The final value bound has the explicit coarse constant `T + 2 T² 2^T`.
No eventual or operational GH stability assertion is inferred here. -/
theorem finite_gh_quantitative_root {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) :
    ∃ z : ℝ,
      1 < z ∧
      ghStationarity T (finiteGHK m T r q) (m - r) r
        (finiteGHA m T r q) (finiteGHB m T r q) z = 0 ∧
      relaxedMinimum m T q r = finiteGHScalar m T r q z ∧
      z < 1 + 1 / (q : ℝ) ∧
      1 / (((T : ℝ) + 1) * (2 : ℝ) ^ T) ≤ (q : ℝ) * (z - 1) ∧
      relaxedMinimum m T q r ≤
        (q : ℝ) + (r : ℝ) / (m : ℝ) +
          ((T : ℝ) + 2 * (T : ℝ) ^ 2 * (2 : ℝ) ^ T) / (q : ℝ) := by
  obtain ⟨z, A, _, _, hmin, hz, hroot, hnorm, _⟩ :=
    finite_gh_relaxed_minimum hm hT hq hr hrm
  have hroot' : ghStationarity T (finiteGHK m T r q) (m - r) r
      (finiteGHA m T r q) (finiteGHB m T r q) z = 0 := by
    simpa only [DegreeSix.GeneralPopulation.IG.lowSize] using hroot
  have hval : finiteGHScalar m T r q z = relaxedMinimum m T q r :=
    (hmin.trans hnorm).symm
  have hupper := finite_gh_root_lt_one_add_inv hm hT hq hr hrm
    z hz hroot' hval
  have hlower := finite_gh_root_inv_q_lower hm hT hq hr hrm
    z hz hroot' hval
  have hmean := finite_gh_scalar_le_mean_add_error hm hT hq hr hrm
    z hz.le hupper.le
  exact ⟨z, hz, hroot', hval.symm, hupper, hlower,
    hval.symm ▸ hmean⟩

end DegreeSix.GeneralTensor

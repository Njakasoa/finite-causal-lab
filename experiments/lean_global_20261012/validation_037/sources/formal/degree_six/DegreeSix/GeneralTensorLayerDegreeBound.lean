import DegreeSix.GeneralTensorProfileResidualBound
import DegreeSix.GeneralTensorEventualNearMinimizers
import DegreeSix.GeneralTensorGHRootEstimates
import DegreeSix.GeneralTensorFiniteLayerProfiles
import DegreeSix.GeneralTensorEventualUpper

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- The lower GH layer degree at one state, for independently chosen high
groups in each mode. -/
def finiteGHLowerDegree (m T r q : ℕ) (isHigh : Bool) : ℝ :=
  if isHigh = true then
    (finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) /
      ((T : ℝ) * (r : ℝ))
  else
    ((T : ℝ) - (finiteGHK m T r q : ℝ)) *
      (finiteGHA m T r q : ℝ) /
        ((T : ℝ) * ((m-r : ℕ) : ℝ))

/-- The upper GH layer degree at one state. -/
def finiteGHUpperDegree (m T r q : ℕ) (isHigh : Bool) : ℝ :=
  if isHigh = true then
    ((finiteGHK m T r q : ℝ) + 1) * (finiteGHB m T r q : ℝ) /
      ((T : ℝ) * (r : ℝ))
  else
    ((T : ℝ) - (finiteGHK m T r q : ℝ) - 1) *
      (finiteGHB m T r q : ℝ) /
        ((T : ℝ) * ((m-r : ℕ) : ℝ))

theorem finite_gh_degree_sum {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) (v : Bool) :
    finiteGHLowerDegree m T r q v + finiteGHUpperDegree m T r q v =
      if v = true then (q : ℝ) + 1 else (q : ℝ) := by
  have hm0 : 0 < m := by omega
  have hq0 : 0 < q := by omega
  have hinc := finite_gh_incidence_sums (T := T) (r := r) hm0 hq0 hrm
  dsimp at hinc
  have hT0 : (0 : ℝ) < T := by exact_mod_cast (show 0 < T by omega)
  have hr0 : (0 : ℝ) < r := by exact_mod_cast hr
  have hl0 : (0 : ℝ) < ((m-r : ℕ) : ℝ) := by
    exact_mod_cast (Nat.sub_pos_of_lt hrm)
  cases v <;> simp only [finiteGHLowerDegree, finiteGHUpperDegree,
    Bool.false_eq_true, ite_false, ite_true] <;>
    field_simp <;> nlinarith [hinc.1, hinc.2]

private theorem low_gh_weighted_algebra (TT K L H a b z u w : ℝ)
    (hTT : TT ≠ 0) (hL : L ≠ 0) (hD : L + H * w ≠ 0)
    (hstationary : L * (K * a + (K + 1) * b * z) =
      H * w * ((TT - K) * a + (TT - K - 1) * b * z)) :
    ((TT - K) * a / (TT * L)) * u +
      ((TT - K - 1) * b / (TT * L)) * (u * z) =
        (a * u + b * (u * z)) / (L + H * w) := by
  have hs := congrArg (fun v : ℝ => u * v) hstationary
  field_simp [hTT, hL, hD]
  nlinarith [hs]

private theorem high_gh_weighted_algebra (TT K L H a b z u w : ℝ)
    (hTT : TT ≠ 0) (hH : H ≠ 0) (hD : L + H * w ≠ 0)
    (hstationary : L * (K * a + (K + 1) * b * z) =
      H * w * ((TT - K) * a + (TT - K - 1) * b * z)) :
    (K * a / (TT * H)) * u +
      ((K + 1) * b / (TT * H)) * (u * z) =
        ((a * u + b * (u * z)) / (L + H * w)) * w := by
  have hs := congrArg (fun v : ℝ => u * v) hstationary
  field_simp [hTT, hH, hD]
  nlinarith [hs]

theorem finite_gh_weighted_degree_equation {m T r q : ℕ}
    (_hm : 2 ≤ m) (hT : 2 ≤ T) (_hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m)
    {z : ℝ} (hz : 1 < z)
    (hroot : ghStationarity T (finiteGHK m T r q)
      (m-r) r (finiteGHA m T r q) (finiteGHB m T r q) z = 0)
    (v : Bool) :
    finiteGHLowerDegree m T r q v * z ^ (finiteGHK m T r q) +
      finiteGHUpperDegree m T r q v * z ^ (finiteGHK m T r q + 1) =
      finiteGHScalar m T r q z * (if v = true then z ^ T else 1) := by
  have hTne : (T : ℝ) ≠ 0 := by exact_mod_cast (show T ≠ 0 by omega)
  have hrne : (r : ℝ) ≠ 0 := by exact_mod_cast (show r ≠ 0 by omega)
  have hlne : (((m-r : ℕ) : ℝ)) ≠ 0 := by
    exact_mod_cast (show m-r ≠ 0 by omega)
  have hD : 0 < (((m-r : ℕ) : ℝ) + (r : ℝ) * z ^ T) := by positivity
  have hs : ((m-r : ℕ) : ℝ) *
      ((finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) +
        ((finiteGHK m T r q : ℝ) + 1) * (finiteGHB m T r q : ℝ) * z) =
      (r : ℝ) * z ^ T *
        (((T : ℝ) - (finiteGHK m T r q : ℝ)) * (finiteGHA m T r q : ℝ) +
          ((T : ℝ) - (finiteGHK m T r q : ℝ) - 1) *
            (finiteGHB m T r q : ℝ) * z) := by
    simpa only [ghStationarity, sub_eq_zero] using hroot
  have hp : z ^ (finiteGHK m T r q + 1) =
      z ^ (finiteGHK m T r q) * z := pow_succ z _
  cases v
  · simp only [finiteGHLowerDegree, finiteGHUpperDegree,
      Bool.false_eq_true, ite_false, mul_one]
    rw [hp]
    simpa only [finiteGHScalar, hp] using
      low_gh_weighted_algebra (T : ℝ) (finiteGHK m T r q : ℝ)
        ((m-r : ℕ) : ℝ) (r : ℝ) (finiteGHA m T r q : ℝ)
        (finiteGHB m T r q : ℝ) z (z ^ (finiteGHK m T r q)) (z ^ T)
        hTne hlne (ne_of_gt hD) hs
  · simp only [finiteGHLowerDegree, finiteGHUpperDegree,
      ite_true]
    rw [hp]
    simpa only [finiteGHScalar, hp] using
      high_gh_weighted_algebra (T : ℝ) (finiteGHK m T r q : ℝ)
        ((m-r : ℕ) : ℝ) (r : ℝ) (finiteGHA m T r q : ℝ)
        (finiteGHB m T r q : ℝ) z (z ^ (finiteGHK m T r q)) (z ^ T)
        hTne hrne (ne_of_gt hD) hs

/-- Exact tangent residual at a balanced two-layer integer tensor. The
orientation can differ in every mode. No stationarity or degree control is
assumed for the tensor. -/
theorem row_layer_tangent_residual_identity {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m)
    (A : RealTensor m T) (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (hsupport : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q + 1 → A e = 0)
    (hmargin : ∀ t i, margin A t i =
      if high t i = true then (q : ℝ) + 1 else (q : ℝ))
    {z : ℝ} (hz : 1 < z)
    (hroot : ghStationarity T (finiteGHK m T r q)
      (m-r) r (finiteGHA m T r q) (finiteGHB m T r q) z = 0)
    (heval : evaluate A (rowScalarPotential high z) =
      finiteGHScalar m T r q z)
    (t : Fin T) (i : Fin m) :
    rowScalarPotential high z t i *
      (modeSlope A (rowScalarPotential high z) t i -
        evaluate A (rowScalarPotential high z) *
          (rowScalarPotential high z t i) ^ (T - 1)) =
      z ^ (finiteGHK m T r q) * (z - 1) *
        (rowLayerMargin A high (finiteGHK m T r q + 1) t i -
          finiteGHUpperDegree m T r q (high t i)) /
        (((m-r : ℕ) : ℝ) + (r : ℝ) * z ^ T) := by
  let x := rowScalarPotential high z
  let D : ℝ := ((m-r : ℕ) : ℝ) + (r : ℝ) * z ^ T
  let k := finiteGHK m T r q
  let R := finiteGHScalar m T r q z
  let lo := rowLayerMargin A high k t i
  let up := rowLayerMargin A high (k + 1) t i
  let dlo := finiteGHLowerDegree m T r q (high t i)
  let dup := finiteGHUpperDegree m T r q (high t i)
  let S : ℝ := if high t i = true then z ^ T else 1
  have hz0 : 0 < z := by linarith
  have hsum : lo + up = dlo + dup := by
    rw [← row_two_layer_margin A high k hsupport t i]
    rw [hmargin t i]
    exact (finite_gh_degree_sum hm hT hq hr hrm (high t i)).symm
  have hdiff : lo - dlo = -(up - dup) := by linarith
  have hw := row_weighted_margin_two_layers
    (show 0 < m by omega) (show 0 < T by omega) hrm.le
    A high hh k hsupport hz0 t i
  have hp := row_scalar_potential_pow
    (show 0 < m by omega) (show 0 < T by omega) hrm.le
    high hh hz0 t i
  have htarget := finite_gh_weighted_degree_equation hm hT hq hr hrm hz hroot
    (high t i)
  have hmain : margin (weightedTensor A x) t i -
      evaluate A x * (x t i) ^ T =
      z ^ k * (z - 1) * (up - dup) / D := by
    change margin (weightedTensor A x) t i =
      (lo * z ^ k + up * z ^ (k + 1)) / D at hw
    change (x t i) ^ T = S / D at hp
    change dlo * z ^ k + dup * z ^ (k + 1) = R * S at htarget
    rw [hw, hp, heval]
    calc
      (lo * z ^ k + up * z ^ (k + 1)) / D - R * (S / D) =
          ((lo * z ^ k + up * z ^ (k + 1)) - R * S) / D := by ring
      _ = ((lo - dlo) * z ^ k + (up - dup) * z ^ (k + 1)) / D := by
        rw [← htarget]
        ring
      _ = z ^ k * (z - 1) * (up - dup) / D := by
        rw [hdiff, pow_succ]
        ring
  have hxpower : (x t i) ^ T = x t i * (x t i) ^ (T - 1) := by
    rw [← pow_succ', Nat.sub_add_cancel (show 1 ≤ T by omega)]
  rw [weighted_margin_eq_mul_modeSlope] at hmain
  calc
    x t i * (modeSlope A x t i - evaluate A x * (x t i) ^ (T - 1)) =
      x t i * modeSlope A x t i - evaluate A x * (x t i) ^ T := by
        rw [hxpower]; ring
    _ = z ^ k * (z - 1) * (up - dup) / D := hmain

/-- Both GH degrees lie between zero and the corresponding total margin. -/
theorem finite_gh_upper_degree_bounds {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) (v : Bool) :
    0 ≤ finiteGHUpperDegree m T r q v ∧
      finiteGHUpperDegree m T r q v ≤ (q : ℝ) + 1 := by
  have hk := finite_gh_k_lt (show 0 < T by omega)
    (show 0 < m by omega) hrm (show 0 < q by omega)
  have hkreal : (finiteGHK m T r q : ℝ) + 1 ≤ (T : ℝ) := by
    exact_mod_cast Nat.succ_le_of_lt hk
  have hT0 : (0 : ℝ) < T := by exact_mod_cast (show 0 < T by omega)
  have hr0 : (0 : ℝ) < r := by exact_mod_cast hr
  have hl0 : (0 : ℝ) < ((m-r : ℕ) : ℝ) := by
    exact_mod_cast (Nat.sub_pos_of_lt hrm)
  have hk0 : (0 : ℝ) ≤ (finiteGHK m T r q : ℝ) := by positivity
  have htk : (0 : ℝ) ≤ (T : ℝ) - (finiteGHK m T r q : ℝ) := by
    linarith
  have htk1 : (0 : ℝ) ≤ (T : ℝ) - (finiteGHK m T r q : ℝ) - 1 := by
    linarith
  have hupper : 0 ≤ finiteGHUpperDegree m T r q v := by
    cases v <;> simp [finiteGHUpperDegree] <;> positivity
  have hlower : 0 ≤ finiteGHLowerDegree m T r q v := by
    cases v <;> simp [finiteGHLowerDegree] <;> positivity
  have hsum := finite_gh_degree_sum hm hT hq hr hrm v
  have hv : (if v = true then (q : ℝ) + 1 else (q : ℝ)) ≤
      (q : ℝ) + 1 := by cases v <;> simp
  exact ⟨hupper, by linarith⟩

/-- A balanced two-layer natural tensor has every upper degree between zero
and `q+1`, hence its discrepancy from GH is at most `q+1`. -/
theorem row_upper_degree_discrepancy_bound {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (high : Fin T → Fin m → Bool)
    (hsupport : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q + 1 → A e = 0)
    (hmargin : ∀ t i, margin A t i =
      if high t i = true then (q : ℝ) + 1 else (q : ℝ))
    (t : Fin T) (i : Fin m) :
    |rowLayerMargin A high (finiteGHK m T r q + 1) t i -
      finiteGHUpperDegree m T r q (high t i)| ≤ (q : ℝ) + 1 := by
  have h0 := row_layer_margin_nonneg A hA high
    (finiteGHK m T r q) t i
  have h1 := row_layer_margin_nonneg A hA high
    (finiteGHK m T r q + 1) t i
  have hsum := row_two_layer_margin A high (finiteGHK m T r q)
    hsupport t i
  have hgh := finite_gh_upper_degree_bounds hm hT hq hr hrm (high t i)
  have hv : (if high t i = true then (q : ℝ) + 1 else (q : ℝ)) ≤
      (q : ℝ) + 1 := by cases high t i <;> simp
  rw [hmargin t i] at hsum
  rw [abs_le]
  constructor <;> linarith

/-- The tangent defect is uniformly bounded before the inverse-cube gap is
used. This is what permits a perturbation step proportional to the defect. -/
theorem row_layer_tangent_residual_uniform {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (hsupport : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q + 1 → A e = 0)
    (hmargin : ∀ t i, margin A t i =
      if high t i = true then (q : ℝ) + 1 else (q : ℝ))
    {z : ℝ} (hz : 1 < z)
    (hroot : ghStationarity T (finiteGHK m T r q)
      (m-r) r (finiteGHA m T r q) (finiteGHB m T r q) z = 0)
    (hvalue : finiteGHScalar m T r q z = relaxedMinimum m T q r)
    (heval : evaluate A (rowScalarPotential high z) =
      finiteGHScalar m T r q z)
    (t : Fin T) (i : Fin m) :
    |modeSlope A (rowScalarPotential high z) t i -
      evaluate A (rowScalarPotential high z) *
        (rowScalarPotential high z t i) ^ (T - 1)| ≤
      2 * ((m : ℝ) * (2 : ℝ) ^ T) * (2 : ℝ) ^ T := by
  let x := rowScalarPotential high z
  let D : ℝ := ((m-r : ℕ) : ℝ) + (r : ℝ) * z ^ T
  let B : ℝ := (m : ℝ) * (2 : ℝ) ^ T
  let k := finiteGHK m T r q
  let δ := rowLayerMargin A high (k + 1) t i -
    finiteGHUpperDegree m T r q (high t i)
  let g := modeSlope A x t i - evaluate A x * (x t i) ^ (T - 1)
  have hq0 : (0 : ℝ) < (q : ℝ) := by exact_mod_cast (show 0 < q by omega)
  have hqreal : (1 : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq
  have hrootUpper := finite_gh_root_lt_one_add_inv hm hT hq hr hrm
    z hz hroot hvalue
  have hz0 : 0 < z := by linarith
  have hzminus : 0 ≤ z - 1 := by linarith
  have hzin : z ≤ 2 := by
    have hunit : 1 / (q : ℝ) ≤ 1 := (div_le_iff₀ hq0).2 (by linarith)
    linarith
  have hzd : z - 1 ≤ 1 / (q : ℝ) := by linarith
  have hD1 : 1 ≤ D := by
    have hl : (1 : ℝ) ≤ ((m-r : ℕ) : ℝ) := by
      exact_mod_cast (show 1 ≤ m-r by omega)
    dsimp [D]
    have hrest : (0 : ℝ) ≤ (r : ℝ) * z ^ T := by positivity
    linarith
  have hDpos : 0 < D := by linarith
  have hBpos : 0 < B := by dsimp [B]; positivity
  have hDle : D ≤ B :=
    finite_gh_denominator_le_format hrm.le hz hzin
  have hx : x ∈ unitDomain m T :=
    row_scalar_mem (show 0 < m by omega) (show 0 < T by omega) high hz0
  have hxpos : 0 < x t i :=
    row_scalar_potential_pos (show 0 < m by omega) high hz0 t i
  have hxlo : 1 / B ≤ x t i :=
    row_scalar_coordinate_lower (show 0 < m by omega)
      (show 0 < T by omega) hrm.le high hh hz hDle t i
  have hDx : 1 / B ≤ D * x t i := by
    have hmul := mul_le_mul_of_nonneg_right hD1 hxpos.le
    nlinarith only [hxlo, hmul]
  have hδ : |δ| ≤ (q : ℝ) + 1 :=
    row_upper_degree_discrepancy_bound hm hT hq hr hrm A hA high
      hsupport hmargin t i
  have hδ0 : 0 ≤ |δ| := abs_nonneg _
  have hzkpos : 0 ≤ z ^ k := pow_nonneg hz0.le _
  have hzk : z ^ k ≤ (2 : ℝ) ^ T := by
    have hk := finite_gh_k_lt (show 0 < T by omega)
      (show 0 < m by omega) hrm (show 0 < q by omega)
    calc
      z ^ k ≤ (2 : ℝ) ^ k := by gcongr
      _ ≤ (2 : ℝ) ^ T := pow_le_pow_right₀ (by norm_num) hk.le
  have hδprod : (z - 1) * |δ| ≤ 2 := by
    have h1 := mul_le_mul_of_nonneg_left hδ hzminus
    have h2 := mul_le_mul_of_nonneg_right hzd
      (show 0 ≤ (q : ℝ) + 1 by positivity)
    have h3 : (1 / (q : ℝ)) * ((q : ℝ) + 1) ≤ 2 := by
      calc
        (1 / (q : ℝ)) * ((q : ℝ) + 1) =
            ((q : ℝ) + 1) / (q : ℝ) := by ring
        _ ≤ 2 := (div_le_iff₀ hq0).2 (by linarith)
    nlinarith only [h1, h2, h3]
  have hnum : z ^ k * (z - 1) * |δ| ≤ (2 : ℝ) ^ T * 2 := by
    calc
      z ^ k * (z - 1) * |δ| = z ^ k * ((z - 1) * |δ|) := by ring
      _ ≤ (2 : ℝ) ^ T * ((z - 1) * |δ|) :=
        mul_le_mul_of_nonneg_right hzk (mul_nonneg hzminus hδ0)
      _ ≤ (2 : ℝ) ^ T * 2 :=
        mul_le_mul_of_nonneg_left hδprod (by positivity)
  have hident := row_layer_tangent_residual_identity hm hT hq hr hrm
    A high hh hsupport hmargin hz hroot heval t i
  change x t i * g = z ^ k * (z - 1) * δ / D at hident
  have hidentAbs : D * x t i * |g| = z ^ k * (z - 1) * |δ| := by
    have hh := congrArg abs hident
    rw [abs_mul, abs_div, abs_mul, abs_mul, abs_of_pos hxpos,
      abs_of_pos hDpos, abs_of_pos (pow_pos hz0 k),
      abs_of_nonneg hzminus] at hh
    have hh' := (eq_div_iff (ne_of_gt hDpos)).mp hh
    nlinarith only [hh']
  have hgsmall : (1 / B) * |g| ≤ (2 : ℝ) ^ T * 2 := by
    have h := mul_le_mul_of_nonneg_right hDx (abs_nonneg g)
    nlinarith only [h, hidentAbs, hnum]
  have hmul := mul_le_mul_of_nonneg_right hgsmall hBpos.le
  have hcancel : ((1 / B) * |g|) * B = |g| := by
    field_simp
  rw [hcancel] at hmul
  dsimp [B] at hmul
  nlinarith only [hmul]

/-- Elementary inversion of the exact residual identity. Keeping this as a
real-algebra lemma makes clear where the positive root separation is used. -/
theorem degree_error_of_residual_identity
    {q z u x D δ g B K d : ℝ}
    (hq : 0 < q) (hz : 1 ≤ z) (hu : 1 ≤ u)
    (hx0 : 0 ≤ x) (hx1 : x ≤ 1)
    (hD : 0 < D) (hDB : D ≤ B)
    (hd : 0 < d) (hroot : d ≤ q * (z - 1))
    (hident : x * g = u * (z - 1) * δ / D)
    (hgrad : |q * g| ≤ K) :
    |δ| ≤ B * K / d := by
  have hzminus : 0 ≤ z - 1 := by linarith
  have hu0 : 0 ≤ u := by linarith
  have hB : 0 ≤ B := by linarith
  have heq : D * x * |q * g| = u * (q * (z - 1)) * |δ| := by
    have hh := congrArg abs hident
    rw [abs_mul, abs_div, abs_mul, abs_mul, abs_of_nonneg hx0,
      abs_of_pos hD, abs_of_nonneg hu0,
      abs_of_nonneg hzminus] at hh
    have hh' := (eq_div_iff (ne_of_gt hD)).mp hh
    have hhq := congrArg (fun v : ℝ => q * v) hh'
    rw [abs_mul, abs_of_pos hq]
    nlinarith only [hhq]
  have hcoef : d ≤ u * (q * (z - 1)) := by
    have hh := mul_le_mul_of_nonneg_right hu (mul_nonneg hq.le hzminus)
    nlinarith only [hroot, hh]
  have hlo := mul_le_mul_of_nonneg_right hcoef (abs_nonneg δ)
  have hDx : D * x ≤ B := by
    have h := mul_le_mul_of_nonneg_left hx1 hD.le
    linarith
  have hhi := mul_le_mul_of_nonneg_right hDx (abs_nonneg (q * g))
  have hhi2 := mul_le_mul_of_nonneg_left hgrad hB
  have hfinal : d * |δ| ≤ B * K := by
    nlinarith only [hlo, heq, hhi, hhi2]
  exact (le_div_iff₀ hd).2 (by nlinarith only [hfinal])

/-- A single finite degree bound works for all q and every balanced natural
two-layer tensor with inverse-cube norm gap. No degree profile is assumed. -/
theorem finite_gh_uniform_degree_bound_of_structure {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (C : ℝ) (hC : 0 ≤ C) :
    ∃ D : ℝ, 0 ≤ D ∧
      ∀ q : ℕ, 1 ≤ q → ∀ A : RealTensor m T, (∀ e, 0 ≤ A e) →
      ∀ high : Fin T → Fin m → Bool,
      (∀ t, highSize (high t) = r) →
      (∀ e, rowHighCount high e ≠ finiteGHK m T r q →
        rowHighCount high e ≠ finiteGHK m T r q + 1 → A e = 0) →
      (∀ t i, margin A t i =
        if high t i = true then (q : ℝ) + 1 else (q : ℝ)) →
      ∀ z : ℝ, 1 < z →
      ghStationarity T (finiteGHK m T r q)
        (m-r) r (finiteGHA m T r q) (finiteGHB m T r q) z = 0 →
      finiteGHScalar m T r q z = relaxedMinimum m T q r →
      evaluate A (rowScalarPotential high z) = finiteGHScalar m T r q z →
      norm A - relaxedMinimum m T q r ≤ C / (q : ℝ) ^ 3 →
      ∀ t i,
        |rowLayerMargin A high (finiteGHK m T r q + 1) t i -
          finiteGHUpperDegree m T r q (high t i)| ≤ D := by
  let B : ℝ := (m : ℝ) * (2 : ℝ) ^ T
  let G : ℝ := 2 * B * (2 : ℝ) ^ T
  let η : ℝ := 1 / B
  let d : ℝ := 1 / (((T : ℝ) + 1) * (2 : ℝ) ^ T)
  have hB : 0 < B := by dsimp [B]; positivity
  have hG : 0 ≤ G := by dsimp [G]; positivity
  have hη : 0 < η := div_pos zero_lt_one hB
  have hd : 0 < d := by dsimp [d]; positivity
  obtain ⟨κ,hκ,hκx,hκsmall,hκcurv,hκcost⟩ :=
    exists_proportional_tangent_step T hη hG
  let D : ℝ := B * (1 + 4 * C / κ) / d
  have hD : 0 ≤ D := by dsimp [D]; positivity
  refine ⟨D,hD,?_⟩
  intro q hq A hA high hh hs hmargin z hz hroot hvalue heval hgap t i
  let x := rowScalarPotential high z
  let Den : ℝ := ((m-r : ℕ) : ℝ) + (r : ℝ) * z ^ T
  let k := finiteGHK m T r q
  let δ := rowLayerMargin A high (k + 1) t i -
    finiteGHUpperDegree m T r q (high t i)
  let g := modeSlope A x t i - evaluate A x * (x t i) ^ (T - 1)
  have hq0 : (0 : ℝ) < (q : ℝ) := by exact_mod_cast (show 0 < q by omega)
  have hz0 : 0 < z := by linarith
  have hzin : z ≤ 2 := by
    have hrootUpper := finite_gh_root_lt_one_add_inv hm hT hq hr hrm
      z hz hroot hvalue
    have hunit : 1 / (q : ℝ) ≤ 1 :=
      (div_le_iff₀ hq0).2 (by
        have hqr : (1 : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq
        nlinarith)
    linarith
  have hden : Den ≤ B := finite_gh_denominator_le_format hrm.le hz hzin
  have hdenpos : 0 < Den := by dsimp [Den]; positivity
  have hx : x ∈ unitDomain m T :=
    row_scalar_mem (show 0 < m by omega) (show 0 < T by omega) high hz0
  have hxlo : η ≤ x t i :=
    row_scalar_coordinate_lower (show 0 < m by omega)
      (show 0 < T by omega) hrm.le high hh hz hden t i
  have hxhi : x t i ≤ 1 := (unit_coordinate_bounds
    (show 0 < T by omega) hx t i).2
  have hF : evaluate A x ≤ 2 * (q : ℝ) := by
    rw [heval,hvalue]
    have hh := finite_gh_relaxed_minimum_lt_q_succ hm hT hq hr hrm
    have hqreal : (1 : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq
    linarith
  have hgrad : |g| ≤ G :=
    row_layer_tangent_residual_uniform hm hT hq hr hrm A hA high hh
      hs hmargin hz hroot hvalue heval t i
  have hgap' : norm A - evaluate A x ≤ C / (q : ℝ) ^ 3 := by
    rw [heval,hvalue]
    exact hgap
  have hqgrad : |(q : ℝ) * g| ≤ 1 + 4 * C / κ :=
    tangent_residual_bound_from_inverse_cube
      (show 0 < m by omega) (show 0 < T by omega) hq
      A hA x hx t i η G C κ hη hG hC hxlo hκ hκx hκsmall
      hκcurv hκcost hF hgrad hgap'
  have hrootlo : d ≤ (q : ℝ) * (z - 1) :=
    finite_gh_root_inv_q_lower hm hT hq hr hrm z hz hroot hvalue
  have hident : x t i * g = z ^ k * (z - 1) * δ / Den :=
    row_layer_tangent_residual_identity hm hT hq hr hrm
      A high hh hs hmargin hz hroot heval t i
  have hzk : 1 ≤ z ^ k := one_le_pow₀ hz.le
  have hbound := degree_error_of_residual_identity
    hq0 hz.le hzk (hx.1 t i) hxhi hdenpos hden hd hrootlo
    hident hqgrad
  exact hbound

/-- FCL-073 degree estimate for every natural tensor with inverse-cube gap.
Balanced margins, central support and layer masses are derived by G033,
then the upper and lower degree deviations are both uniformly bounded. -/
theorem finite_gh_eventual_near_minimizer_layer_degree_bound {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (C : ℝ) (hC : 0 ≤ C) :
    ∃ D : ℝ, 0 ≤ D ∧ ∃ Q : ℕ, 1 ≤ Q ∧
      ∀ q : ℕ, Q ≤ q →
      ∀ A : IntegerTensor m T, A ∈ integerDomain m T q r →
      norm (integerToReal A) - relaxedMinimum m T q r ≤ C / (q : ℝ) ^ 3 →
      ∃ high : Fin T → Fin m → Bool,
        (∀ t, highSize (high t) = r) ∧
        (∀ t i, margin (integerToReal A) t i =
          if high t i = true then (q : ℝ) + 1 else (q : ℝ)) ∧
        (∀ e, rowHighCount high e ≠ finiteGHK m T r q →
          rowHighCount high e ≠ finiteGHK m T r q + 1 → A e = 0) ∧
        rowLayerMass (integerToReal A) high (finiteGHK m T r q) =
          (finiteGHA m T r q : ℝ) ∧
        rowLayerMass (integerToReal A) high (finiteGHK m T r q + 1) =
          (finiteGHB m T r q : ℝ) ∧
        (∀ t i,
          |rowLayerMargin (integerToReal A) high (finiteGHK m T r q) t i -
            finiteGHLowerDegree m T r q (high t i)| ≤ D ∧
          |rowLayerMargin (integerToReal A) high (finiteGHK m T r q + 1) t i -
            finiteGHUpperDegree m T r q (high t i)| ≤ D) := by
  obtain ⟨D,hD,hbounded⟩ :=
    finite_gh_uniform_degree_bound_of_structure hm hT hr hrm C hC
  obtain ⟨Q,hQ,hstructure⟩ :=
    finite_gh_eventual_near_minimizers hm hT hr hrm C hC
  refine ⟨D,hD,Q,hQ,?_⟩
  intro q hq A hA hgap
  have hq1 : 1 ≤ q := le_trans hQ hq
  obtain ⟨high,hh,hmargin,hs,ha,hb⟩ := hstructure q hq A hA hgap
  have hAreal : ∀ e, 0 ≤ integerToReal A e := by
    intro e
    exact Nat.cast_nonneg _
  have hsreal : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q + 1 →
        integerToReal A e = 0 := by
    intro e hk hk1
    simp [integerToReal, hs e hk hk1]
  obtain ⟨z,R,_,_,hvalue,hz,hroot,hscalar,_⟩ :=
    finite_gh_relaxed_minimum hm hT hq1 hr hrm
  have hroot' : ghStationarity T (finiteGHK m T r q)
      (m-r) r (finiteGHA m T r q) (finiteGHB m T r q) z = 0 := by
    simpa only [DegreeSix.GeneralPopulation.IG.lowSize] using hroot
  have heval : evaluate (integerToReal A) (rowScalarPotential high z) =
      finiteGHScalar m T r q z := by
    rw [evaluate_row_scalar (show 0 < m by omega) (show 0 < T by omega)
      hrm.le _ high hh (by linarith : 0 < z),
      row_two_layer_numerator _ high (finiteGHK m T r q) hsreal z,
      ha,hb]
    rfl
  have hupper := hbounded q hq1 (integerToReal A) hAreal high hh
    hsreal hmargin z hz hroot' (hscalar.symm.trans hvalue.symm)
    heval hgap
  refine ⟨high,hh,hmargin,hs,ha,hb,?_⟩
  intro t i
  have hu := hupper t i
  have hsum := row_two_layer_margin (integerToReal A) high
    (finiteGHK m T r q) hsreal t i
  rw [hmargin t i] at hsum
  have hd := finite_gh_degree_sum hm hT hq1 hr hrm (high t i)
  have hdiff : rowLayerMargin (integerToReal A) high
        (finiteGHK m T r q) t i -
      finiteGHLowerDegree m T r q (high t i) =
      -(rowLayerMargin (integerToReal A) high
        (finiteGHK m T r q + 1) t i -
        finiteGHUpperDegree m T r q (high t i)) := by
    linarith
  constructor
  · rw [hdiff, abs_neg]
    exact hu
  · exact hu

theorem finite_gh_lower_degree_eq_lattice_degree {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hrm : r < m)
    (high : Fin T → Fin m → Bool) (t : Fin T) (i : Fin m) :
    finiteGHLowerDegree m T r q (high t i) =
      ghLowerLayerDegree m T r q high t i := by
  have hk := finite_gh_k_lt (show 0 < T by omega)
    (show 0 < m by omega) hrm (show 0 < q by omega)
  by_cases hi : high t i = true
  · simp [finiteGHLowerDegree, ghLowerLayerDegree, hi]
  · simp [finiteGHLowerDegree, ghLowerLayerDegree, hi,
      Nat.cast_sub hk.le]

/-- Every genuine integer minimizer eventually has one of finitely many
centered layer-degree tables. The same uniform bound controls both layers;
the absolute degrees themselves are not claimed to form a finite set. -/
theorem finite_gh_eventual_integer_minimizer_layer_profiles {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    ∃ D : ℝ, 0 ≤ D ∧
      (centeredLayerProfileFamily m T r D).Finite ∧
      ∃ Q : ℕ, 1 ≤ Q ∧
        ∀ q : ℕ, Q ≤ q →
        ∀ A : IntegerTensor m T, A ∈ integerDomain m T q r →
        norm (integerToReal A) = integerMinimum m T q r →
        ∃ high : Fin T → Fin m → Bool,
          (∀ t, highSize (high t) = r) ∧
          (∀ t i, margin (integerToReal A) t i =
            if high t i = true then (q : ℝ) + 1 else (q : ℝ)) ∧
          (∀ e, rowHighCount high e ≠ finiteGHK m T r q →
            rowHighCount high e ≠ finiteGHK m T r q + 1 → A e = 0) ∧
          rowLayerMass (integerToReal A) high (finiteGHK m T r q) =
            (finiteGHA m T r q : ℝ) ∧
          rowLayerMass (integerToReal A) high (finiteGHK m T r q + 1) =
            (finiteGHB m T r q : ℝ) ∧
          (∀ t i,
            |rowLayerMargin (integerToReal A) high
                (finiteGHK m T r q) t i -
              finiteGHLowerDegree m T r q (high t i)| ≤ D ∧
            |rowLayerMargin (integerToReal A) high
                (finiteGHK m T r q + 1) t i -
              finiteGHUpperDegree m T r q (high t i)| ≤ D) ∧
          (fun t i => centeredLayerDeviation r q A high t i) ∈
            centeredLayerProfileFamily m T r D := by
  obtain ⟨C,hC,Q0,hQ0,hupper⟩ :=
    finite_gh_eventual_integer_upper hm hT hr hrm
  obtain ⟨D,hD,Q1,hQ1,hnear⟩ :=
    finite_gh_eventual_near_minimizer_layer_degree_bound
      hm hT hr hrm C hC
  let Q : ℕ := max Q0 Q1
  refine ⟨D,hD,centered_layer_profile_family_finite m T r D,
    Q,le_trans hQ0 (le_max_left _ _),?_⟩
  intro q hq A hA hmin
  have hq0 : Q0 ≤ q := le_trans (le_max_left _ _) hq
  have hq1 : Q1 ≤ q := le_trans (le_max_right _ _) hq
  have hqpos : 1 ≤ q := le_trans hQ0 hq0
  have hgap : norm (integerToReal A) - relaxedMinimum m T q r ≤
      C / (q : ℝ) ^ 3 := by
    rw [hmin]
    exact hupper q hq0
  obtain ⟨high,hh,hmargin,hs,ha,hb,hdegrees⟩ := hnear q hq1 A hA hgap
  have hcenter : ∀ t i, |centeredLayerDeviation r q A high t i| ≤ D := by
    intro t i
    have hlo := (hdegrees t i).1
    rw [centeredLayerDeviation,
      ← finite_gh_lower_degree_eq_lattice_degree hm hT hqpos hrm high t i]
    exact hlo
  have hfamily := centered_layer_profile_family_mem
    (show 0 < T by omega) hr hrm D A high hcenter
  exact ⟨high,hh,hmargin,hs,ha,hb,hdegrees,hfamily⟩

/-- In the two-mode equal-split exception the integer gap is already zero
for every positive q, so all integer minimizers have the exact GH profile. -/
theorem finite_gh_matrix_all_integer_minimizers_exact_profile {r q : ℕ}
    (hr : 0 < r) (hq : 1 ≤ q)
    (A : IntegerTensor (2 * r) 2)
    (hA : A ∈ integerDomain (2 * r) 2 q r)
    (hmin : norm (integerToReal A) = integerMinimum (2 * r) 2 q r) :
    finiteGHRowLayerProfile (2 * r) 2 r q (integerToReal A) := by
  have hm : 2 ≤ 2 * r := by omega
  have hrm : r < 2 * r := by omega
  apply finite_gh_row_layer_profile_necessary hm (by norm_num) hq hr hrm
    (integerToReal A) (cast_integer_mem_relaxed hA)
  rw [hmin]
  exact finite_gh_matrix_integer_minimum_eq hr hq

end DegreeSix.GeneralTensor

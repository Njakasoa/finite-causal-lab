import DegreeSix.GeneralTensorScalarCubicRemainder
import DegreeSix.GeneralTensorGHRootSecondOrderBound

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open DegreeSix.GeneralPopulation.IG

/-- A real-algebra version of the centered finite GH numerator identity.
It is valid at any increment, independently of stationarity. -/
private theorem scalar_centered_numerator_algebra
    (M R TT K H A B B0 V Q d : ℝ) (k T : ℕ)
    (hk : K = (k : ℝ)) (hT : TT = (T : ℝ))
    (hmass : A + B = M * Q + R)
    (hupper : B = H * Q + B0)
    (hdivision : TT * R = K * M + H)
    (hcarry : B0 = R * (TT - K))
    (hvariance : V = TT ^ 2 * R * (M - R) - H * (M - H)) :
    M * (A * (1 + d) ^ k + B * (1 + d) ^ (k + 1)) -
        (M * Q + R) * (M - R + R * (1 + d) ^ T) =
      TT * R * (M - R) * d - V / 2 * Q * d ^ 2 +
        (M * K * (K - 1) * R + 2 * M * K * B0 -
          R ^ 2 * TT * (TT - 1)) / 2 * d ^ 2 +
        M * (A * scalarCubicRemainder k d +
          B * scalarCubicRemainder (k + 1) d) -
        (M * Q + R) * R * scalarCubicRemainder T d := by
  have ha : A = M * Q + R - B := by linarith
  have hh : H = TT * R - K * M := by linarith
  have hb0 : B0 = R * (TT - K) := hcarry
  subst A
  subst B
  subst H
  subst V
  subst K
  subst TT
  subst B0
  unfold scalarCubicRemainder
  rw [Nat.cast_succ]
  ring

/-- Numerator after subtracting the natural baseline `q+r/m` from the
stable finite GH scalar quotient. -/
def scalarStableCenteredNumerator (m T r q : ℕ) (d : ℝ) : ℝ :=
  (m : ℝ) * ((finiteGHA m T r q : ℝ) *
      (1 + d) ^ (layerIndex m T r) +
    (finiteGHB m T r q : ℝ) *
      (1 + d) ^ (layerIndex m T r + 1)) -
    ((m : ℝ) * (q : ℝ) + (r : ℝ)) *
      (((m : ℝ) - (r : ℝ)) + (r : ℝ) * (1 + d) ^ T)

def scalarCarryQuadratic (m T r : ℕ) : ℝ :=
  ((m : ℝ) * (layerIndex m T r : ℝ) *
      ((layerIndex m T r : ℝ) - 1) * (r : ℝ) +
    2 * (m : ℝ) * (layerIndex m T r : ℝ) *
      (r * (T - layerIndex m T r) : ℕ) -
    (r : ℝ) ^ 2 * (T : ℝ) * ((T : ℝ) - 1)) / 2

/-- Exact centered numerator with a cubic Taylor remainder. This is
an algebraic identity for all real increments, not a root estimate. -/
theorem finite_gh_centered_numerator_identity {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2 * m * T ≤ q) (d : ℝ) :
    scalarStableCenteredNumerator m T r q d =
      (T : ℝ) * (r : ℝ) * ((m : ℝ) - (r : ℝ)) * d -
      (scalarVarianceNumerator m T r : ℝ) / 2 * (q : ℝ) * d ^ 2 +
      scalarCarryQuadratic m T r * d ^ 2 +
      (m : ℝ) *
        ((finiteGHA m T r q : ℝ) *
            scalarCubicRemainder (layerIndex m T r) d +
          (finiteGHB m T r q : ℝ) *
            scalarCubicRemainder (layerIndex m T r + 1) d) -
      ((m : ℝ) * (q : ℝ) + (r : ℝ)) * (r : ℝ) *
        scalarCubicRemainder T d := by
  let k := layerIndex m T r
  let h := layerRemainder m T r
  have hq0 : 0 < q := lt_of_lt_of_le (by positivity : 0 < 2 * m * T) hq
  have hm0 : 0 < m := by omega
  have hklt : k < T := layer_index_lt hm0 (by omega) hrm
  have hmass : (finiteGHA m T r q : ℝ) + (finiteGHB m T r q : ℝ) =
      (m : ℝ) * (q : ℝ) + (r : ℝ) := by
    have hs := finite_gh_mass_sum (T := T) (r := r) hm0 hq0
    unfold finiteGHN at hs
    exact_mod_cast hs
  have hupper : (finiteGHB m T r q : ℝ) =
      (h : ℝ) * (q : ℝ) + (r * (T - k) : ℕ) := by
    rw [finite_gh_upper_mass_stabilizes hm hT hr hrm hq]
    simp only [Nat.cast_add, Nat.cast_mul, k, h]
  have hcarry : (r * (T - k) : ℕ) =
      (r : ℝ) * ((T : ℝ) - (k : ℝ)) := by
    simp only [Nat.cast_mul, Nat.cast_sub hklt.le]
  have hdiv : (T : ℝ) * (r : ℝ) =
      (k : ℝ) * (m : ℝ) + (h : ℝ) :=
    layer_division_real m T r
  have hvar : (scalarVarianceNumerator m T r : ℝ) =
      (T : ℝ) ^ 2 * (r : ℝ) * ((m : ℝ) - (r : ℝ)) -
        (h : ℝ) * ((m : ℝ) - (h : ℝ)) :=
    scalar_variance_numerator_formula hm0 (by omega) hrm
  have hidentity := scalar_centered_numerator_algebra
    (m : ℝ) (r : ℝ) (T : ℝ) (k : ℝ) (h : ℝ)
    (finiteGHA m T r q : ℝ) (finiteGHB m T r q : ℝ)
    (r * (T - k) : ℕ) (scalarVarianceNumerator m T r : ℝ)
    (q : ℝ) d k T rfl rfl hmass hupper hdiv hcarry hvar
  simpa only [scalarStableCenteredNumerator, scalarCarryQuadratic,
    k] using hidentity


/-- Coarse upper curvature bound needed for the second-order scalar value. -/
theorem scalar_variance_numerator_le_m2T2 {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    (scalarVarianceNumerator m T r : ℝ) ≤ (m : ℝ) ^ 2 * (T : ℝ) ^ 2 := by
  have hv := scalar_variance_numerator_formula
    (by omega : 0 < m) (by omega : 0 < T) hrm
  have hrle : (r : ℝ) ≤ (m : ℝ) := by exact_mod_cast hrm.le
  have hh := layer_remainder_lt (T := T) (r := r) (by omega : 0 < m)
  have hhle : (layerRemainder m T r : ℝ) ≤ (m : ℝ) := by exact_mod_cast hh.le
  have hr0 : (0 : ℝ) ≤ (r : ℝ) := by positivity
  have hm0 : (0 : ℝ) ≤ (m : ℝ) := by positivity
  have hh0 : (0 : ℝ) ≤ (layerRemainder m T r : ℝ) := by positivity
  have hprod : (r : ℝ) * ((m : ℝ) - (r : ℝ)) ≤ (m : ℝ) ^ 2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hrle) hm0, sq_nonneg (r : ℝ)]
  have hscale := mul_le_mul_of_nonneg_left hprod (sq_nonneg (T : ℝ))
  have hrem := mul_nonneg hh0 (sub_nonneg.mpr hhle)
  rw [hv]
  nlinarith [hscale, hrem]

/-- The affine carry in the centered numerator is uniformly quadratic. -/
theorem scalar_carry_quadratic_bound {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    |scalarCarryQuadratic m T r| ≤ 2 * (m : ℝ) ^ 2 * (T : ℝ) ^ 2 := by
  let k := layerIndex m T r
  have hk : k < T := layer_index_lt (by omega : 0 < m) (by omega : 0 < T) hrm
  have hk0 : (0 : ℝ) ≤ (k : ℝ) := by positivity
  have hkT : (k : ℝ) + 1 ≤ (T : ℝ) := by exact_mod_cast (Nat.succ_le_of_lt hk)
  have hr0 : (0 : ℝ) ≤ (r : ℝ) := by positivity
  have hrM : (r : ℝ) ≤ (m : ℝ) := by exact_mod_cast hrm.le
  have hm0 : (0 : ℝ) ≤ (m : ℝ) := by positivity
  have hT0 : (0 : ℝ) ≤ (T : ℝ) := by positivity
  have hcarry : (r * (T - k) : ℕ) = (r : ℝ) * ((T : ℝ) - (k : ℝ)) := by
    simp only [Nat.cast_mul, Nat.cast_sub hk.le]
  have hmid : scalarCarryQuadratic m T r =
      ((m : ℝ) * (r : ℝ) * (k : ℝ) *
          (2 * (T : ℝ) - (k : ℝ) - 1) -
        (r : ℝ) ^ 2 * (T : ℝ) * ((T : ℝ) - 1)) / 2 := by
    unfold scalarCarryQuadratic
    rw [hcarry]
    ring
  have hKnonneg : 0 ≤ (k : ℝ) * (2 * (T : ℝ) - (k : ℝ) - 1) := by
    apply mul_nonneg hk0
    linarith
  have hKupper : (k : ℝ) * (2 * (T : ℝ) - (k : ℝ) - 1) ≤
      (T : ℝ) ^ 2 := by
    nlinarith [sq_nonneg ((T : ℝ) - (k : ℝ))]
  have hMR : (m : ℝ) * (r : ℝ) ≤ (m : ℝ) ^ 2 := by
    nlinarith [mul_nonneg hm0 (sub_nonneg.mpr hrM)]
  have hfirst0 : 0 ≤ (m : ℝ) * (r : ℝ) * (k : ℝ) *
      (2 * (T : ℝ) - (k : ℝ) - 1) := by
    nlinarith [mul_nonneg (mul_nonneg hm0 hr0) hKnonneg]
  have hfirst : (m : ℝ) * (r : ℝ) * (k : ℝ) *
      (2 * (T : ℝ) - (k : ℝ) - 1) ≤ (m : ℝ) ^ 2 * (T : ℝ) ^ 2 := by
    nlinarith [mul_le_mul_of_nonneg_left hKupper (mul_nonneg hm0 hr0),
      mul_le_mul_of_nonneg_right hMR (sq_nonneg (T : ℝ))]
  have hsecond0 : 0 ≤ (r : ℝ) ^ 2 * (T : ℝ) * ((T : ℝ) - 1) := by
    have hT1 : (1 : ℝ) ≤ (T : ℝ) := by exact_mod_cast (show 1 ≤ T by omega)
    positivity
  have hsecond : (r : ℝ) ^ 2 * (T : ℝ) * ((T : ℝ) - 1) ≤
      (m : ℝ) ^ 2 * (T : ℝ) ^ 2 := by
    have hr2 : (r : ℝ) ^ 2 ≤ (m : ℝ) ^ 2 := by nlinarith
    have hTpart : (T : ℝ) * ((T : ℝ) - 1) ≤ (T : ℝ) ^ 2 := by nlinarith
    nlinarith [mul_le_mul_of_nonneg_right hr2 (mul_nonneg hT0 (by linarith : 0 ≤ (T : ℝ) - 1)),
      mul_le_mul_of_nonneg_left hTpart (sq_nonneg (m : ℝ))]
  rw [hmid]
  rw [abs_le]
  constructor <;> nlinarith


/-- The quadratic polynomial in the centered numerator, on the scale y=qd. -/
def scalarStableParabola (m T r : ℕ) (y : ℝ) : ℝ :=
  (T : ℝ) * (r : ℝ) * ((m : ℝ) - (r : ℝ)) * y -
    (scalarVarianceNumerator m T r : ℝ) / 2 * y ^ 2

private theorem scalar_cubic_uniform_bound (T j : ℕ) (d : ℝ)
    (hj : j ≤ T) (hd : |d| ≤ 1) :
    |scalarCubicRemainder j d| ≤
      (T : ℝ) ^ 3 * (2 : ℝ) ^ T * |d| ^ 3 := by
  have hc : (j : ℝ) ^ 3 * (2 : ℝ) ^ j ≤
      (T : ℝ) ^ 3 * (2 : ℝ) ^ T := by
    gcongr; norm_num
  exact (scalar_cubic_remainder_bound j d hd).trans
    (mul_le_mul_of_nonneg_right hc (by positivity))


private theorem scalar_weighted_cubic_error_bound
    (M R Q C A B u v w d : ℝ)
    (hM : 0 ≤ M) (hR : 0 ≤ R) (hRM : R ≤ M)
    (hQ : 1 ≤ Q) (hC : 0 ≤ C) (hd : 0 ≤ d) (hqd : Q * d ≤ 1)
    (hA : 0 ≤ A) (hB : 0 ≤ B) (hAB : A + B = M * Q + R)
    (hu : |u| ≤ C * d ^ 3) (hv : |v| ≤ C * d ^ 3)
    (hw : |w| ≤ C * d ^ 3) :
    |M * (A * u + B * v) - (M * Q + R) * R * w| ≤
      4 * M ^ 2 * C / Q ^ 2 := by
  have hQpos : 0 < Q := by linarith
  have hN : 0 ≤ M * Q + R := by positivity
  have hNle : M * Q + R ≤ 2 * M * Q := by
    nlinarith [mul_nonneg hM (sub_nonneg.mpr hQ)]
  have hMR : M + R ≤ 2 * M := by linarith
  have hS : |A * u + B * v| ≤ (A + B) * C * d ^ 3 := by
    calc
      _ ≤ A * |u| + B * |v| := by
        simpa only [abs_mul, abs_of_nonneg hA, abs_of_nonneg hB] using
          (abs_add_le (A * u) (B * v))
      _ ≤ (A + B) * C * d ^ 3 := by
        nlinarith [mul_le_mul_of_nonneg_left hu hA,
          mul_le_mul_of_nonneg_left hv hB]
  have hW : |(M * Q + R) * R * w| ≤
      (M * Q + R) * R * C * d ^ 3 := by
    rw [abs_mul, abs_mul, abs_of_nonneg hN, abs_of_nonneg hR]
    nlinarith [mul_le_mul_of_nonneg_left hw (mul_nonneg hN hR)]
  have htotal : |M * (A * u + B * v) - (M * Q + R) * R * w| ≤
      (M * Q + R) * (M + R) * C * d ^ 3 := by
    have h : |M * (A * u + B * v) - (M * Q + R) * R * w| ≤
        |M * (A * u + B * v)| + |(M * Q + R) * R * w| := by
      convert abs_add_le (M * (A * u + B * v)) (-((M * Q + R) * R * w)) using 1; simp
    rw [abs_mul, abs_of_nonneg hM] at h
    rw [hAB] at hS
    nlinarith [mul_le_mul_of_nonneg_left hS hM, hW]
  have hcoef : (M * Q + R) * (M + R) ≤ 4 * M ^ 2 * Q := by
    calc
      _ ≤ (2 * M * Q) * (2 * M) := by gcongr
      _ = _ := by ring
  have hcube : Q ^ 3 * d ^ 3 ≤ 1 := by
    calc
      _ = (Q * d) ^ 3 := by ring
      _ ≤ 1 ^ 3 := by gcongr
      _ = 1 := by ring
  have hcoef' := mul_le_mul_of_nonneg_right hcoef (by positivity : 0 ≤ C * d ^ 3)
  have hcoef'' := mul_le_mul_of_nonneg_right hcoef' (sq_nonneg Q)
  have hcube' := mul_le_mul_of_nonneg_left hcube
    (by positivity : 0 ≤ 4 * M ^ 2 * C)
  apply htotal.trans
  apply (le_div_iff₀ (sq_pos_of_pos hQpos)).2
  nlinarith [hcoef'', hcube']


/-- All three cubic terms in the centered numerator have one uniform
q^{-2} estimate on the reciprocal interval. -/
theorem finite_gh_centered_cubic_error_bound {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2 * m * T ≤ q) (d : ℝ)
    (hd : 0 ≤ d) (hd1 : d ≤ 1) (hqd : (q : ℝ) * d ≤ 1) :
    |(m : ℝ) *
        ((finiteGHA m T r q : ℝ) *
            scalarCubicRemainder (layerIndex m T r) d +
          (finiteGHB m T r q : ℝ) *
            scalarCubicRemainder (layerIndex m T r + 1) d) -
      ((m : ℝ) * (q : ℝ) + (r : ℝ)) * (r : ℝ) *
        scalarCubicRemainder T d| ≤
      4 * (m : ℝ) ^ 2 * (T : ℝ) ^ 3 * (2 : ℝ) ^ T / (q : ℝ) ^ 2 := by
  have hq0 : 0 < q := lt_of_lt_of_le (by positivity : 0 < 2*m*T) hq
  have hmass : (finiteGHA m T r q : ℝ) + (finiteGHB m T r q : ℝ) =
      (m : ℝ) * (q : ℝ) + (r : ℝ) := by
    have hs := finite_gh_mass_sum (T := T) (r := r) (by omega : 0 < m) hq0
    unfold finiteGHN at hs
    exact_mod_cast hs
  have hk : layerIndex m T r + 1 ≤ T :=
    Nat.succ_le_of_lt (layer_index_lt (by omega : 0 < m) (by omega : 0 < T) hrm)
  have hdabs : |d| ≤ 1 := by rw [abs_of_nonneg hd]; exact hd1
  have hrem (j : ℕ) (hj : j ≤ T) :
      |scalarCubicRemainder j d| ≤
        (T : ℝ) ^ 3 * (2 : ℝ) ^ T * d ^ 3 := by
    simpa only [abs_of_nonneg hd] using
      scalar_cubic_uniform_bound T j d hj hdabs
  have hqone : (1 : ℝ) ≤ (q : ℝ) := by exact_mod_cast (show 1 ≤ q by omega)
  have hrM : (r : ℝ) ≤ (m : ℝ) := by exact_mod_cast hrm.le
  simpa only [mul_assoc] using scalar_weighted_cubic_error_bound
    (m : ℝ) (r : ℝ) (q : ℝ)
    ((T : ℝ) ^ 3 * (2 : ℝ) ^ T)
    (finiteGHA m T r q : ℝ) (finiteGHB m T r q : ℝ)
    (scalarCubicRemainder (layerIndex m T r) d)
    (scalarCubicRemainder (layerIndex m T r + 1) d)
    (scalarCubicRemainder T d) d
    (by positivity) (by positivity) hrM hqone (by positivity) hd hqd
    (by positivity) (by positivity) hmass
    (hrem _ (by omega)) (hrem _ hk) (hrem _ le_rfl)


/-- Uniform second-order approximation of the centered numerator at y/q.
The estimate is independent of root stationarity. -/
theorem finite_gh_centered_numerator_error {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2 * m * T ≤ q) (y : ℝ) (hy0 : 0 ≤ y) (hy1 : y ≤ 1) :
    |scalarStableCenteredNumerator m T r q (y / (q : ℝ)) -
      scalarStableParabola m T r y / (q : ℝ)| ≤
        6 * (m : ℝ) ^ 2 * (T : ℝ) ^ 3 * (2 : ℝ) ^ T /
          (q : ℝ) ^ 2 := by
  let d : ℝ := y / (q : ℝ)
  let cub : ℝ := (m : ℝ) *
        ((finiteGHA m T r q : ℝ) *
            scalarCubicRemainder (layerIndex m T r) d +
          (finiteGHB m T r q : ℝ) *
            scalarCubicRemainder (layerIndex m T r + 1) d) -
      ((m : ℝ) * (q : ℝ) + (r : ℝ)) * (r : ℝ) *
        scalarCubicRemainder T d
  have hq0 : 0 < q := lt_of_lt_of_le (by positivity : 0 < 2*m*T) hq
  have hQ : (0 : ℝ) < (q : ℝ) := by exact_mod_cast hq0
  have hQne : (q : ℝ) ≠ 0 := ne_of_gt hQ
  have hQ1 : (1 : ℝ) ≤ (q : ℝ) := by exact_mod_cast (show 1 ≤ q by omega)
  have hd0 : 0 ≤ d := div_nonneg hy0 hQ.le
  have hd1 : d ≤ 1 := by
    dsimp [d]
    exact (div_le_iff₀ hQ).2 (by linarith)
  have hqd : (q : ℝ) * d ≤ 1 := by
    dsimp [d]
    calc
      (q : ℝ) * (y / (q : ℝ)) = (y / (q : ℝ)) * (q : ℝ) := by ring
      _ = y := div_mul_cancel₀ y hQne
      _ ≤ 1 := hy1
  have hqd2 : (q : ℝ) ^ 2 * d ^ 2 ≤ 1 := by
    have hqd0 : 0 ≤ (q : ℝ) * d := mul_nonneg hQ.le hd0
    have hprod := mul_nonneg (sub_nonneg.mpr hqd)
      (by linarith : 0 ≤ 1 + (q : ℝ) * d)
    nlinarith
  have hidentity := finite_gh_centered_numerator_identity hm hT hr hrm hq d
  have hdelta : scalarStableCenteredNumerator m T r q d -
      scalarStableParabola m T r y / (q : ℝ) =
        scalarCarryQuadratic m T r * d ^ 2 + cub := by
    rw [hidentity]
    dsimp [scalarStableParabola, cub, d]
    field_simp [hQne]
    ring
  have hcarry := scalar_carry_quadratic_bound hm hT hr hrm
  have hcarry' : |scalarCarryQuadratic m T r * d ^ 2| ≤
      2 * (m : ℝ) ^ 2 * (T : ℝ) ^ 2 / (q : ℝ) ^ 2 := by
    have hmul : |scalarCarryQuadratic m T r * d ^ 2| =
        |scalarCarryQuadratic m T r| * d ^ 2 := by
      rw [abs_mul, abs_pow, abs_of_nonneg hd0]
    rw [hmul]
    have hfirst := mul_le_mul_of_nonneg_right hcarry (sq_nonneg d)
    have hscale := mul_le_mul_of_nonneg_left hqd2
      (by positivity : 0 ≤ 2 * (m : ℝ) ^ 2 * (T : ℝ) ^ 2)
    apply (le_div_iff₀ (sq_pos_of_pos hQ)).2
    nlinarith [mul_le_mul_of_nonneg_right hfirst (sq_nonneg (q : ℝ)), hscale]
  have hcub : |cub| ≤
      4 * (m : ℝ) ^ 2 * (T : ℝ) ^ 3 * (2 : ℝ) ^ T /
        (q : ℝ) ^ 2 :=
    finite_gh_centered_cubic_error_bound hm hT hr hrm hq d hd0 hd1 hqd
  have hT1 : (1 : ℝ) ≤ (T : ℝ) := by exact_mod_cast (show 1 ≤ T by omega)
  have hp : (1 : ℝ) ≤ (2 : ℝ) ^ T := one_le_pow₀ (by norm_num)
  have hTC : (T : ℝ) ^ 2 ≤ (T : ℝ) ^ 3 * (2 : ℝ) ^ T := by
    have h1 : (T : ℝ) ^ 2 ≤ (T : ℝ) ^ 3 := by nlinarith [sq_nonneg (T : ℝ)]
    have h2 := mul_nonneg (sub_nonneg.mpr hp)
      (by positivity : 0 ≤ (T : ℝ) ^ 3)
    nlinarith
  change |scalarStableCenteredNumerator m T r q d -
    scalarStableParabola m T r y / (q : ℝ)| ≤ _
  rw [hdelta]
  have htri : |scalarCarryQuadratic m T r * d ^ 2 + cub| ≤
      |scalarCarryQuadratic m T r * d ^ 2| + |cub| := abs_add_le _ _
  have hcoef := mul_le_mul_of_nonneg_left hTC
    (by positivity : 0 ≤ 2 * (m : ℝ) ^ 2)
  have hcoefQ := div_le_div_of_nonneg_right hcoef (sq_nonneg (q : ℝ))
  calc
    _ ≤ |scalarCarryQuadratic m T r * d ^ 2| + |cub| := htri
    _ ≤ 2 * (m : ℝ) ^ 2 * (T : ℝ) ^ 2 / (q : ℝ) ^ 2 +
        4 * (m : ℝ) ^ 2 * (T : ℝ) ^ 3 * (2 : ℝ) ^ T / (q : ℝ) ^ 2 :=
      add_le_add hcarry' hcub
    _ ≤ 2 * (m : ℝ) ^ 2 * ((T : ℝ) ^ 3 * (2 : ℝ) ^ T) / (q : ℝ) ^ 2 +
        4 * (m : ℝ) ^ 2 * (T : ℝ) ^ 3 * (2 : ℝ) ^ T / (q : ℝ) ^ 2 :=
      add_le_add_left hcoefQ _
    _ = _ := by ring


/-- Exact centered quotient comparison with the denominator perturbation. -/
private theorem scalar_centered_quotient_algebra
    (M Q N P Delta : ℝ) (hM : 0 < M) (hQ : 0 < Q)
    (hDelta : 0 ≤ Delta) :
    |N / (M ^ 2 + Delta) - P / (M ^ 2 * Q)| ≤
      |N - P / Q| / M ^ 2 + |N| * Delta / M ^ 4 := by
  have hM2 : 0 < M ^ 2 := sq_pos_of_pos hM
  have hM4 : 0 < M ^ 4 := pow_pos hM _
  have hD : 0 < M ^ 2 + Delta := by linarith
  have hden : 0 < M ^ 2 * (M ^ 2 + Delta) := mul_pos hM2 hD
  have heq : N / (M ^ 2 + Delta) - P / (M ^ 2 * Q) =
      (N - P / Q) / M ^ 2 -
        N * Delta / (M ^ 2 * (M ^ 2 + Delta)) := by
    field_simp
    ring
  have htri : |(N - P / Q) / M ^ 2 -
        N * Delta / (M ^ 2 * (M ^ 2 + Delta))| ≤
      |(N - P / Q) / M ^ 2| +
        |N * Delta / (M ^ 2 * (M ^ 2 + Delta))| := by
    convert abs_add_le ((N - P / Q) / M ^ 2)
      (-(N * Delta / (M ^ 2 * (M ^ 2 + Delta)))) using 1; simp
  have hdenle : M ^ 4 ≤ M ^ 2 * (M ^ 2 + Delta) := by
    nlinarith [mul_nonneg (sq_nonneg M) hDelta]
  have hnum : 0 ≤ |N| * Delta := mul_nonneg (abs_nonneg _) hDelta
  have hfrac : |N| * Delta / (M ^ 2 * (M ^ 2 + Delta)) ≤
      |N| * Delta / M ^ 4 := by
    apply (div_le_div_iff₀ hden hM4).2
    nlinarith [mul_nonneg hnum (sub_nonneg.mpr hdenle)]
  rw [heq]
  calc
    _ ≤ |(N - P / Q) / M ^ 2| +
        |N * Delta / (M ^ 2 * (M ^ 2 + Delta))| := htri
    _ = |N - P / Q| / M ^ 2 +
        |N| * Delta / (M ^ 2 * (M ^ 2 + Delta)) := by
      rw [abs_div, abs_div, abs_mul, abs_of_nonneg hM2.le,
        abs_of_nonneg hden.le, abs_of_nonneg hDelta]
    _ ≤ _ := add_le_add (le_refl _) hfrac

/-- The centered quadratic numerator stays bounded on the unit interval. -/
theorem scalar_stable_parabola_bound {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (y : ℝ) (hy0 : 0 ≤ y) (hy1 : y ≤ 1) :
    |scalarStableParabola m T r y| ≤ (m : ℝ) ^ 2 * (T : ℝ) ^ 2 := by
  let M : ℝ := m
  let TT : ℝ := T
  let R : ℝ := r
  let V : ℝ := scalarVarianceNumerator m T r
  let C : ℝ := TT * R * (M - R)
  let A : ℝ := M ^ 2 * TT ^ 2
  have hM : 0 ≤ M := by dsimp [M]; positivity
  have hTT : 1 ≤ TT := by dsimp [TT]; exact_mod_cast (show 1 ≤ T by omega)
  have hR : 0 ≤ R := by dsimp [R]; positivity
  have hRM : R ≤ M := by dsimp [R, M]; exact_mod_cast hrm.le
  have hV : 0 ≤ V := by
    dsimp [V]
    exact_mod_cast (le_of_lt (scalar_variance_numerator_pos (by omega) hT hr hrm))
  have hVle : V ≤ A := scalar_variance_numerator_le_m2T2 hm hT hr hrm
  have hC : 0 ≤ C := by dsimp [C]; positivity
  have hCle : C ≤ A := by
    have hp : R * (M - R) ≤ M ^ 2 := by nlinarith [sq_nonneg R]
    have hp' := mul_le_mul_of_nonneg_left hp (by linarith : 0 ≤ TT)
    have ht : TT ≤ TT ^ 2 := by nlinarith
    have ht' := mul_le_mul_of_nonneg_left ht (sq_nonneg M)
    dsimp [C, A]
    nlinarith
  have hy2 : y ^ 2 ≤ 1 := by nlinarith [mul_nonneg hy0 (sub_nonneg.mpr hy1)]
  have hCy : C * y ≤ A := by
    nlinarith [mul_nonneg hC (sub_nonneg.mpr hy1)]
  have hVy : V * y ^ 2 ≤ A := by
    nlinarith [mul_nonneg hV (sub_nonneg.mpr hy2)]
  dsimp [scalarStableParabola]
  rw [abs_le]
  dsimp [C, V, A] at *
  constructor <;> nlinarith

private theorem scalar_centered_quotient_numeric
    (M TT Q N P Delta Pow : ℝ)
    (hM : 1 ≤ M) (hTT : 1 ≤ TT) (hQ : 1 ≤ Q) (hPow : 1 ≤ Pow)
    (hNerr : |N - P / Q| ≤ 6 * M ^ 2 * TT ^ 3 * Pow / Q ^ 2)
    (hP : |P| ≤ M ^ 2 * TT ^ 2)
    (hDelta0 : 0 ≤ Delta)
    (hDelta : Delta ≤ M ^ 2 * TT * Pow / Q) :
    |N / (M ^ 2 + Delta) - P / (M ^ 2 * Q)| ≤
      14 * TT ^ 4 * Pow ^ 2 / Q ^ 2 := by
  have hMpos : 0 < M := by linarith
  have hQpos : 0 < Q := by linarith
  have hQ2pos : 0 < Q ^ 2 := sq_pos_of_pos hQpos
  have hM2pos : 0 < M ^ 2 := sq_pos_of_pos hMpos
  have hM4pos : 0 < M ^ 4 := pow_pos hMpos _
  have hTP : TT ^ 2 ≤ TT ^ 3 * Pow := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hTT) (sq_nonneg TT),
      mul_nonneg (sub_nonneg.mpr hPow) (by positivity : 0 ≤ TT ^ 3)]
  have hInv : 1 / Q ^ 2 ≤ 1 / Q := by
    apply (div_le_div_iff₀ hQ2pos hQpos).2
    nlinarith
  have hPQ : |P / Q| ≤ M ^ 2 * TT ^ 2 / Q := by
    rw [abs_div, abs_of_pos hQpos]
    exact div_le_div_of_nonneg_right hP hQpos.le
  have hNerr' : 6 * M ^ 2 * TT ^ 3 * Pow / Q ^ 2 ≤
      6 * M ^ 2 * TT ^ 3 * Pow / Q := by
    have hc : 0 ≤ 6 * M ^ 2 * TT ^ 3 * Pow := by positivity
    simpa only [div_eq_mul_inv, one_mul] using mul_le_mul_of_nonneg_left hInv hc
  have hP' : M ^ 2 * TT ^ 2 / Q ≤ M ^ 2 * TT ^ 3 * Pow / Q := by
    apply div_le_div_of_nonneg_right _ hQpos.le
    nlinarith [mul_le_mul_of_nonneg_left hTP (sq_nonneg M)]
  have hN : |N| ≤ 7 * M ^ 2 * TT ^ 3 * Pow / Q := by
    calc
      |N| = |(N - P / Q) + P / Q| := by ring
      _ ≤ |N - P / Q| + |P / Q| := abs_add_le _ _
      _ ≤ 6 * M ^ 2 * TT ^ 3 * Pow / Q ^ 2 +
          M ^ 2 * TT ^ 2 / Q := add_le_add hNerr hPQ
      _ ≤ 6 * M ^ 2 * TT ^ 3 * Pow / Q +
          M ^ 2 * TT ^ 3 * Pow / Q := add_le_add hNerr' hP'
      _ = _ := by ring
  have hNterm : |N - P / Q| / M ^ 2 ≤
      6 * TT ^ 3 * Pow / Q ^ 2 := by
    calc
      _ ≤ (6 * M ^ 2 * TT ^ 3 * Pow / Q ^ 2) / M ^ 2 :=
        div_le_div_of_nonneg_right hNerr hM2pos.le
      _ = _ := by field_simp [ne_of_gt hMpos, ne_of_gt hQpos]
  have hDterm : |N| * Delta / M ^ 4 ≤
      7 * TT ^ 4 * Pow ^ 2 / Q ^ 2 := by
    calc
      _ ≤ (7 * M ^ 2 * TT ^ 3 * Pow / Q) *
          (M ^ 2 * TT * Pow / Q) / M ^ 4 := by
            gcongr
      _ = _ := by field_simp [ne_of_gt hMpos, ne_of_gt hQpos]
  have hTP' : TT ^ 3 * Pow ≤ TT ^ 4 * Pow ^ 2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hTT) (by positivity : 0 ≤ TT ^ 3 * Pow),
      mul_nonneg (sub_nonneg.mpr hPow) (by positivity : 0 ≤ TT ^ 4 * Pow)]
  have hsum : 6 * TT ^ 3 * Pow / Q ^ 2 +
      7 * TT ^ 4 * Pow ^ 2 / Q ^ 2 ≤
        14 * TT ^ 4 * Pow ^ 2 / Q ^ 2 := by
    have hfirst : 6 * TT ^ 3 * Pow / Q ^ 2 ≤
        6 * TT ^ 4 * Pow ^ 2 / Q ^ 2 := by
      apply div_le_div_of_nonneg_right _ hQ2pos.le
      nlinarith [mul_le_mul_of_nonneg_left hTP' (by norm_num : (0 : ℝ) ≤ 6)]
    have hpositive : 0 ≤ TT ^ 4 * Pow ^ 2 / Q ^ 2 := by positivity
    linear_combination hfirst + hpositive
  calc
    _ ≤ |N - P / Q| / M ^ 2 + |N| * Delta / M ^ 4 :=
      scalar_centered_quotient_algebra M Q N P Delta hMpos hQpos hDelta0
    _ ≤ 6 * TT ^ 3 * Pow / Q ^ 2 +
        7 * TT ^ 4 * Pow ^ 2 / Q ^ 2 := add_le_add hNterm hDterm
    _ ≤ _ := hsum

private theorem scalar_centered_quotient_identity
    (M R Q S D N : ℝ) (hM : M ≠ 0) (hD : D ≠ 0)
    (hN : N = M * S - (M * Q + R) * D) :
    S / D - Q - R / M = N / (M * D) := by
  rw [hN]
  field_simp [hM, hD]
  ring

/-- The stable GH quotient has a uniform second-order approximation on
the full reciprocal interval, without a root hypothesis. -/
theorem finite_gh_centered_quotient_error {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2 * m * T ≤ q) (y : ℝ) (hy0 : 0 ≤ y) (hy1 : y ≤ 1) :
    |finiteGHScalar m T r q (1 + y / (q : ℝ)) -
        (q : ℝ) - (r : ℝ) / (m : ℝ) -
        scalarStableParabola m T r y /
          ((m : ℝ) ^ 2 * (q : ℝ))| ≤
      14 * (T : ℝ) ^ 4 * (4 : ℝ) ^ T / (q : ℝ) ^ 2 := by
  let M : ℝ := m
  let TT : ℝ := T
  let R : ℝ := r
  let Q : ℝ := q
  let d : ℝ := y / Q
  let z : ℝ := 1 + d
  let S : ℝ := (finiteGHA m T r q : ℝ) * z ^ (layerIndex m T r) +
    (finiteGHB m T r q : ℝ) * z ^ (layerIndex m T r + 1)
  let D : ℝ := ((m-r : ℕ) : ℝ) + R * z ^ T
  let N : ℝ := scalarStableCenteredNumerator m T r q d
  let P : ℝ := scalarStableParabola m T r y
  let Delta : ℝ := M * R * (z ^ T - 1)
  let Pow : ℝ := (2 : ℝ) ^ T
  have hM : 1 ≤ M := by dsimp [M]; exact_mod_cast (show 1 ≤ m by omega)
  have hTT : 1 ≤ TT := by dsimp [TT]; exact_mod_cast (show 1 ≤ T by omega)
  have hQnat : 0 < q := lt_of_lt_of_le (by positivity : 0 < 2 * m * T) hq
  have hQ : 1 ≤ Q := by dsimp [Q]; exact_mod_cast (show 1 ≤ q by omega)
  have hMpos : 0 < M := by linarith
  have hQpos : 0 < Q := by linarith
  have hMne : M ≠ 0 := ne_of_gt hMpos
  have hQne : Q ≠ 0 := ne_of_gt hQpos
  have hR0 : 0 ≤ R := by dsimp [R]; positivity
  have hRM : R ≤ M := by dsimp [R, M]; exact_mod_cast hrm.le
  have hPow : 1 ≤ Pow := by dsimp [Pow]; exact one_le_pow₀ (by norm_num)
  have hd0 : 0 ≤ d := div_nonneg hy0 hQpos.le
  have hdQ : d ≤ 1 / Q := div_le_div_of_nonneg_right hy1 hQpos.le
  have hd1 : d ≤ 1 := by
    have hInv : 1 / Q ≤ 1 := (div_le_iff₀ hQpos).2 (by linarith)
    linarith
  have hz1 : 1 ≤ z := by dsimp [z]; linarith
  have hz2 : z ≤ 2 := by dsimp [z]; linarith
  have hpower0 : 0 ≤ z ^ T - 1 := by
    have hp : 1 ≤ z ^ T := one_le_pow₀ hz1
    linarith
  have hpower : z ^ T - 1 ≤ TT * Pow * d := by
    simpa only [z, TT, Pow, sub_add_cancel] using
      gh_root_power_difference_bound z T hz1 hz2
  have hDelta0 : 0 ≤ Delta := by dsimp [Delta]; positivity
  have hDelta : Delta ≤ M ^ 2 * TT * Pow / Q := by
    have hMR : M * R ≤ M ^ 2 := by nlinarith
    dsimp [Delta]
    calc
      M * R * (z ^ T - 1) ≤ M * R * (TT * Pow * d) :=
        mul_le_mul_of_nonneg_left hpower (mul_nonneg hMpos.le hR0)
      _ ≤ M ^ 2 * (TT * Pow * (1 / Q)) := by gcongr
      _ = M ^ 2 * TT * Pow / Q := by ring
  have hDprod : M * D = M ^ 2 + Delta := by
    dsimp [D, Delta]
    rw [Nat.cast_sub hrm.le]
    ring
  have hDpos : 0 < D := by
    have hMDpos : 0 < M ^ 2 + Delta := by positivity
    nlinarith [hDprod]
  have hNid : N = M * S - (M * Q + R) * D := by
    dsimp [N, M, Q, R, S, D, scalarStableCenteredNumerator, z]
    rw [Nat.cast_sub hrm.le]
  have hscalar : finiteGHScalar m T r q z - Q - R / M =
      N / (M ^ 2 + Delta) := by
    have hk := finite_gh_index_stabilizes hm hT hr hrm hq
    have hsource : finiteGHScalar m T r q z = S / D := by
      unfold finiteGHScalar
      rw [hk]
    rw [hsource, ← hDprod]
    exact scalar_centered_quotient_identity M R Q S D N hMne
      (ne_of_gt hDpos) hNid
  have hNerr : |N - P / Q| ≤ 6 * M ^ 2 * TT ^ 3 * Pow / Q ^ 2 :=
    finite_gh_centered_numerator_error hm hT hr hrm hq y hy0 hy1
  have hP : |P| ≤ M ^ 2 * TT ^ 2 :=
    scalar_stable_parabola_bound hm hT hr hrm y hy0 hy1
  have hnum := scalar_centered_quotient_numeric M TT Q N P Delta Pow
    hM hTT hQ hPow hNerr hP hDelta0 hDelta
  have hPow4 : Pow ^ 2 = (4 : ℝ) ^ T := by
    dsimp [Pow]
    calc
      ((2 : ℝ) ^ T) ^ 2 = ((2 : ℝ) ^ T) * ((2 : ℝ) ^ T) := by ring
      _ = ((2 : ℝ) * (2 : ℝ)) ^ T := (mul_pow _ _ _).symm
      _ = (4 : ℝ) ^ T := by norm_num
  change |finiteGHScalar m T r q z - Q - R / M - P / (M ^ 2 * Q)| ≤
    14 * TT ^ 4 * (4 : ℝ) ^ T / Q ^ 2
  rw [hscalar, ← hPow4]
  exact hnum

end DegreeSix.GeneralTensor

import DegreeSix.GeneralTensorScalarCubicRemainder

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
    gcongr <;> norm_num
  exact (scalar_cubic_remainder_bound j d hd).trans
    (mul_le_mul_of_nonneg_right hc (by positivity))

end DegreeSix.GeneralTensor

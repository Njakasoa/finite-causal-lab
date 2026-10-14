import DegreeSix.GeneralTensorProfileResidualBound
import DegreeSix.GeneralTensorEventualNearMinimizers
import DegreeSix.GeneralTensorGHRootEstimates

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
  cases v <;> simp only [Bool.false_eq_true, Bool.not_false, ite_false,
    Bool.true_eq_true, ite_true, finiteGHLowerDegree, finiteGHUpperDegree] <;>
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
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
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
      Bool.true_eq_true, ite_true]
    rw [hp]
    simpa only [finiteGHScalar, hp] using
      high_gh_weighted_algebra (T : ℝ) (finiteGHK m T r q : ℝ)
        ((m-r : ℕ) : ℝ) (r : ℝ) (finiteGHA m T r q : ℝ)
        (finiteGHB m T r q : ℝ) z (z ^ (finiteGHK m T r q)) (z ^ T)
        hTne hrne (ne_of_gt hD) hs

end DegreeSix.GeneralTensor

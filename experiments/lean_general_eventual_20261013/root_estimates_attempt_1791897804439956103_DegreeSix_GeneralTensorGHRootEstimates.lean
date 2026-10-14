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
    apply (eq_div_iff (ne_of_gt hD)).mpr
    nlinarith [congrArg (fun v : ℝ => z ^ k * v) hs]
  · rw [hpow]
    apply (eq_div_iff (ne_of_gt hD)).mpr
    nlinarith [congrArg (fun v : ℝ => z ^ k * v) hs]

end DegreeSix.GeneralTensor

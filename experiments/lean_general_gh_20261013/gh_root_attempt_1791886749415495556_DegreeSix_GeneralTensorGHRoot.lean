import DegreeSix.GeneralTensorScalarReference
import Mathlib.Topology.Order.IntermediateValue

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor

/-- The GH.4 stationarity polynomial. The six parameters are natural counts;
all arithmetic in the value, except the exponent `T`, is over the reals. -/
def ghStationarity (T k l r a b : ℕ) (z : ℝ) : ℝ :=
  (l : ℝ) * ((k : ℝ) * (a : ℝ) + ((k : ℝ) + 1) * (b : ℝ) * z) -
    (r : ℝ) * z ^ T *
      (((T : ℝ) - (k : ℝ)) * (a : ℝ) +
        ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ) * z)

/-- An explicit endpoint beyond every positive GH.4 root under the natural
two-layer mass assumptions. This also covers `k=0`, `k=T-1`, and `b=0`. -/
private theorem gh_stationarity_negative_at_bound
    (T k l r a b : ℕ) (hT : 2 ≤ T) (hk : k < T)
    (hl : 0 < l) (hr : 0 < r) (ha : 0 < a) :
    ghStationarity T k l r a b
      (1 + (l : ℝ) * (T : ℝ) * ((a : ℝ) + (b : ℝ))) < 0 := by
  let C : ℝ := (l : ℝ) * (T : ℝ) * ((a : ℝ) + (b : ℝ))
  let M : ℝ := 1 + C
  have hL : 0 ≤ (l : ℝ) := Nat.cast_nonneg _
  have hR : 0 ≤ (r : ℝ) := Nat.cast_nonneg _
  have hA : 0 ≤ (a : ℝ) := Nat.cast_nonneg _
  have hB : 0 ≤ (b : ℝ) := Nat.cast_nonneg _
  have hTT : 0 ≤ (T : ℝ) := Nat.cast_nonneg _
  have hK : 0 ≤ (k : ℝ) := Nat.cast_nonneg _
  have hC : 0 ≤ C := by dsimp [C]; positivity
  have hM : 1 ≤ M := by dsimp [M]; linarith
  have hM0 : 0 ≤ M := by linarith
  have hKT : (k : ℝ) ≤ (T : ℝ) := by exact_mod_cast hk.le
  have hK1T : (k : ℝ) + 1 ≤ (T : ℝ) := by
    exact_mod_cast Nat.succ_le_of_lt hk
  have hI : (a : ℝ) ≤
      ((T : ℝ) - (k : ℝ)) * (a : ℝ) +
        ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ) * M := by
    have hcoeff : 0 ≤ (T : ℝ) - (k : ℝ) - 1 := by linarith
    have h1 : 0 ≤ ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ) * M := by
      positivity
    nlinarith [mul_nonneg (by linarith : 0 ≤ (T : ℝ) - (k : ℝ) - 1) hA]
  have hLeft :
      (k : ℝ) * (a : ℝ) + ((k : ℝ) + 1) * (b : ℝ) * M ≤
        (T : ℝ) * ((a : ℝ) + (b : ℝ)) * M := by
    have hka : (k : ℝ) * (a : ℝ) ≤ (T : ℝ) * (a : ℝ) * M := by
      have h1 : (k : ℝ) * (a : ℝ) ≤ (T : ℝ) * (a : ℝ) := by
        nlinarith [mul_nonneg (by linarith : 0 ≤ (T : ℝ) - (k : ℝ)) hA]
      have h2 : (T : ℝ) * (a : ℝ) ≤ (T : ℝ) * (a : ℝ) * M := by
        nlinarith [mul_nonneg (by linarith : 0 ≤ M - 1)
          (mul_nonneg hTT hA)]
      exact h1.trans h2
    have hkb : ((k : ℝ) + 1) * (b : ℝ) * M ≤
        (T : ℝ) * (b : ℝ) * M := by
      nlinarith [mul_nonneg (by linarith : 0 ≤ (T : ℝ) - (k : ℝ) - 1)
        (mul_nonneg hB hM0)]
    nlinarith
  have hPow : M ^ 2 ≤ M ^ T := pow_le_pow_right₀ hM hT
  have hRight : (r : ℝ) * M ^ 2 * (a : ℝ) ≤
      (r : ℝ) * M ^ T *
        (((T : ℝ) - (k : ℝ)) * (a : ℝ) +
          ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ) * M) := by
    have h1 : (r : ℝ) * M ^ 2 * (a : ℝ) ≤
        (r : ℝ) * M ^ T * (a : ℝ) := by
      nlinarith [mul_nonneg (sub_nonneg.mpr hPow)
        (mul_nonneg hR hA)]
    have h2 : (r : ℝ) * M ^ T * (a : ℝ) ≤
        (r : ℝ) * M ^ T *
          (((T : ℝ) - (k : ℝ)) * (a : ℝ) +
            ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ) * M) := by
      exact mul_le_mul_of_nonneg_left hI
        (mul_nonneg hR (pow_nonneg hM0 T))
    exact h1.trans h2
  have hRA : 1 ≤ (r : ℝ) * (a : ℝ) := by
    have hp : 0 < r * a := Nat.mul_pos hr ha
    have hn : 1 ≤ r * a := by omega
    exact_mod_cast hn
  have hBound : ghStationarity T k l r a b M ≤
      C * M - (r : ℝ) * (a : ℝ) * M ^ 2 := by
    unfold ghStationarity
    dsimp [C]
    nlinarith [mul_le_mul_of_nonneg_left hLeft hL, hRight]
  have hNeg : C * M - (r : ℝ) * (a : ℝ) * M ^ 2 < 0 := by
    have hsq : 0 ≤ M ^ 2 := sq_nonneg M
    have hmore := mul_nonneg (by linarith : 0 ≤ (r : ℝ) * (a : ℝ) - 1) hsq
    dsimp [M] at *
    nlinarith
  change ghStationarity T k l r a b M < 0
  exact lt_of_le_of_lt hBound hNeg

/-- For the GH mass regime, a positive lower-layer mass and the positive
stationarity sign at `z=1` yield an interior root `z>1`. In particular
the boundary zero at `k=0` cannot be returned by the intermediate value
argument. -/
theorem gh_root_exists_gt_one (T k l r a b : ℕ)
    (hT : 2 ≤ T) (hk : k < T) (hl : 0 < l) (hr : 0 < r)
    (ha : 0 < a) (hOne : 0 < ghStationarity T k l r a b 1) :
    ∃ z : ℝ, 1 < z ∧ ghStationarity T k l r a b z = 0 := by
  let M : ℝ := 1 + (l : ℝ) * (T : ℝ) * ((a : ℝ) + (b : ℝ))
  have hM : 1 ≤ M := by
    have hC : 0 ≤ (l : ℝ) * (T : ℝ) * ((a : ℝ) + (b : ℝ)) := by positivity
    dsimp [M]
    linarith
  have hneg : ghStationarity T k l r a b M < 0 := by
    simpa only [M] using gh_stationarity_negative_at_bound T k l r a b hT hk hl hr ha
  have hc : ContinuousOn (ghStationarity T k l r a b) (Set.Icc 1 M) := by
    apply Continuous.continuousOn
    unfold ghStationarity
    fun_prop
  have hz : (0 : ℝ) ∈ Set.Icc
      (ghStationarity T k l r a b M)
      (ghStationarity T k l r a b 1) := ⟨hneg.le, hOne.le⟩
  obtain ⟨z, hzI, hz0⟩ := intermediate_value_Icc' hM hc hz
  refine ⟨z, ?_, hz0⟩
  have hne : z ≠ 1 := by
    intro he
    subst z
    linarith
  exact lt_of_le_of_ne hzI.1 (Ne.symm hne)

end DegreeSix.GeneralTensor

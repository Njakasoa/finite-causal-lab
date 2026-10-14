import DegreeSix.GeneralIGIntegralDegrees

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor

open DegreeSix.GeneralPopulation.IG

/-- Both finite layer masses are strictly positive at the standard stable
    IG threshold. This also covers a zero layer remainder and the outer
    layer indices. -/
theorem finite_layer_masses_positive {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2 * m * T ≤ q) :
    0 < finiteLowerMass m T r q ∧ 0 < finiteUpperMass m T r q := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hh : (layerRemainder m T r : ℝ) + 1 ≤ (m : ℝ) := by
    exact_mod_cast Nat.succ_le_of_lt (layer_remainder_lt hm0)
  have hk : (layerIndex m T r : ℝ) + 1 ≤ (T : ℝ) := by
    exact_mod_cast Nat.succ_le_of_lt (layer_index_lt hm0 hT0 hrm)
  have hq' : 2 * (m : ℝ) * (T : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq
  have hr' : (r : ℝ) ≤ (m : ℝ) := by exact_mod_cast hrm.le
  have hm' : 0 < (m : ℝ) := by exact_mod_cast hm0
  have hT' : 0 < (T : ℝ) := by exact_mod_cast hT0
  have hr'' : 0 < (r : ℝ) := by exact_mod_cast hr
  have hq0 : 0 ≤ (q : ℝ) := Nat.cast_nonneg _
  have hmul : (q : ℝ) ≤ ((m : ℝ) - (layerRemainder m T r : ℝ)) * (q : ℝ) := by
    nlinarith [mul_nonneg (by linarith : 0 ≤ (m : ℝ) - (layerRemainder m T r : ℝ) - 1) hq0]
  have hoff : -((r : ℝ) * (T : ℝ)) ≤
      (r : ℝ) * ((layerIndex m T r : ℝ) + 1 - (T : ℝ)) := by
    nlinarith [mul_nonneg (le_of_lt hr'')
      (by positivity : 0 ≤ (layerIndex m T r : ℝ) + 1)]
  have hrt : (r : ℝ) * (T : ℝ) ≤ (m : ℝ) * (T : ℝ) :=
    mul_le_mul_of_nonneg_right hr' (le_of_lt hT')
  constructor
  · unfold finiteLowerMass
    nlinarith [mul_pos hm' hT']
  · unfold finiteUpperMass
    apply add_pos_of_nonneg_of_pos
    · positivity
    · exact mul_pos hr'' (by linarith)

/-- Natural witnesses of the two strictly positive GH layer masses. -/
theorem finite_layer_masses_positive_natural {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2 * m * T ≤ q) :
    ∃ a b : ℕ, 0 < a ∧ 0 < b ∧
      (a : ℝ) = finiteLowerMass m T r q ∧
      (b : ℝ) = finiteUpperMass m T r q ∧
      (a : ℝ) + (b : ℝ) = (m : ℝ) * (q : ℝ) + (r : ℝ) ∧
      (layerIndex m T r : ℝ) * (a : ℝ) +
        ((layerIndex m T r : ℝ) + 1) * (b : ℝ) =
          (T : ℝ) * (r : ℝ) * ((q : ℝ) + 1) := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  obtain ⟨a, b, ha, hb⟩ :=
    finite_layer_masses_natural hm0 hT0 hr hrm hq
  obtain ⟨ha0, hb0⟩ := finite_layer_masses_positive hm hT hr hrm hq
  have ha0' : 0 < a := by exact_mod_cast (show (0 : ℝ) < (a : ℝ) by rw [ha]; exact ha0)
  have hb0' : 0 < b := by exact_mod_cast (show (0 : ℝ) < (b : ℝ) by rw [hb]; exact hb0)
  refine ⟨a, b, ha0', hb0', ha, hb, ?_, ?_⟩
  · rw [ha, hb]
    exact finite_layer_mass_sum m T r q
  · rw [ha, hb]
    exact finite_high_incidence_identity m T r q

end DegreeSix.GeneralTensor

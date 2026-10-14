import DegreeSix.GeneralCPProfiles
import DegreeSix.GeneralPopulationLabeled
import DegreeSix.GeneralPopulationExchange

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.PBFeasible
open scoped BigOperators
open DegreeSix.GeneralPopulation.IG
open DegreeSix.GeneralPopulation.Labeled
open DegreeSix.GeneralCP

/-- The actual two central layers: the lower layer has k high labels and
the upper layer has k+1 high labels. -/
def igAllowed (m T r : ℕ) (z : Fin 2 × (Fin T → Fin 2)) : Prop :=
  (∑ t, (z.2 t).val) = layerIndex m T r + z.1.val

theorem ig_allowed_mode_permutation {m T r : ℕ}
    (π : Equiv.Perm (Fin T)) (z : Fin 2 × (Fin T → Fin 2)) :
    igAllowed m T r (cellPermutation π z) ↔ igAllowed m T r z := by
  have hs : (∑ t, ((z.2 (π t)).val)) = ∑ t, (z.2 t).val :=
    Equiv.sum_comp π (fun t => (z.2 t).val)
  simpa only [igAllowed, cellPermutation, Equiv.coe_fn_mk] using
    (show (∑ t, ((z.2 (π t)).val)) = layerIndex m T r + z.1.val ↔
      (∑ t, (z.2 t).val) = layerIndex m T r + z.1.val by rw [hs])

/-- A sufficient common denominator for the lower slopes on both sides. -/
theorem side_slope0_integer_period {m T r : ℕ}
    (hT : 0 < T) (hr : 0 < r) (hrm : r < m) (c : Fin 2) :
    CP.IntegerValued ((T * lowSize m r * T * r : ℕ) * sideSlope m T r 0 c) := by
  obtain ⟨_, hl, hh⟩ := sufficient_degree_period hT hr hrm
  fin_cases c
  · simpa [sideSlope, mul_comm] using hl
  · simpa [sideSlope, mul_comm] using hh

theorem side_slope_integer_period {m T r : ℕ}
    (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (b c : Fin 2) :
    CP.IntegerValued ((T * lowSize m r * T * r : ℕ) * sideSlope m T r b c) := by
  fin_cases b
  · exact side_slope0_integer_period hT hr hrm c
  · obtain ⟨z, hz⟩ := side_slope0_integer_period hT hr hrm c
    refine ⟨(T * lowSize m r * T * r : ℤ) - z, ?_⟩
    have hs := side_slopes_sum hT hr hrm c
    have he : ((T * lowSize m r * T * r : ℕ) : ℝ) * sideSlope m T r 1 c =
        ((T * lowSize m r * T * r : ℕ) : ℝ) -
          ((T * lowSize m r * T * r : ℕ) : ℝ) * sideSlope m T r 0 c := by
      nlinarith [hs]
    change (((T * lowSize m r * T * r : ℕ) : ℤ) - z : ℝ) =
      ((T * lowSize m r * T * r : ℕ) : ℝ) * sideSlope m T r 1 c
    calc
      _ = ((T * lowSize m r * T * r : ℕ) : ℝ) - (z : ℝ) := by push_cast; ring
      _ = _ := by rw [hz]; linarith [he]

/-- Typed margins can be summed without replacing the actual side table. -/
theorem side_slope_row_sum {m T r : ℕ} (hrm : r < m)
    (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = r)
    (b : Fin 2) (t : Fin T) :
    (∑ i, sideSlope m T r b (side t i)) =
      (lowSize m r : ℝ) * sideSlope m T r b 0 +
      (r : ℝ) * sideSlope m T r b 1 := by
  calc
    _ = ∑ i, if side t i = 1 then sideSlope m T r b 1
        else sideSlope m T r b 0 := by
      apply Finset.sum_congr rfl
      intro i _
      generalize side t i = c
      fin_cases c <;> simp
    _ = (m : ℝ) * sideSlope m T r b 0 +
        (r : ℝ) * (sideSlope m T r b 1 - sideSlope m T r b 0) :=
      typed_constant_sum (side t) (hside t) _ _
    _ = _ := by rw [low_size_real hrm]; ring

/-- The exact number of high incidences supplies the high moment of either slope. -/
theorem side_slope_high_sum {m T r : ℕ}
    (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = r) (b : Fin 2) :
    (∑ t, ∑ i, if side t i = 1 then sideSlope m T r b (side t i) else 0) =
      (T : ℝ) * (r : ℝ) * sideSlope m T r b 1 := by
  have ht (t : Fin T) :
      (∑ i, if side t i = 1 then sideSlope m T r b (side t i) else 0) =
        (r : ℝ) * sideSlope m T r b 1 := by
    calc
      _ = ∑ i, if side t i = 1 then sideSlope m T r b 1 else 0 := by
        apply Finset.sum_congr rfl
        intro i _
        generalize side t i = c
        fin_cases c <;> simp
      _ = _ := by
        simpa using (typed_constant_sum (side t) (hside t) 0
          (sideSlope m T r b 1))
  simp_rw [ht]
  simp [mul_assoc]

theorem lower_high_slope_mass {m T r : ℕ} (hT : 0 < T) (hr : 0 < r) :
    (T : ℝ) * (r : ℝ) * sideSlope m T r 0 1 =
      (layerIndex m T r : ℝ) *
        ((m : ℝ) - (layerRemainder m T r : ℝ)) := by
  have hne : (T : ℝ) * (r : ℝ) ≠ 0 := by positivity
  change (T : ℝ) * (r : ℝ) * highSlope0 m T r = _
  unfold highSlope0
  field_simp [hne]

theorem upper_high_slope_mass {m T r : ℕ} (hT : 0 < T) (hr : 0 < r) :
    (T : ℝ) * (r : ℝ) * sideSlope m T r 1 1 =
      ((layerIndex m T r : ℝ) + 1) * (layerRemainder m T r : ℝ) := by
  have hne : (T : ℝ) * (r : ℝ) ≠ 0 := by positivity
  change (T : ℝ) * (r : ℝ) * highSlope1 m T r = _
  unfold highSlope1
  field_simp [hne]

/-- The lower and upper slope tables have exactly the two required masses. -/
theorem side_slope_row_mass {m T r : ℕ}
    (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = r)
    (b : Fin 2) (t : Fin T) :
    (∑ i, sideSlope m T r b (side t i)) =
      if b = 0 then (m : ℝ) - (layerRemainder m T r : ℝ)
      else (layerRemainder m T r : ℝ) := by
  rw [side_slope_row_sum hrm side hside]
  fin_cases b
  · simpa [sideSlope] using lower_layer_mass hT hr hrm
  · simpa [sideSlope] using upper_layer_mass hT hr hrm

/-- The high incidence moment of each slope table matches its layer mass. -/
theorem side_slope_high_mass {m T r : ℕ}
    (hT : 0 < T) (hr : 0 < r)
    (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = r)
    (b : Fin 2) :
    (∑ t, ∑ i, if side t i = 1 then sideSlope m T r b (side t i) else 0) =
      if b = 0 then
        (layerIndex m T r : ℝ) * ((m : ℝ) - (layerRemainder m T r : ℝ))
      else ((layerIndex m T r : ℝ) + 1) * (layerRemainder m T r : ℝ) := by
  rw [side_slope_high_sum side hside]
  fin_cases b
  · simpa using lower_high_slope_mass (m := m) hT hr
  · simpa using upper_high_slope_mass (m := m) hT hr

end DegreeSix.GeneralPopulation.PBFeasible

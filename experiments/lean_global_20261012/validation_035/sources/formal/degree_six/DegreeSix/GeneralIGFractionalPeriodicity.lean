import DegreeSix.GeneralPBCanonicalIdentification
import DegreeSix.GeneralIGIntegralDegrees

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.IG
open DegreeSix.GeneralPopulation.PBCanonical

theorem affine_difference_integer_of_residue {u v : ℝ} {P q q' : ℕ}
    (hperiod : CP.IntegerValued (u*(P : ℝ))) (hmod : q%P=q'%P) :
    CP.IntegerValued ((u*(q : ℝ)+v)-(u*(q' : ℝ)+v)) := by
  let w : ℝ := v-(u*(q' : ℝ)+v)
  have hzero : CP.IntegerValued (u*(q' : ℝ)+w) := ⟨0,by dsimp [w]; push_cast; ring⟩
  have hseed : CP.IntegerValued (u*((q'%P : ℕ) : ℝ)+w) :=
    (CP.affine_integer_residue_iff hperiod rfl).mp hzero
  have h := (CP.affine_integer_residue_iff hperiod hmod).mpr hseed
  obtain ⟨z,hz⟩ := h
  refine ⟨z,?_⟩
  rw [hz]
  dsimp [w]
  ring

/-- The natural-floor remainder is a genuine fractional part only under
    the stated nonnegativity assumptions. Integer differences then force equality. -/
theorem degree_fraction_eq_of_integer_difference {x y : ℝ}
    (hx : 0≤x) (hy : 0≤y) (hi : CP.IntegerValued (x-y)) :
    degreeFraction x=degreeFraction y := by
  obtain ⟨z,hz⟩ := hi
  let w : ℤ := z-(degreeFloor x : ℤ)+(degreeFloor y : ℤ)
  have hw : (w : ℝ)=degreeFraction x-degreeFraction y := by
    dsimp [w,degreeFraction]
    push_cast
    rw [hz]
    ring
  have hfx := degree_fraction_bounds hx
  have hfy := degree_fraction_bounds hy
  have hlo : (-1 : ℝ)<(w : ℝ) := by rw [hw]; linarith [hfx.1,hfy.2]
  have hhi : (w : ℝ)<1 := by rw [hw]; linarith [hfx.2,hfy.1]
  have hlo' : (-1 : ℤ)<w := by exact_mod_cast hlo
  have hhi' : w<(1 : ℤ) := by exact_mod_cast hhi
  have hz' : w=0 := by omega
  rw [hz',Int.cast_zero] at hw
  linarith

/-- The canonical fractional data cannot depend on which sufficiently
    large CP seed was chosen in a fixed admissible slope-period class. -/
theorem relaxed_degree_fractions_residue {m T r P q q' : ℕ}
    (hm : 0<m) (hT : 0<T) (hr : 0<r) (hrm : r<m)
    (hq : 2*m*T≤q) (hq' : 2*m*T≤q')
    (hPL : CP.IntegerValued (lowSlope0 m T r*(P : ℝ)))
    (hPH : CP.IntegerValued (highSlope0 m T r*(P : ℝ)))
    (hmod : q%P=q'%P) :
    degreeFraction (relaxedLowDegree m T r q)=degreeFraction (relaxedLowDegree m T r q') ∧
      degreeFraction (relaxedHighDegree m T r q)=degreeFraction (relaxedHighDegree m T r q') := by
  have hn := relaxed_degrees_nonnegative hm hT hr hrm hq
  have hn' := relaxed_degrees_nonnegative hm hT hr hrm hq'
  constructor
  · apply degree_fraction_eq_of_integer_difference hn.1 hn'.1
    rw [relaxed_low_degree_affine hT hrm q,relaxed_low_degree_affine hT hrm q']
    exact affine_difference_integer_of_residue hPL hmod
  · apply degree_fraction_eq_of_integer_difference hn.2 hn'.2
    rw [relaxed_high_degree_affine hT hr q,relaxed_high_degree_affine hT hr q']
    exact affine_difference_integer_of_residue hPH hmod

theorem relaxed_degree_fractions_sufficient_period {m T r P q q' : ℕ}
    (hm : 0<m) (hT : 0<T) (hr : 0<r) (hrm : r<m)
    (hq : 2*m*T≤q) (hq' : 2*m*T≤q')
    (hPL : T*lowSize m r ∣ P) (hPH : T*r ∣ P) (hmod : q%P=q'%P) :
    degreeFraction (relaxedLowDegree m T r q)=degreeFraction (relaxedLowDegree m T r q') ∧
      degreeFraction (relaxedHighDegree m T r q)=degreeFraction (relaxedHighDegree m T r q') :=
  relaxed_degree_fractions_residue hm hT hr hrm hq hq'
    (low_slope_period_integer hT hrm hPL) (high_slope_period_integer hT hr hPH) hmod

end DegreeSix.GeneralPopulation.IG

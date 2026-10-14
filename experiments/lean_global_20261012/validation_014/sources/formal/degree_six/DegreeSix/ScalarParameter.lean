import DegreeSix.ScalarMaximum

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open DegreeSix.Coupling Filter
open scoped Topology

def scalarParameter (q : ℕ) : ℝ :=
  if hq : 6≤q then Classical.choose (scalar_root_exists (q := (q : ℝ)) (by exact_mod_cast hq))
  else 1

theorem scalar_parameter_spec (q : ℕ) (hq : 6≤q) :
    1<scalarParameter q ∧ scalarParameter q≤1+1/(q : ℝ) ∧
      scalarStationarity q (scalarParameter q)=0 := by
  unfold scalarParameter
  rw [dite_eq_left hq]
  exact Classical.choose_spec (scalar_root_exists (q := (q : ℝ)) (by exact_mod_cast hq))

theorem scalar_parameter_unique (q : ℕ) (hq : 6≤q) (t : ℝ) (ht : 0<t)
    (hS : scalarStationarity q t=0) : t=scalarParameter q := by
  have hs := scalar_parameter_spec q hq
  exact scalar_positive_root_unique (by exact_mod_cast hq) (by linarith [hs.1]) ht hs.2.2 hS

theorem scalar_parameter_maximum (q : ℕ) (hq : 6≤q) (t : ℝ) (ht : 0<t) :
    scalarQuotient q t≤scalarQuotient q (scalarParameter q) := by
  have hs := scalar_parameter_spec q hq
  exact scalar_quotient_maximum (by exact_mod_cast hq) (by linarith [hs.1]) hs.2.2 t ht

def scalarReference (q : ℕ) : ℝ := scalarQuotient q (scalarParameter q)

theorem scalar_reference_is_greatest (q : ℕ) (hq : 6≤q) :
    IsGreatest (scalarQuotient q '' Set.Ioi (0 : ℝ)) (scalarReference q) := by
  have hs := scalar_parameter_spec q hq
  refine ⟨⟨scalarParameter q,show 0<scalarParameter q from by linarith [hs.1],rfl⟩,?_⟩
  rintro v ⟨t,ht,rfl⟩
  exact scalar_parameter_maximum q hq t ht

theorem scalar_parameter_slope_bound (q : ℕ) (hq : 6≤q) :
    scalarSlope-7/(q : ℝ)≤(q : ℝ)*(scalarParameter q-1) ∧
      (q : ℝ)*(scalarParameter q-1)≤scalarSlope+7/(q : ℝ) := by
  have hs := scalar_parameter_spec q hq
  exact scalarSlope_bound (by exact_mod_cast (show 1≤q by omega)) hs.1.le hs.2.1 hs.2.2

/-- The actual constructed scalar maximizers satisfy the scalar matching.
    Stationarity and the interval are proved, not asymptotic hypotheses. -/
theorem scalar_parameter_slope_limit :
    Tendsto (fun q : ℕ => (q : ℝ)*(scalarParameter q-1)) atTop (nhds scalarSlope) := by
  apply scalarSlope_limit tendsto_natCast_atTop_atTop
  filter_upwards [eventually_ge_atTop (6 : ℕ)] with q hq
  have hs := scalar_parameter_spec q hq
  exact ⟨by exact_mod_cast (show 1≤q by omega),hs.1.le,hs.2.1,hs.2.2⟩

end DegreeSix.Tensor

import DegreeSix.LayerMoments

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Balancing
open scoped BigOperators
open DegreeSix.Partitions DegreeSix.Coupling

/-- The CP conditions are derived from an actual central integer plan with
    its total margins. Centering is not an extra assumption on such plans. -/
theorem realized_profile_conditions (k : ℕ) (δ : Potential) (A : IntegerPlan)
    (hA : RealizesProfile (45*k+7) δ A) : ProfileConditions (45*k+7) δ := by
  have htotal (t : Fin 3) (i : Labels) :
      margin (planTensor A) 0 t i+margin (planTensor A) 1 t i=
        (45*(k : ℝ)+7)+highIndicator t i := by
    rw [planTensor_margin,planTensor_margin,← Nat.cast_add,hA.2.2]
    push_cast
    ring
  have hm : layerMass (planTensor A) 0=90*(k : ℝ)+4 := by
    have h := central_first_layer_mass (45*(k : ℝ)+7) (planTensor A)
      (planTensor_supported hA.1) htotal
    linarith
  have hfirst (t : Fin 3) (i : Labels) :
      margin (planTensor A) 0 t i=referenceDegree k (physicalSide t i)+δ t i := by
    rw [planTensor_margin,physical_reference_degree]
    simpa only [Nat.cast_add,Nat.cast_mul,Nat.cast_ofNat] using hA.2.1 t i
  refine ⟨?_,?_,?_⟩
  · intro t i
    refine ⟨integerMargin A 0 t i,?_,hA.2.1 t i⟩
    rw [← hA.2.2 t i]
    exact Nat.le_add_right _ _
  · intro t
    have h := layer_mode_mass (planTensor A) 0 t
    simp only [hfirst,Finset.sum_add_distrib,physical_reference_sum,hm] at h
    linarith
  · have hc (t : Fin 3) (i : Labels) :
        margin (planTensor A) 0 t i*(highIndicator t i : ℝ)=
          (if physicalSide t i=1 then referenceDegree k (physicalSide t i) else 0)+
            (if physicalSide t i=1 then δ t i else 0) := by
      rw [← physical_side_indicator,hfirst]
      rcases side_cases (physicalSide t i) with hs | hs <;> simp [hs]
    have h := layer_high_mass (planTensor A) (planTensor_supported hA.1) 0
    simp only [hc,Finset.sum_add_distrib,physical_high_reference_sum,hm,
      Fin.val_zero,Nat.cast_zero,zero_add,one_mul] at h
    have hz : (∑ t, ∑ i, if physicalSide t i=1 then δ t i else 0)=0 := by
      simp only [Fin.sum_univ_three] at h
      rw [Fin.sum_univ_three]
      linarith
    simpa only [physical_side_high] using hz

/-- PB applies to every profile obtained from a genuine integer plan, with
    no unproved transfer from the integer domain to ProfileConditions. -/
theorem realized_profile_global_pb {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) (k : ℕ) (δ : Potential) (A : IntegerPlan)
    (hA : RealizesProfile (45*k+7) δ A) {B : Weights} (hB : Coupling.Feasible B) :
    (pencilEnergy θ : EReal)≤Coupling.energy B δ :=
  physical_global_pb hθ hf k δ (realized_profile_conditions k δ A hA) hB

theorem realized_profile_global_pb_congruence {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) (q : ℕ) (hq : q%45=7) (δ : Potential) (A : IntegerPlan)
    (hA : RealizesProfile q δ A) {B : Weights} (hB : Coupling.Feasible B) :
    (pencilEnergy θ : EReal)≤Coupling.energy B δ := by
  have hq' : q=45*(q/45)+7 := by omega
  rw [hq'] at hA
  exact realized_profile_global_pb hθ hf (q/45) δ A hA hB

/-- Over genuinely realized profiles, the same minimum is attained for
    every sufficiently large q in the D6 class. -/
theorem realized_global_profile_minimum {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) (q : ℕ) (hq : 97≤q) (hmod : q%45=7) :
    IsLeast {v : EReal | ∃ δ : Potential, ∃ A : IntegerPlan, ∃ B : Weights,
      RealizesProfile q δ A ∧ Coupling.Feasible B ∧ Coupling.energy B δ=v}
      (pencilEnergy θ : EReal) := by
  constructor
  · obtain ⟨A,hA⟩ := canonical_eventually_realizable q hq hmod
    exact ⟨charge,A,candidate θ,hA,candidate_feasible hθ,candidate_energy hθ⟩
  · rintro v ⟨δ,A,B,hA,hB,rfl⟩
    exact realized_profile_global_pb_congruence hθ hf q hmod δ A hA hB

end DegreeSix.Balancing

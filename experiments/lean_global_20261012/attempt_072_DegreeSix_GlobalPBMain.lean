import DegreeSix.PhysicalGlobalPB

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Balancing
open scoped BigOperators
open DegreeSix.Partitions DegreeSix.Coupling

theorem canonical_degree_value (k : ℕ) (c : Fin 4) :
    ((baseDegree k (categorySide c)+c.val%2 : ℕ) : ℝ)=
      referenceDegree k (categorySide c)+categoryCharge c := by
  fin_cases c <;> norm_num [baseDegree,referenceDegree,categorySide,categoryCharge] <;>
    push_cast <;> ring

theorem canonical_degree_bound (k : ℕ) (c : Fin 4) :
    baseDegree k (categorySide c)+c.val%2≤45*k+7+(categorySide c).val := by
  fin_cases c <;> norm_num [baseDegree,categorySide] <;> omega

theorem canonical_high_charge_sum :
    (∑ t, ∑ i, if highIndicator t i=1 then charge t i else 0)=0 := by
  norm_num [Fin.sum_univ_succ,highIndicator,charge,category,categoryCharge]

theorem canonical_profile_conditions (k : ℕ) : ProfileConditions (45*k+7) charge := by
  refine ⟨?_,charge_centered,canonical_high_charge_sum⟩
  intro t i
  refine ⟨baseDegree k (physicalSide t i)+(category t i).val%2,?_,?_⟩
  · rw [← physical_side_indicator]
    exact canonical_degree_bound k (category t i)
  · have h := canonical_degree_value k (category t i)
    change ((baseDegree k (physicalSide t i)+(category t i).val%2 : ℕ) : ℝ)=
      referenceDegree k (physicalSide t i)+charge t i at h
    rw [physical_reference_degree] at h
    simpa only [Nat.cast_add,Nat.cast_mul,Nat.cast_ofNat] using h

/-- The global minimum ranges jointly over all profiles with the explicit
    integer degree conditions and all physical feasible couplings. -/
theorem global_profile_minimum {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) (k : ℕ) :
    IsLeast {v : EReal | ∃ δ : Potential, ∃ B : Weights,
      ProfileConditions (45*k+7) δ ∧ Coupling.Feasible B ∧ Coupling.energy B δ=v}
      (pencilEnergy θ : EReal) := by
  constructor
  · exact ⟨charge,candidate θ,canonical_profile_conditions k,candidate_feasible hθ,
      candidate_energy hθ⟩
  · rintro v ⟨δ,B,hδ,hB,rfl⟩
    exact physical_global_pb hθ hf k δ hδ hB

theorem physical_global_pb_congruence {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) (q : ℕ) (hq : q%45=7) (δ : Potential)
    (hδ : ProfileConditions q δ) {B : Weights} (hB : Coupling.Feasible B) :
    (pencilEnergy θ : EReal)≤Coupling.energy B δ := by
  have hq' : q=45*(q/45)+7 := by omega
  rw [hq'] at hδ
  exact physical_global_pb hθ hf (q/45) δ hδ hB

/-- A nonvacuous global certificate: the isolated real root exists, its
    energy and scaled value have degree six, and the canonical feasible
    coupling attains the minimum over every admissible profile. -/
theorem global_profile_optimal_certificate (k : ℕ) :
    ∃ θ : ℝ, θ ∈ Set.Ioo lower upper ∧ thetaPoly.aeval θ=0 ∧
      ProfileConditions (45*k+7) charge ∧ Coupling.Feasible (candidate θ) ∧
      Coupling.energy (candidate θ) charge=(pencilEnergy θ : EReal) ∧
      (minpoly ℚ (pencilEnergy θ)).natDegree=6 ∧
      (minpoly ℚ ((2025/524288 : ℝ)*pencilEnergy θ)).natDegree=6 ∧
      IsLeast {v : EReal | ∃ δ : Potential, ∃ B : Weights,
        ProfileConditions (45*k+7) δ ∧ Coupling.Feasible B ∧ Coupling.energy B δ=v}
        (pencilEnergy θ : EReal) := by
  obtain ⟨θ,⟨hθ,hf⟩,_⟩ := physical_root_exists_unique
  exact ⟨θ,hθ,hf,canonical_profile_conditions k,candidate_feasible hθ,candidate_energy hθ,
    pencil_energy_degree hf,pencil_constant_degree hf,global_profile_minimum hθ hf k⟩

end DegreeSix.Balancing

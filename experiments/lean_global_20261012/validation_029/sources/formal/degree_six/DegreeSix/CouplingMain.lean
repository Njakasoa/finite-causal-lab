import DegreeSix.CouplingStationarity
import DegreeSix.CouplingDual
import DegreeSix.Main

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxRecDepth 4096

namespace DegreeSix.Coupling
open Set

/-- The fixed-profile minimum is attained, with a finite extended value. -/
theorem candidate_energy {t : ℝ} (ht : t ∈ Ioo lower upper) :
    energy (candidate t) charge=(pencilEnergy t : EReal) := by
  rw [stationary_energy (candidate_feasible ht).1 (candidate_stationary ht)
    (physical_centered (amplitude t)),candidate_value,
    pencil_energy_eq t (ne_of_gt (den_positive ht))]

/-- Every feasible labeled competitor is covered; no symmetry, rank or positivity of its
    support is assumed. The competitor's energy may be +infinity. -/
theorem all_competitors_lower_bound {t : ℝ} (ht : t ∈ Ioo lower upper)
    (hf : thetaPoly.aeval t=0) {B : Weights} (hB : Feasible B) :
    (pencilEnergy t : EReal)≤energy B charge := by
  have hC := candidate_feasible ht
  have hM : ∀ l mode i, margin B l mode i=margin (candidate t) l mode i := by
    intro l mode i
    rw [hB.2.2,hC.2.2]
  have hS : ∀ l i j k, 0≤B l i j k*slack (prices t) (candidatePotential t) l i j k := by
    intro l i j k
    by_cases ha : allowed l i j k
    · exact mul_nonneg (hB.1 l i j k) (dual_nonneg ht hf l i j k ha)
    · rw [hB.2.1 l i j k ha,zero_mul]
  have hQ := dual_quadratic_comparison (candidatePotential t) (prices t)
    (total_margins hB) (total_margins hC) hM hS (dual_complementarity ht hf)
  have hV := stationary_value (candidate_stationary ht)
  have ho : dot charge (candidatePotential t)≤objective B charge (candidatePotential t) := by
    unfold objective
    linarith
  have hl : (dot charge (candidatePotential t) : EReal)≤energy B charge :=
    le_trans (EReal.coe_le_coe ho)
      (le_iSup_of_le ⟨candidatePotential t,physical_centered (amplitude t)⟩ le_rfl)
  rw [candidate_value,← pencil_energy_eq t (ne_of_gt (den_positive ht))] at hl
  exact hl

theorem fixed_profile_optimal {t : ℝ} (ht : t ∈ Ioo lower upper)
    (hf : thetaPoly.aeval t=0) :
    Feasible (candidate t) ∧ energy (candidate t) charge=(pencilEnergy t : EReal) ∧
      ∀ B : Weights, Feasible B → energy (candidate t) charge≤energy B charge := by
  refine ⟨candidate_feasible ht,candidate_energy ht,?_⟩
  intro B hB
  rw [candidate_energy ht]
  exact all_competitors_lower_bound ht hf hB

theorem fixed_profile_minimum {t : ℝ} (ht : t ∈ Ioo lower upper)
    (hf : thetaPoly.aeval t=0) :
    IsLeast {v : EReal | ∃ B : Weights, Feasible B ∧ energy B charge=v} (pencilEnergy t : EReal) := by
  constructor
  · exact ⟨candidate t,candidate_feasible ht,candidate_energy ht⟩
  · intro v hv
    obtain ⟨B,hB,rfl⟩ := hv
    exact all_competitors_lower_bound ht hf hB

/-- Nonvacuous existence, optimality, and degree of the actual minimum value, at the
    unique real root. The causal/asymptotic bridge and profile balancing are separate. -/
theorem physical_optimal_certificate :
    ∃ t : ℝ, t ∈ Ioo lower upper ∧ thetaPoly.aeval t=0 ∧
      Feasible (candidate t) ∧ centered (candidatePotential t) ∧
      laplace (candidate t) (candidatePotential t)=charge ∧
      energy (candidate t) charge=(pencilEnergy t : EReal) ∧
      (minpoly ℚ (pencilEnergy t)).natDegree=6 ∧
      (minpoly ℚ ((2025/524288 : ℝ)*pencilEnergy t)).natDegree=6 ∧
      ∀ B : Weights, Feasible B → (pencilEnergy t : EReal)≤energy B charge := by
  obtain ⟨t,⟨ht,hf⟩,_⟩ := physical_root_exists_unique
  exact ⟨t,ht,hf,candidate_feasible ht,physical_centered (amplitude t),candidate_stationary ht,
    candidate_energy ht,pencil_energy_degree hf,pencil_constant_degree hf,
    fun B hB => all_competitors_lower_bound ht hf hB⟩

end DegreeSix.Coupling

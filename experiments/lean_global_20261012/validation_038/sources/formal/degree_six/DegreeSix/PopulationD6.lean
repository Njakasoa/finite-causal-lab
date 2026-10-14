import DegreeSix.PopulationReplication

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Partitions
open scoped BigOperators
open DegreeSix.Coupling

theorem d6_feasible_iff (B : Weights) :
    LabeledFeasible categoryTarget categoryAllowed category B ↔ Coupling.Feasible B := by
  rfl

theorem d6_population_count (t : Fin 3) (c : Fin 4) :
    count (category t) c=(population t c : ℝ) := by
  have h : (fiber (category t) c).card=population t c := by
    fin_cases t <;> fin_cases c <;> decide
  unfold count
  exact_mod_cast h

theorem d6_targets_normalized (c : Fin 4) :
    categoryTarget 0 c+categoryTarget 1 c=1 := by
  fin_cases c <;> norm_num [categoryTarget]

/-- The generic labeled dual is exactly the physical Laplacian objective
    already used in the compiled D6 certificate. -/
theorem d6_objective {B : Weights} (hB : Coupling.Feasible B) (δ p : Potential) :
    labeledObjective B δ p=Coupling.objective B δ p := by
  unfold labeledObjective Coupling.objective
  rw [quadratic_cost (total_margins hB)]
  simp only [dot,cost,total,cellCost,Finset.sum_sub_distrib,Finset.mul_sum,pow_two]
  ring

theorem d6_population_candidate {t : ℝ} (ht : t ∈ Set.Ioo lower upper) :
    Populations.Certificate categoryTarget categoryAllowed categoryCharge
      (fun mode c => (population mode c : ℝ)) (pencilEnergy t) := by
  have hB := candidate_feasible ht
  have hR : ∀ p, labeledObjective (candidate t) charge p≤pencilEnergy t := by
    intro p
    rw [d6_objective hB]
    have h := stationary_upper hB.1 (candidate_stationary ht) p
    rwa [candidate_value,← pencil_energy_eq t (ne_of_gt (den_positive ht))] at h
  have h := (population_certificate_iff categoryTarget categoryAllowed category
    d6_targets_normalized categoryCharge (pencilEnergy t)).mp
      ⟨candidate t,(d6_feasible_iff _).mpr hB,hR⟩
  have hn : (fun mode => count (category mode))=
      (fun mode c => (population mode c : ℝ)) := by
    funext mode c
    exact d6_population_count mode c
  rwa [hn] at h

/-- The new population interface retains the degree-six lower bound against
    all category couplings, including nonoptimal and singular competitors. -/
theorem d6_population_lower_bound {t : ℝ} (ht : t ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval t=0) {β : Populations.CategoryWeights (Fin 4)}
    (hβ : Populations.Feasible categoryTarget categoryAllowed
      (fun mode => count (category mode)) β) :
    (pencilEnergy t : EReal)≤populationEnergy categoryCharge
      (fun mode => count (category mode)) β := by
  have hB := (d6_feasible_iff _).mp (uniform_feasible hβ)
  have hE := all_competitors_lower_bound ht hf hB
  have hfull : Coupling.energy (uniformLift category β) charge≤
      labeledEnergy (uniformLift category β) charge := by
    apply iSup_le
    intro p
    rw [← d6_objective hB]
    exact le_iSup_of_le p.val le_rfl
  have heq := uniform_energy_eq hβ d6_targets_normalized categoryCharge
  exact le_trans hE (le_trans hfull (le_of_eq heq))

end DegreeSix.Partitions

import DegreeSix.PopulationEnergy

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Partitions
open scoped BigOperators

variable {I C : Type*} [Fintype I] [Fintype C] [DecidableEq C]

def dispersion (g : Fin 3 → I → C) (p : Populations.Population I) : ℝ :=
  ∑ t, ∑ c, count (g t) c*variance (g t) (p t) c

theorem dispersion_nonneg (g : Fin 3 → I → C) (p : Populations.Population I) :
    0≤dispersion g p := by
  exact Finset.sum_nonneg (fun t _ => Finset.sum_nonneg (fun c _ =>
    mul_nonneg (count_nonneg (g t) c) (variance_nonneg (g t) (p t) c)))

theorem linear_average (g : I → C) (δ : C → ℝ) (p : I → ℝ) :
    (∑ i, (2*δ (g i)*p i-3*(p i)^2))=
      ∑ c, count g c*(2*δ c*average g p c-3*average g (fun i => (p i)^2) c) := by
  rw [← sum_fibers g (fun i => 2*δ (g i)*p i-3*(p i)^2)]
  apply Finset.sum_congr rfl
  intro c _
  calc
    _ = ∑ i ∈ fiber g c, (2*δ c*p i-3*(p i)^2) := by
      apply Finset.sum_congr rfl
      intro i hi
      rw [(Finset.mem_filter.mp hi).2]
    _ = _ := by
      simp only [Finset.sum_sub_distrib,← Finset.mul_sum]
      rw [← count_mul_average g p c,← count_mul_average g (fun i => (p i)^2) c]
      ring

omit [DecidableEq C] in
theorem sum_margin_tests (β : Populations.CategoryWeights C) (l : Fin 2)
    (x : Populations.Population C) :
    (∑ t, ∑ c, Populations.categoryMargin β l t c*x t c)=
      ∑ a, ∑ b, ∑ c, β l a b c*(x 0 a+x 1 b+x 2 c) := by
  rw [Fin.sum_univ_three,margin_test β l 0 x,margin_test β l 1 x,margin_test β l 2 x]
  simp only [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro a _
  apply Finset.sum_congr rfl
  intro b _
  apply Finset.sum_congr rfl
  intro c _
  dsimp
  ring

theorem all_layer_variances {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {g : Fin 3 → I → C}
    {β : Populations.CategoryWeights C}
    (hβ : Populations.Feasible u allowed (fun t => count (g t)) β)
    (hu : ∀ c, u 0 c+u 1 c=1) (p : Populations.Population I) :
    (∑ l, ∑ a, ∑ b, ∑ c, β l a b c*
      (variance (g 0) (p 0) a+variance (g 1) (p 1) b+variance (g 2) (p 2) c))=
      dispersion g p := by
  conv_lhs =>
    enter [2,l]
    rw [← sum_margin_tests β l (fun t => variance (g t) (p t))]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro t _
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro c _
  rw [Fin.sum_univ_two,hβ.2.2,hβ.2.2,← add_mul,← mul_add,hu,mul_one]

/-- All labeled deviations are explicitly accounted for: the loss from
    averaging within categories is twice their nonnegative dispersion. -/
theorem uniform_objective_identity {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {g : Fin 3 → I → C}
    {β : Populations.CategoryWeights C}
    (hβ : Populations.Feasible u allowed (fun t => count (g t)) β)
    (hu : ∀ c, u 0 c+u 1 c=1) (δ : C → ℝ) (p : Populations.Population I) :
    labeledObjective (uniformLift g β) (fun t i => δ (g t i)) p=
      Populations.objective δ (fun t => count (g t)) β
        (fun t => average (g t) (p t))-2*dispersion g p := by
  have hlin : (∑ t, ∑ i, (2*δ (g t i)*p t i-3*(p t i)^2))=
      (∑ t, ∑ c, count (g t) c*
        (2*δ c*average (g t) (p t) c-3*(average (g t) (p t) c)^2))-
        3*dispersion g p := by
    simp only [linear_average,dispersion,Finset.mul_sum,← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro t _
    apply Finset.sum_congr rfl
    intro c _
    unfold variance
    ring
  have hcost : (∑ l, ∑ i, ∑ j, ∑ k,
      uniformLift g β l i j k*(p 0 i+p 1 j+p 2 k)^2)=
      (∑ l, ∑ a, ∑ b, ∑ c, β l a b c*
        (average (g 0) (p 0) a+average (g 1) (p 1) b+average (g 2) (p 2) c)^2)+
        dispersion g p := by
    simp only [uniform_square_test g β (feasible_supported hβ),mul_add,
      Finset.sum_add_distrib]
    rw [← all_layer_variances hβ hu p]
    simp only [mul_add,Finset.sum_add_distrib]
    ring
  unfold labeledObjective Populations.objective
  rw [hlin,hcost]
  ring

theorem uniform_objective_le {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {g : Fin 3 → I → C}
    {β : Populations.CategoryWeights C}
    (hβ : Populations.Feasible u allowed (fun t => count (g t)) β)
    (hu : ∀ c, u 0 c+u 1 c=1) (δ : C → ℝ) (p : Populations.Population I) :
    labeledObjective (uniformLift g β) (fun t i => δ (g t i)) p≤
      Populations.objective δ (fun t => count (g t)) β
        (fun t => average (g t) (p t)) := by
  rw [uniform_objective_identity hβ hu]
  linarith [dispersion_nonneg g p]

/-- Exact equality of extended energies. Neither energy is assumed finite,
    and no coupling inverse or connected-support hypothesis is used. -/
theorem uniform_energy_eq {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {g : Fin 3 → I → C}
    {β : Populations.CategoryWeights C}
    (hβ : Populations.Feasible u allowed (fun t => count (g t)) β)
    (hu : ∀ c, u 0 c+u 1 c=1) (δ : C → ℝ) :
    labeledEnergy (uniformLift g β) (fun t i => δ (g t i))=
      populationEnergy δ (fun t => count (g t)) β := by
  apply le_antisymm
  · apply iSup_le
    intro p
    exact le_trans (EReal.coe_le_coe_iff.mpr (uniform_objective_le hβ hu δ p))
      (le_iSup_of_le (fun t => average (g t) (p t)) le_rfl)
  · have h := aggregate_energy_le g (uniformLift g β) δ
    rwa [aggregate_uniform g β (feasible_supported hβ)] at h

/-- The complete equivalence at certificate level, using actual couplings in
    both directions. This is the aggregation/lift step needed by global PB. -/
theorem population_certificate_iff (u : Fin 2 → C → ℝ)
    (allowed : Fin 2 → C → C → C → Prop) (g : Fin 3 → I → C)
    (hu : ∀ c, u 0 c+u 1 c=1) (δ : C → ℝ) (R : ℝ) :
    (∃ B, LabeledFeasible u allowed g B ∧
      ∀ p, labeledObjective B (fun t i => δ (g t i)) p≤R) ↔
      Populations.Certificate u allowed δ (fun t => count (g t)) R := by
  constructor
  · rintro ⟨B,hB,hR⟩
    exact ⟨aggregate g B,aggregate_feasible hB,aggregate_bound g B δ R hR⟩
  · rintro ⟨β,hβ,hR⟩
    refine ⟨uniformLift g β,uniform_feasible hβ,fun p => ?_⟩
    exact le_trans (uniform_objective_le hβ hu δ p)
      (hR (fun t => average (g t) (p t)))

end DegreeSix.Partitions

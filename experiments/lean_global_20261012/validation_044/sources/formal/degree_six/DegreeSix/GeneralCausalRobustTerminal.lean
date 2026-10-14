import DegreeSix.GeneralCausalMeasurableMinimax
import DegreeSix.GeneralCausalStateBudget
import DegreeSix.GeneralCausalRationalMinimax

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open MeasureTheory
open DegreeSix.Causal (Distribution tv)

universe u w

/-- The competitors form the genuine union of all finite budgets k≤m.
    Rationality constrains every row of each already normalized machine. -/
abbrev RationalStateBudgetMachine (T m : ℕ) (L A : Type u) [Fintype L] :=
  {B : StateBudgetMachine T m L A L // RationalMachine B.2}

variable {T m q r : ℕ} {L A : Type u}
variable [Fintype L] [Fintype A] [MeasurableSpace A] [MeasurableSingletonClass A]

/-- A common rational machine is selected first, at any budget k≤m.
    The inner genuine supremum includes every measurable private seed in
    Type u, its probability law, its decisions and every preparation. -/
def robustRationalBudgetMinimaxError (response : L → A → L) : ℝ :=
  sInf (Set.range (fun B : RationalStateBudgetMachine T m L A =>
    measurableSeedWorstCaseError response B.val.2))

variable [Nonempty L]

/-- One exactly normalized rational machine is chosen before all
    measurable testers. Its state space is exactly Fin m; the seed is
    tester memory and never appears in an encoder or transition row. -/
theorem exists_rational_machine_near_robust_optimum
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L = m*q+r)
    (response : L → A → L) (a0 : A) (hzero : ∀ i, response i a0=i)
    (ε : ℝ) (hε : 0 < ε) :
    ∃ N : Machine T L (Fin m) A L, RationalMachine N ∧
      measurableSeedWorstCaseError response N ≤
        1 - 1/(DegreeSix.GeneralTensor.integerMinimum m T q r)^T + ε ∧
      1/(DegreeSix.GeneralTensor.integerMinimum m T q r)^T - ε ≤
        worstConstantSuccess N a0 ∧
      ∀ {Ω : Type w} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
        (τ : MeasurableTester T Ω A L) (ρ : Distribution L),
        tv (measurableSeedPreparationLaw N μ τ ρ)
          (measurableSeedPreparationLaw (idealMachine response) μ τ ρ) ≤
            1 - 1/(DegreeSix.GeneralTensor.integerMinimum m T q r)^T + ε := by
  obtain ⟨N,hN,hE,hS,hall⟩ := exists_rational_machine_near_spectral_optimum
    hm hT hcard response a0 hzero ε hε
  refine ⟨N,hN,?_,hS,?_⟩
  · rw [measurable_seed_worst_case_eq_preparation response N a0]
    exact hE
  · intro Ω _ μ _ τ ρ
    rw [measurable_seed_preparation_eq_behavioral N μ τ a0,
      measurable_seed_preparation_eq_behavioral (idealMachine response) μ τ a0]
    exact hall ρ (measurableSeedPolicy μ τ a0)

/-- The lower bound uses one padded real machine at exact budget m.
    It needs no rationality assertion about the padding or an optimizer. -/
theorem spectral_failure_le_measurable_budget_error
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L = m*q+r)
    (response : L → A → L) (a0 : A) (hzero : ∀ i, response i a0=i)
    (B : StateBudgetMachine T m L A L) :
    1 - 1/(DegreeSix.GeneralTensor.integerMinimum m T q r)^T ≤
      measurableSeedWorstCaseError response B.2 := by
  let i0 : L := Classical.choice inferInstance
  have hsize : Fintype.card (Fin B.1.val) ≤ m := by
    simpa only [Fintype.card_fin] using Nat.le_of_lt_succ B.1.isLt
  calc
    _ ≤ worstCaseError response (padMachine B.2 i0 hsize) :=
      inverse_integer_minimum_failure_le_worst_case hm (by omega) hcard response a0 hzero _
    _ = worstCaseError response B.2 := pad_machine_worst_case response B.2 i0 hsize
    _ = measurableSeedWorstCaseError response B.2 :=
      (measurable_seed_worst_case_eq_point response B.2 a0 i0).symm

/-- The robust minimax value is the G041 spectral value. This is a true
    infimum over rational machines at all budgets k≤m, after a true
    supremum over measurable seeds and preparations; rational attainment
    is neither used nor asserted. -/
theorem robust_rational_budget_minimax_spectral_formula
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L = m*q+r)
    (response : L → A → L) (a0 : A) (hzero : ∀ i, response i a0=i) :
    robustRationalBudgetMinimaxError (T := T) (m := m) response =
      1 - 1/(DegreeSix.GeneralTensor.integerMinimum m T q r)^T := by
  obtain ⟨N0,hN0,_,_,_⟩ := exists_rational_machine_near_robust_optimum.{u,u}
    hm hT hcard response a0 hzero 1 (by norm_num)
  have hne : (Set.range (fun B : RationalStateBudgetMachine T m L A =>
      measurableSeedWorstCaseError response B.val.2)).Nonempty :=
    ⟨_,Set.mem_range_self ⟨exactBudgetMachine N0,hN0⟩⟩
  have hb : BddBelow (Set.range (fun B : RationalStateBudgetMachine T m L A =>
      measurableSeedWorstCaseError response B.val.2)) := by
    refine ⟨0,?_⟩
    rintro x ⟨⟨B,hB⟩,rfl⟩
    change 0 ≤ measurableSeedWorstCaseError response B.2
    rw [measurable_seed_worst_case_eq_point response B.2 a0 (Classical.choice inferInstance)]
    exact (worst_case_error_bounds response B.2 a0 (Classical.choice inferInstance)).1
  apply le_antisymm
  · apply le_of_forall_pos_le_add
    intro ε hε
    obtain ⟨N,hN,hE,_,_⟩ := exists_rational_machine_near_robust_optimum.{u,u}
      hm hT hcard response a0 hzero ε hε
    exact (csInf_le hb (Set.mem_range_self
      (⟨exactBudgetMachine N,hN⟩ : RationalStateBudgetMachine T m L A))).trans hE
  · apply le_csInf hne
    rintro x ⟨⟨B,hB⟩,rfl⟩
    exact spectral_failure_le_measurable_budget_error hm hT hcard response a0 hzero B

theorem robust_rational_budget_minimax_eq_real_budget
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L = m*q+r)
    (response : L → A → L) (a0 : A) (hzero : ∀ i, response i a0=i) :
    robustRationalBudgetMinimaxError (T := T) (m := m) response =
      budgetPreparationMinimaxError (T := T) (m := m) response := by
  rw [robust_rational_budget_minimax_spectral_formula hm hT hcard response a0 hzero,
    budget_preparation_minimax_spectral_formula hm hT hcard response a0 hzero]

theorem robust_rational_budget_minimax_eq_rational_exact
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L = m*q+r)
    (response : L → A → L) (a0 : A) (hzero : ∀ i, response i a0=i) :
    robustRationalBudgetMinimaxError (T := T) (m := m) response =
      rationalMinimaxError (T := T) (S := Fin m) response := by
  rw [robust_rational_budget_minimax_spectral_formula hm hT hcard response a0 hzero,
    rational_minimax_spectral_formula hm hT hcard response a0 hzero]

end DegreeSix.GeneralCausal

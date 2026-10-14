import DegreeSix.GeneralCausalStateEmbedding

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open DegreeSix.Causal (Distribution)

/-- A genuine union of machine domains for every budget k≤m, including
    k=0. The internal state type of each competitor is exactly Fin k.
    This is not an alias of the exact-m optimization problem. -/
abbrev StateBudgetMachine (T m : ℕ) (L A O : Type*) [Fintype O] :=
  (k : Fin (m+1)) × Machine T L (Fin k.val) A O

def exactBudgetMachine {T m : ℕ} {L A O : Type*} [Fintype O]
    (M : Machine T L (Fin m) A O) : StateBudgetMachine T m L A O :=
  ⟨⟨m,Nat.lt_succ_self m⟩,M⟩

variable {T m : ℕ} {L A : Type*} [Fintype L] [Fintype A] [Nonempty L]

omit [Fintype L] [Fintype A] in
theorem budget_machine_state_count_pos {O : Type*} [Fintype O]
    (B : StateBudgetMachine T m L A O) : 0 < B.1.val :=
  Fin.pos_iff_nonempty.mpr (machine_state_nonempty B.2 (Classical.choice inferInstance))

omit [Fintype A] in
theorem zero_state_budget_isEmpty : IsEmpty (StateBudgetMachine T 0 L A L) := by
  refine ⟨fun B => ?_⟩
  have hpos := budget_machine_state_count_pos B
  have hbound := B.1.isLt
  omega

omit [Fintype A] in
theorem state_budget_nonempty_iff : Nonempty (StateBudgetMachine T m L A L) ↔ 0 < m := by
  constructor
  · rintro ⟨B⟩
    have hpos := budget_machine_state_count_pos B
    have hbound := B.1.isLt
    omega
  · intro hm
    let i₀ : L := Classical.choice inferInstance
    let s₀ : Fin m := ⟨0,hm⟩
    exact ⟨exactBudgetMachine
      (⟨fun _ => DegreeSix.Causal.pure s₀,fun _ _ _ => DegreeSix.Causal.pure (i₀,s₀)⟩ :
        Machine T L (Fin m) A L)⟩

def budgetWorstCaseError (response : L → A → L) (B : StateBudgetMachine T m L A L) : ℝ :=
  worstCaseError response B.2

def budgetPreparationWorstCaseError (response : L → A → L)
    (B : StateBudgetMachine T m L A L) : ℝ := preparationWorstCaseError response B.2

/-- The infimum ranges over every k≤m and every common machine at that
    budget, before the adversary chooses a preparation or behavioral policy. -/
def budgetMinimaxError (response : L → A → L) : ℝ :=
  sInf (Set.range (budgetWorstCaseError (T := T) (m := m) response))

/-- All preparation laws and all behavioral policies occur in the inner
    supremum of each machine; the outer infimum has the full bounded union. -/
def budgetPreparationMinimaxError (response : L → A → L) : ℝ :=
  sInf (Set.range (budgetPreparationWorstCaseError (T := T) (m := m) response))

/-- Every value realized at a smaller budget is realized at exact budget
    m by one padded machine, with all transcripts unchanged. -/
theorem budget_worst_case_range (response : L → A → L) :
    Set.range (budgetWorstCaseError (T := T) (m := m) response)=
      Set.range (worstCaseError (T := T) (S := Fin m) response) := by
  ext x
  constructor
  · rintro ⟨B,rfl⟩
    let i₀ : L := Classical.choice inferInstance
    have hcard : Fintype.card (Fin B.1.val) ≤ m := by
      simpa only [Fintype.card_fin] using Nat.le_of_lt_succ B.1.isLt
    exact ⟨padMachine B.2 i₀ hcard,pad_machine_worst_case response B.2 i₀ hcard⟩
  · rintro ⟨M,rfl⟩
    exact ⟨exactBudgetMachine M,rfl⟩

theorem budget_preparation_worst_case_range (response : L → A → L) :
    Set.range (budgetPreparationWorstCaseError (T := T) (m := m) response)=
      Set.range (preparationWorstCaseError (T := T) (S := Fin m) response) := by
  ext x
  constructor
  · rintro ⟨B,rfl⟩
    let i₀ : L := Classical.choice inferInstance
    have hcard : Fintype.card (Fin B.1.val) ≤ m := by
      simpa only [Fintype.card_fin] using Nat.le_of_lt_succ B.1.isLt
    exact ⟨padMachine B.2 i₀ hcard,pad_machine_preparation_worst_case response B.2 i₀ hcard⟩
  · rintro ⟨M,rfl⟩
    exact ⟨exactBudgetMachine M,rfl⟩

theorem budget_minimax_eq_exact (response : L → A → L) :
    budgetMinimaxError (T := T) (m := m) response=
      minimaxError (T := T) (S := Fin m) response := by
  unfold budgetMinimaxError minimaxError
  rw [budget_worst_case_range]

theorem budget_preparation_minimax_eq_exact (response : L → A → L) :
    budgetPreparationMinimaxError (T := T) (m := m) response=
      preparationMinimaxError (T := T) (S := Fin m) response := by
  unfold budgetPreparationMinimaxError preparationMinimaxError
  rw [budget_preparation_worst_case_range]

theorem budget_preparation_minimax_eq_point (response : L → A → L) (a₀ : A) :
    budgetPreparationMinimaxError (T := T) (m := m) response=
      budgetMinimaxError (T := T) (m := m) response := by
  rw [budget_preparation_minimax_eq_exact,budget_minimax_eq_exact,
    preparation_minimax_eq_point response a₀ (Classical.choice inferInstance)]

/-- Arbitrary finite state presentations contribute the same pointwise
    worstcase values to the bounded union after an explicit padding. -/
theorem finite_state_point_value_mem_budget_range {S : Type*} [Fintype S]
    (response : L → A → L) (M : Machine T L S A L) (hcard : Fintype.card S ≤ m) :
    worstCaseError response M ∈
      Set.range (budgetWorstCaseError (T := T) (m := m) response) := by
  let i₀ : L := Classical.choice inferInstance
  exact ⟨exactBudgetMachine (padMachine M i₀ hcard),pad_machine_worst_case response M i₀ hcard⟩

/-- The finite codes are complete for arbitrary finite state types, not
    only machine types originally presented as Fin k. -/
theorem finite_state_value_mem_budget_range {S : Type*} [Fintype S]
    (response : L → A → L) (M : Machine T L S A L) (hcard : Fintype.card S ≤ m) :
    preparationWorstCaseError response M ∈
      Set.range (budgetPreparationWorstCaseError (T := T) (m := m) response) := by
  let i₀ : L := Classical.choice inferInstance
  exact ⟨exactBudgetMachine (padMachine M i₀ hcard),pad_machine_preparation_worst_case response M i₀ hcard⟩

theorem budget_minimax_spectral_formula {q r : ℕ}
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L=m*q+r)
    (response : L → A → L) (a₀ : A) (hzero : ∀ i, response i a₀=i) :
    budgetMinimaxError (T := T) (m := m) response=
      1-1/(DegreeSix.GeneralTensor.integerMinimum m T q r)^T := by
  rw [budget_minimax_eq_exact]
  exact minimax_spectral_formula hm hT hcard response a₀ hzero

theorem budget_preparation_minimax_spectral_formula {q r : ℕ}
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L=m*q+r)
    (response : L → A → L) (a₀ : A) (hzero : ∀ i, response i a₀=i) :
    budgetPreparationMinimaxError (T := T) (m := m) response=
      1-1/(DegreeSix.GeneralTensor.integerMinimum m T q r)^T := by
  rw [budget_preparation_minimax_eq_exact]
  exact preparation_minimax_spectral_formula hm hT hcard response a₀ hzero

theorem budget_minimax_attained {q r : ℕ}
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L=m*q+r)
    (response : L → A → L) (a₀ : A) (hzero : ∀ i, response i a₀=i) :
    ∃ B : StateBudgetMachine T m L A L,
      budgetWorstCaseError response B=budgetMinimaxError (T := T) (m := m) response := by
  obtain ⟨M,he⟩ := minimax_attained hm hT hcard response a₀ hzero
  refine ⟨exactBudgetMachine M,?_⟩
  rw [budget_minimax_eq_exact]
  exact he

/-- An actual common machine attains the true infimum over all smaller
    budgets, with the inner supremum over all preparation laws and policies. -/
theorem budget_preparation_minimax_attained {q r : ℕ}
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L=m*q+r)
    (response : L → A → L) (a₀ : A) (hzero : ∀ i, response i a₀=i) :
    ∃ B : StateBudgetMachine T m L A L,
      budgetPreparationWorstCaseError response B=
        budgetPreparationMinimaxError (T := T) (m := m) response := by
  obtain ⟨M,he⟩ := preparation_minimax_attained hm hT hcard response a₀ hzero
  refine ⟨exactBudgetMachine M,?_⟩
  rw [budget_preparation_minimax_eq_exact]
  exact he

/-- One actual common machine attains both true bounded-budget infima
    and controls every preparation and behavioral policy simultaneously. -/
theorem exists_budget_machine_spectral_worst {q r : ℕ}
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L=m*q+r)
    (response : L → A → L) (a₀ : A) (hzero : ∀ i, response i a₀=i) :
    ∃ B : StateBudgetMachine T m L A L,
      B.1.val=m ∧
      budgetWorstCaseError response B=budgetMinimaxError (T := T) (m := m) response ∧
      budgetPreparationWorstCaseError response B=
        budgetPreparationMinimaxError (T := T) (m := m) response ∧
      ∀ (ρ : Distribution L) (π : Policy T A L),
        preparationError response B.2 π ρ ≤
          budgetPreparationMinimaxError (T := T) (m := m) response := by
  obtain ⟨M,he,hu⟩ := exists_machine_spectral_worst hm hT hcard response a₀ hzero
  refine ⟨exactBudgetMachine M,rfl,?_,?_,?_⟩
  · rw [budget_minimax_spectral_formula hm hT hcard response a₀ hzero]
    exact he
  · rw [budget_preparation_minimax_spectral_formula hm hT hcard response a₀ hzero]
    change preparationWorstCaseError response M=_
    rw [preparation_worst_case_eq_point response M a₀ (Classical.choice inferInstance)]
    exact he
  · intro ρ π
    rw [budget_preparation_minimax_spectral_formula hm hT hcard response a₀ hzero]
    exact hu ρ π

end DegreeSix.GeneralCausal

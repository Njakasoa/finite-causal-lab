import DegreeSix.GeneralCausalRationalApproximation

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open DegreeSix.Causal (Distribution tv)

/-- The actual infimum over rational, exactly normalized machines, after
taking the supremum over all real preparation laws and behavioral policies. -/
def rationalMinimaxError {T : ℕ} {L S A : Type*}
    [Fintype L] [Fintype S] [Fintype A] (response : L → A → L) : ℝ :=
  sInf (Set.range (fun M : {M : Machine T L S A L // RationalMachine M} =>
    preparationWorstCaseError response M.val))

/-- The genuine supremum of worst constant-word success over all rational
machines with the stated state space. This is not a finite grid objective. -/
def rationalOptimalConstantSuccess (T : ℕ) (L S A : Type*)
    [Fintype L] [Fintype S] [Fintype A] (a₀ : A) : ℝ :=
  sSup (Set.range (fun M : {M : Machine T L S A L // RationalMachine M} =>
    worstConstantSuccess M.val a₀))

variable {m T q r : ℕ} {L A : Type*}
variable [Fintype L] [Nonempty L] [Fintype A]

/-- A single exactly normalized rational machine is epsilon optimal for
both operational objectives and uniformly serves every preparation and
adaptive behavioral policy. Rational attainment is not required. -/
theorem exists_rational_machine_near_spectral_optimum
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L = m * q + r)
    (response : L → A → L) (a₀ : A) (hzero : ∀ i, response i a₀ = i)
    (ε : ℝ) (hε : 0 < ε) :
    ∃ N : Machine T L (Fin m) A L, RationalMachine N ∧
      preparationWorstCaseError response N ≤
        1 - 1 / (DegreeSix.GeneralTensor.integerMinimum m T q r)^T + ε ∧
      1 / (DegreeSix.GeneralTensor.integerMinimum m T q r)^T - ε ≤
        worstConstantSuccess N a₀ ∧
      ∀ (ρ : Distribution L) (π : Policy T A L),
        tv (preparationLaw N π ρ) (preparationLaw (idealMachine response) π ρ) ≤
          1 - 1 / (DegreeSix.GeneralTensor.integerMinimum m T q r)^T + ε := by
  let i₀ : L := Classical.choice inferInstance
  obtain ⟨M, he, _⟩ := exists_machine_spectral_worst hm hT hcard response a₀ hzero
  obtain ⟨N, hNr, _, _, hN, _⟩ := exists_rational_machine_uniform_approx M ε hε
  have hE := preparation_worst_case_error_le_add_of_transcript_tv
    response M N a₀ i₀ ε (fun π i => (hN π i).le)
  rw [preparation_worst_case_eq_point response M a₀ i₀, he] at hE
  have hS : 1 / (DegreeSix.GeneralTensor.integerMinimum m T q r)^T ≤
      worstConstantSuccess M a₀ := by
    apply le_csInf ⟨_, Set.mem_range_self i₀⟩
    rintro x ⟨i, rfl⟩
    have hw := error_le_worst_case response M
      (deterministicPolicy (constantDeterministicPolicy a₀)) i
    unfold error at hw
    rw [deterministic_error_is_failure, ideal_constant_transcript response a₀ hzero, he] at hw
    linarith
  have hSN := worst_constant_success_sub_le_of_transcript_tv
    M N a₀ i₀ ε (fun π i => (hN π i).le)
  refine ⟨N, hNr, hE, by linarith, ?_⟩
  intro ρ π
  have hw := preparation_error_le_worst response N π ρ
  rw [← preparation_worst_case_eq_point response N a₀ i₀] at hw
  exact hw.trans hE

/-- Restricting all encoder and transition rows to exact rationals leaves
the true minimax error unchanged, although an optimizer need not be rational. -/
theorem rational_minimax_spectral_formula
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L = m * q + r)
    (response : L → A → L) (a₀ : A) (hzero : ∀ i, response i a₀ = i) :
    rationalMinimaxError (T := T) (S := Fin m) response =
      1 - 1 / (DegreeSix.GeneralTensor.integerMinimum m T q r)^T := by
  let i₀ : L := Classical.choice inferInstance
  obtain ⟨N₀, hN₀, _, _, _⟩ := exists_rational_machine_near_spectral_optimum
    hm hT hcard response a₀ hzero 1 (by norm_num)
  have hne : (Set.range (fun N : {N : Machine T L (Fin m) A L // RationalMachine N} =>
      preparationWorstCaseError response N.val)).Nonempty :=
    ⟨_, Set.mem_range_self ⟨N₀, hN₀⟩⟩
  have hb : BddBelow (Set.range (fun N : {N : Machine T L (Fin m) A L // RationalMachine N} =>
      preparationWorstCaseError response N.val)) := by
    refine ⟨0, ?_⟩
    rintro x ⟨⟨N, hN⟩, rfl⟩
    change 0 ≤ preparationWorstCaseError response N
    rw [preparation_worst_case_eq_point response N a₀ i₀]
    exact (worst_case_error_bounds response N a₀ i₀).1
  apply le_antisymm
  · apply le_of_forall_pos_le_add
    intro ε hε
    obtain ⟨N, hN, hE, _, _⟩ := exists_rational_machine_near_spectral_optimum
      hm hT hcard response a₀ hzero ε hε
    exact (csInf_le hb (Set.mem_range_self (⟨N, hN⟩ :
      {N : Machine T L (Fin m) A L // RationalMachine N}))).trans hE
  · apply le_csInf hne
    rintro x ⟨⟨N, hN⟩, rfl⟩
    change 1 - 1 / (DegreeSix.GeneralTensor.integerMinimum m T q r)^T ≤
      preparationWorstCaseError response N
    rw [preparation_worst_case_eq_point response N a₀ i₀]
    exact inverse_integer_minimum_failure_le_worst_case hm (by omega) hcard response a₀ hzero N

theorem rational_minimax_eq_real
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L = m * q + r)
    (response : L → A → L) (a₀ : A) (hzero : ∀ i, response i a₀ = i) :
    rationalMinimaxError (T := T) (S := Fin m) response =
      preparationMinimaxError (T := T) (S := Fin m) response := by
  rw [rational_minimax_spectral_formula hm hT hcard response a₀ hzero,
    preparation_minimax_spectral_formula hm hT hcard response a₀ hzero]

/-- Exact rational machines have the same supremum of worst constant-word
success as all real machines. The supremum may only be approached rationally. -/
theorem rational_optimal_constant_success_spectral_formula
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L = m * q + r) (a₀ : A) :
    rationalOptimalConstantSuccess T L (Fin m) A a₀ =
      1 / (DegreeSix.GeneralTensor.integerMinimum m T q r)^T := by
  let response : L → A → L := fun i _ => i
  obtain ⟨N₀, hN₀, _, _, _⟩ := exists_rational_machine_near_spectral_optimum
    hm hT hcard response a₀ (fun _ => rfl) 1 (by norm_num)
  have hne : (Set.range (fun N : {N : Machine T L (Fin m) A L // RationalMachine N} =>
      worstConstantSuccess N.val a₀)).Nonempty :=
    ⟨_, Set.mem_range_self ⟨N₀, hN₀⟩⟩
  have hb : BddAbove (Set.range (fun N : {N : Machine T L (Fin m) A L // RationalMachine N} =>
      worstConstantSuccess N.val a₀)) := by
    refine ⟨1 / (DegreeSix.GeneralTensor.integerMinimum m T q r)^T, ?_⟩
    rintro x ⟨⟨N, hN⟩, rfl⟩
    exact worst_constant_success_le_inverse_integer_minimum hm (by omega) hcard N a₀
  apply le_antisymm
  · apply csSup_le hne
    rintro x ⟨⟨N, hN⟩, rfl⟩
    exact worst_constant_success_le_inverse_integer_minimum hm (by omega) hcard N a₀
  · apply le_of_forall_pos_le_add
    intro ε hε
    obtain ⟨N, hN, _, hS, _⟩ := exists_rational_machine_near_spectral_optimum
      hm hT hcard response a₀ (fun _ => rfl) ε hε
    have hu := le_csSup hb (Set.mem_range_self (⟨N, hN⟩ :
      {N : Machine T L (Fin m) A L // RationalMachine N}))
    change worstConstantSuccess N a₀ ≤ rationalOptimalConstantSuccess T L (Fin m) A a₀ at hu
    linarith

theorem rational_optimal_constant_success_eq_real
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L = m * q + r) (a₀ : A) :
    rationalOptimalConstantSuccess T L (Fin m) A a₀ = optimalConstantSuccess T L (Fin m) A a₀ := by
  rw [rational_optimal_constant_success_spectral_formula hm hT hcard a₀,
    optimal_constant_success_spectral_formula hm hT hcard a₀]

theorem rational_minimax_eq_one_sub_rational_optimal_success
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L = m * q + r)
    (response : L → A → L) (a₀ : A) (hzero : ∀ i, response i a₀ = i) :
    rationalMinimaxError (T := T) (S := Fin m) response =
      1 - rationalOptimalConstantSuccess T L (Fin m) A a₀ := by
  rw [rational_minimax_spectral_formula hm hT hcard response a₀ hzero,
    rational_optimal_constant_success_spectral_formula hm hT hcard a₀]

end DegreeSix.GeneralCausal

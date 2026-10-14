import DegreeSix.GeneralCausalModel

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open DegreeSix.Causal (Distribution tv)

variable {T : ℕ} {L S A : Type*}
variable [Fintype L] [Fintype S] [Fintype A]

def error (response : L → A → L) (M : Machine T L S A L)
    (π : Policy T A L) (i : L) : ℝ :=
  tv (transcriptLaw M π i) (transcriptLaw (idealMachine response) π i)

/-- Actual operational supremum over all point preparations and behavioral
    adaptive policies, after one common simulator has been fixed. -/
def worstCaseError (response : L → A → L) (M : Machine T L S A L) : ℝ :=
  sSup (Set.range (fun ip : L × Policy T A L => error response M ip.2 ip.1))

/-- The tensor norm is absent from the definition of the causal minimax. -/
def minimaxError (response : L → A → L) : ℝ :=
  sInf (Set.range (worstCaseError (S := S) (T := T) response))

theorem error_bounds (response : L → A → L) (M : Machine T L S A L)
    (π : Policy T A L) (i : L) :
    0 ≤ error response M π i ∧ error response M π i ≤ 1 :=
  ⟨DegreeSix.Causal.tv_nonnegative _ _, DegreeSix.Causal.tv_le_one _ _⟩

theorem error_le_worst_case (response : L → A → L) (M : Machine T L S A L)
    (π : Policy T A L) (i : L) : error response M π i ≤ worstCaseError response M := by
  apply le_csSup
  · refine ⟨1, ?_⟩
    rintro x ⟨ip, rfl⟩
    exact (error_bounds response M ip.2 ip.1).2
  · exact Set.mem_range_self (i, π)

theorem worst_case_error_bounds (response : L → A → L) (M : Machine T L S A L)
    (a₀ : A) (i₀ : L) :
    0 ≤ worstCaseError response M ∧ worstCaseError response M ≤ 1 := by
  let π : Policy T A L := deterministicPolicy (fun _ _ => a₀)
  constructor
  · exact (error_bounds response M π i₀).1.trans (error_le_worst_case response M π i₀)
  · apply csSup_le
    · exact ⟨_, Set.mem_range_self (i₀, π)⟩
    · rintro x ⟨ip, rfl⟩
      exact (error_bounds response M ip.2 ip.1).2

theorem minimax_error_bounds (response : L → A → L) (a₀ : A) (i₀ : L) (s₀ : S) :
    0 ≤ minimaxError (S := S) (T := T) response ∧
      minimaxError (S := S) (T := T) response ≤ 1 := by
  let M₀ : Machine T L S A L :=
    ⟨fun _ => DegreeSix.Causal.pure s₀, fun _ _ _ => DegreeSix.Causal.pure (i₀, s₀)⟩
  have hne : (Set.range (worstCaseError (S := S) (T := T) response)).Nonempty :=
    ⟨_, Set.mem_range_self M₀⟩
  have hb : BddBelow (Set.range (worstCaseError (S := S) (T := T) response)) := by
    refine ⟨0, ?_⟩
    rintro x ⟨M, rfl⟩
    exact (worst_case_error_bounds response M a₀ i₀).1
  constructor
  · apply le_csInf hne
    rintro x ⟨M, rfl⟩
    exact (worst_case_error_bounds response M a₀ i₀).1
  · exact (csInf_le hb (Set.mem_range_self M₀)).trans
      (worst_case_error_bounds response M₀ a₀ i₀).2

theorem preparation_error_le_worst (response : L → A → L) (M : Machine T L S A L)
    (π : Policy T A L) (ρ : Distribution L) :
    tv (preparationLaw M π ρ) (preparationLaw (idealMachine response) π ρ) ≤
      worstCaseError response M :=
  preparation_error_bound M response π (error_le_worst_case response M π) ρ

end DegreeSix.GeneralCausal

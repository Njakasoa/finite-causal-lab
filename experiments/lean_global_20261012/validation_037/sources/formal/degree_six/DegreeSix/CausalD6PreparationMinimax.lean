import DegreeSix.CausalD6OptimalMachine

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal

/-- The enlarged testing domain explicitly includes every mixed
    preparation, using the same common machine and policy. -/
def d6PreparationWorstCaseError (q : ℕ) (M : D6Machine q) : ℝ :=
  sSup (Set.range (fun rp : Distribution (D6Label q) × D6Policy q =>
    tv (preparationLaw M rp.2 rp.1) (preparationLaw (idealMachine (d6Response q)) rp.2 rp.1)))

def d6PreparationMinimaxError (q : ℕ) : ℝ :=
  sInf (Set.range (d6PreparationWorstCaseError q))

theorem d6_preparation_error_le_sup (q : ℕ) (M : D6Machine q) (π : D6Policy q)
    (ρ : Distribution (D6Label q)) :
    tv (preparationLaw M π ρ) (preparationLaw (idealMachine (d6Response q)) π ρ) ≤
      d6PreparationWorstCaseError q M := by
  apply le_csSup
  · refine ⟨1,?_⟩
    rintro x ⟨rp,rfl⟩
    exact tv_le_one _ _
  · exact Set.mem_range_self (ρ,π)

theorem d6_point_error_le_preparation_worst (q : ℕ) (M : D6Machine q)
    (π : D6Policy q) (i : D6Label q) : d6Error q M π i ≤ d6PreparationWorstCaseError q M := by
  have h := d6_preparation_error_le_sup q M π (pure i)
  simpa only [preparationLaw,pure_bind,d6Error] using h

theorem d6_preparation_worst_equals_original (q : ℕ) (M : D6Machine q) :
    d6PreparationWorstCaseError q M=d6WorstCaseError q M := by
  apply le_antisymm
  · apply csSup_le
    · exact ⟨_,Set.mem_range_self (pure (d6ZeroLabel q),d6ZeroPolicy q)⟩
    · rintro x ⟨rp,rfl⟩
      exact d6_preparation_error_le_worst q M rp.2 rp.1
  · apply csSup_le
    · exact ⟨_,Set.mem_range_self (d6ZeroLabel q,d6ZeroPolicy q)⟩
    · rintro x ⟨ip,rfl⟩
      exact d6_point_error_le_preparation_worst q M ip.2 ip.1

theorem d6_preparation_minimax_equals_original (q : ℕ) :
    d6PreparationMinimaxError q=d6MinimaxError q := by
  have he : d6PreparationWorstCaseError q=d6WorstCaseError q :=
    funext (d6_preparation_worst_equals_original q)
  unfold d6PreparationMinimaxError
  rw [he]
  rfl

theorem d6_preparation_minimax_spectral_formula (q : ℕ) :
    d6PreparationMinimaxError q=1-1/(Tensor.integerMinimum q)^3 := by
  rw [d6_preparation_minimax_equals_original,d6_minimax_spectral_formula]

end DegreeSix.Causal

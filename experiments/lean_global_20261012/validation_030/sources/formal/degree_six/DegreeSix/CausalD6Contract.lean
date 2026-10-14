import DegreeSix.CausalThreeRoundModel

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators

abbrev D6Label (q : ℕ) := Fin (16*q+10)
abbrev D6State := Fin 16
abbrev D6Machine (q : ℕ) := Machine (D6Label q) D6State (D6Label q) (D6Label q)
abbrev D6Policy (q : ℕ) := Policy (D6Label q) (D6Label q)

def d6ZeroLabel (q : ℕ) : D6Label q := ⟨0,by omega⟩
def d6ZeroPolicy (q : ℕ) : D6Policy q := fun _ _ => pure (d6ZeroLabel q)

def d6ConstantMachine (q : ℕ) : D6Machine q :=
  ⟨fun _ => pure 0,fun _ _ _ => pure (d6ZeroLabel q,0)⟩

/-- Action precedes observation; ideal response is addition modulo the
    number of labels. It stores the preparation in its own ideal state. -/
def d6Response (q : ℕ) (i a : D6Label q) : D6Label q :=
  ⟨(i.val+a.val)%(16*q+10),Nat.mod_lt _ (by omega)⟩

def d6Error (q : ℕ) (M : D6Machine q) (π : D6Policy q) (i : D6Label q) : ℝ :=
  tv (transcriptLaw M π i) (transcriptLaw (idealMachine (d6Response q)) π i)

/-- One fixed encoder and all three fixed kernels serve every label and
    behavioral adaptive policy. The complete action/observation transcript
    is observed by the tester. -/
def d6WorstCaseError (q : ℕ) (M : D6Machine q) : ℝ :=
  sSup (Set.range (fun ip : D6Label q × D6Policy q => d6Error q M ip.2 ip.1))

/-- The order is infimum over a common simulator, then supremum over point
    preparations and adaptive policies. No tensor formula is put into the
    definition of the operational problem. -/
def d6MinimaxError (q : ℕ) : ℝ := sInf (Set.range (d6WorstCaseError q))

theorem d6_error_bounds (q : ℕ) (M : D6Machine q) (π : D6Policy q) (i : D6Label q) :
    0 ≤ d6Error q M π i ∧ d6Error q M π i ≤ 1 :=
  ⟨tv_nonnegative _ _,tv_le_one _ _⟩

theorem d6_error_le_worst_case (q : ℕ) (M : D6Machine q) (π : D6Policy q) (i : D6Label q) :
    d6Error q M π i ≤ d6WorstCaseError q M := by
  apply le_csSup
  · refine ⟨1,?_⟩
    rintro x ⟨ip,rfl⟩
    exact (d6_error_bounds q M ip.2 ip.1).2
  · exact Set.mem_range_self (i,π)

theorem d6_worst_case_error_bounds (q : ℕ) (M : D6Machine q) :
    0 ≤ d6WorstCaseError q M ∧ d6WorstCaseError q M ≤ 1 := by
  constructor
  · exact (d6_error_bounds q M (d6ZeroPolicy q) (d6ZeroLabel q)).1.trans
      (d6_error_le_worst_case q M _ _)
  · apply csSup_le
    · exact ⟨_,Set.mem_range_self (d6ZeroLabel q,d6ZeroPolicy q)⟩
    · rintro x ⟨ip,rfl⟩
      exact (d6_error_bounds q M ip.2 ip.1).2

/-- Both optimization domains have actual inhabitants, and the infimum and
    supremum are bounded real quantities for every natural q, including0. -/
theorem d6_minimax_error_bounds (q : ℕ) : 0 ≤ d6MinimaxError q ∧ d6MinimaxError q ≤ 1 := by
  have hne : (Set.range (d6WorstCaseError q)).Nonempty :=
    ⟨_,Set.mem_range_self (d6ConstantMachine q)⟩
  have hb : BddBelow (Set.range (d6WorstCaseError q)) := by
    refine ⟨0,?_⟩
    rintro x ⟨M,rfl⟩
    exact (d6_worst_case_error_bounds q M).1
  constructor
  · apply le_csInf hne
    rintro x ⟨M,rfl⟩
    exact (d6_worst_case_error_bounds q M).1
  · exact (csInf_le hb (Set.mem_range_self (d6ConstantMachine q))).trans
      (d6_worst_case_error_bounds q _).2

/-- Point preparations suffice for a uniform upper bound, including all
    mixtures, with the same chosen machine and policy. -/
theorem d6_preparation_error_le_worst (q : ℕ) (M : D6Machine q) (π : D6Policy q)
    (ρ : Distribution (D6Label q)) :
    tv (preparationLaw M π ρ) (preparationLaw (idealMachine (d6Response q)) π ρ) ≤
      d6WorstCaseError q M :=
  preparation_error_bound M _ π (d6_error_le_worst_case q M π) ρ

theorem d6_deterministic_error_is_failure (q : ℕ) (M : D6Machine q)
    (π : DeterministicPolicy (D6Label q) (D6Label q)) (i : D6Label q) :
    d6Error q M (deterministicPolicy π) i=
      1-transcriptLaw M (deterministicPolicy π) i (idealTranscript (d6Response q) π i) :=
  deterministic_error_is_failure M _ π i

end DegreeSix.Causal

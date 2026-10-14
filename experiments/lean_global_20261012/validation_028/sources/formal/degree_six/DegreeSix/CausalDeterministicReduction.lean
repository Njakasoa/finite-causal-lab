import DegreeSix.MeasurableSeededTester

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical
open MeasureTheory

abbrev D6DeterministicPolicy (q : ℕ) := DeterministicPolicy (D6Label q) (D6Label q)

def d6ZeroDeterministicPolicy (q : ℕ) : D6DeterministicPolicy q :=
  fun _ _ => d6ZeroLabel q

def d6DeterministicWorstCaseError (q : ℕ) (M : D6Machine q) : ℝ :=
  sSup (Set.range (fun ip : D6Label q × D6DeterministicPolicy q =>
    d6Error q M (deterministicPolicy ip.2) ip.1))

theorem d6_deterministic_error_le_sup (q : ℕ) (M : D6Machine q)
    (i : D6Label q) (d : D6DeterministicPolicy q) :
    d6Error q M (deterministicPolicy d) i ≤ d6DeterministicWorstCaseError q M := by
  apply le_csSup
  · refine ⟨1,?_⟩
    rintro x ⟨ip,rfl⟩
    exact (d6_error_bounds q M _ _).2
  · exact Set.mem_range_self (i,d)

/-- Every behavioral tester is a common mixture of deterministic tables.
    Its supremum is exactly the deterministic finite supremum. -/
theorem d6_worst_case_equals_deterministic (q : ℕ) (M : D6Machine q) :
    d6WorstCaseError q M=d6DeterministicWorstCaseError q M := by
  apply le_antisymm
  · apply csSup_le
    · exact ⟨_,Set.mem_range_self (d6ZeroLabel q,d6ZeroPolicy q)⟩
    · rintro x ⟨ip,rfl⟩
      exact behavioral_tv_bound_from_deterministic M (idealMachine (d6Response q)) ip.1
        (fun d => d6_deterministic_error_le_sup q M ip.1 d) ip.2
  · apply csSup_le
    · exact ⟨_,Set.mem_range_self (d6ZeroLabel q,d6ZeroDeterministicPolicy q)⟩
    · rintro x ⟨ip,rfl⟩
      exact d6_error_le_worst_case q M (deterministicPolicy ip.2) ip.1

/-- Finite nonempty labels and tables give a genuine worst tester,
    with no compactness or optimization hypothesis. -/
theorem d6_worst_case_attained_deterministically (q : ℕ) (M : D6Machine q) :
    ∃ i : D6Label q, ∃ d : D6DeterministicPolicy q,
      d6Error q M (deterministicPolicy d) i=d6WorstCaseError q M := by
  let f : D6Label q × D6DeterministicPolicy q → ℝ :=
    fun ip => d6Error q M (deterministicPolicy ip.2) ip.1
  obtain ⟨ip,_,hip⟩ := Finset.exists_max_image Finset.univ f
    ⟨(d6ZeroLabel q,d6ZeroDeterministicPolicy q),Finset.mem_univ _⟩
  refine ⟨ip.1,ip.2,?_⟩
  rw [d6_worst_case_equals_deterministic]
  apply le_antisymm (d6_deterministic_error_le_sup q M ip.1 ip.2)
  apply csSup_le
  · exact ⟨_,Set.mem_range_self ip⟩
  · rintro x ⟨jp,rfl⟩
    exact hip jp (Finset.mem_univ _)

theorem d6_finite_seeded_error_le_worst {Ξ : Type*} [Fintype Ξ]
    (q : ℕ) (M : D6Machine q) (i : D6Label q) (ρ : Distribution Ξ)
    (d : Ξ → D6DeterministicPolicy q) :
    tv (seededTranscriptLaw M ρ d i)
      (seededTranscriptLaw (idealMachine (d6Response q)) ρ d i) ≤ d6WorstCaseError q M :=
  finite_seeded_tv_bound M _ i (fun e => d6_error_le_worst_case q M (deterministicPolicy e) i) ρ d

theorem d6_measurable_seeded_error_le_worst {Ξ : Type*} [MeasurableSpace Ξ]
    (q : ℕ) (M : D6Machine q) (i : D6Label q) (μ : Measure Ξ)
    [IsProbabilityMeasure μ] (d : Ξ → D6DeterministicPolicy q)
    (hd : ∀ e, MeasurableSet (d ⁻¹' {e})) :
    tv (measurableSeededTranscriptLaw M μ d hd i)
      (measurableSeededTranscriptLaw (idealMachine (d6Response q)) μ d hd i) ≤
        d6WorstCaseError q M :=
  measurable_seeded_tv_bound M _ i (fun e => d6_error_le_worst_case q M (deterministicPolicy e) i) μ d hd

/-- Even after allowing arbitrary independent measurable seed spaces, a
    constant deterministic program attains the original worst-case error. -/
theorem d6_measurable_seeded_worst_attained {Ξ : Type*} [MeasurableSpace Ξ]
    (q : ℕ) (M : D6Machine q) (μ : Measure Ξ) [IsProbabilityMeasure μ] :
    ∃ i : D6Label q, ∃ d : Ξ → D6DeterministicPolicy q,
      ∃ hd : ∀ e, MeasurableSet (d ⁻¹' {e}),
        tv (measurableSeededTranscriptLaw M μ d hd i)
          (measurableSeededTranscriptLaw (idealMachine (d6Response q)) μ d hd i)=
            d6WorstCaseError q M := by
  obtain ⟨i,e,he⟩ := d6_worst_case_attained_deterministically q M
  have hd : ∀ f, MeasurableSet ((fun _ : Ξ => e) ⁻¹' {f}) := by
    intro f
    by_cases hf : e=f <;> simp [hf]
  refine ⟨i,(fun _ => e),hd,?_⟩
  rw [measurable_seeded_constant_transcript,measurable_seeded_constant_transcript]
  exact he

abbrev D6SeededProgram (q : ℕ) (Ξ : Type*) [MeasurableSpace Ξ] :=
  {d : Ξ → D6DeterministicPolicy q // ∀ e, MeasurableSet (d ⁻¹' {e})}

def d6SeededWorstCaseError {Ξ : Type*} [MeasurableSpace Ξ]
    (q : ℕ) (M : D6Machine q) (μ : Measure Ξ) [IsProbabilityMeasure μ] : ℝ :=
  sSup (Set.range (fun ip : D6Label q × D6SeededProgram q Ξ =>
    tv (measurableSeededTranscriptLaw M μ ip.2.val ip.2.property ip.1)
      (measurableSeededTranscriptLaw (idealMachine (d6Response q)) μ
        ip.2.val ip.2.property ip.1)))

/-- Any independent probability space for a measurable tester program
    gives exactly the original operational worst-case value. -/
theorem d6_seeded_worst_case_equals_behavioral {Ξ : Type*} [MeasurableSpace Ξ]
    (q : ℕ) (M : D6Machine q) (μ : Measure Ξ) [IsProbabilityMeasure μ] :
    d6SeededWorstCaseError q M μ=d6WorstCaseError q M := by
  obtain ⟨i,d,hd,he⟩ := d6_measurable_seeded_worst_attained q M μ
  unfold d6SeededWorstCaseError
  apply le_antisymm
  · apply csSup_le
    · exact ⟨_,Set.mem_range_self (i,(⟨d,hd⟩ : D6SeededProgram q Ξ))⟩
    · rintro x ⟨ip,rfl⟩
      exact d6_measurable_seeded_error_le_worst q M ip.1 μ ip.2.val ip.2.property
  · rw [← he]
    apply le_csSup
    · refine ⟨1,?_⟩
      rintro x ⟨ip,rfl⟩
      exact tv_le_one _ _
    · exact ⟨(i,(⟨d,hd⟩ : D6SeededProgram q Ξ)),rfl⟩

end DegreeSix.Causal

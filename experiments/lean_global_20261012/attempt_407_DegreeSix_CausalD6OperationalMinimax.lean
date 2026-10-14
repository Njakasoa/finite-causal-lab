import DegreeSix.CausalD6ControlledCalendar

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal

/-- A true integer tensor minimizer and its spectral calendar produce one
    admissible controlled machine attaining the original worst-case bound.
    The machine is selected before every preparation and tester. -/
theorem d6_exists_machine_spectral_worst (q : ℕ) :
    ∃ M : D6Machine q, d6WorstCaseError q M=1-1/(Tensor.integerMinimum q)^3 := by
  obtain ⟨A,hA,_,hmin⟩ := Tensor.integer_minimum_attained q
  obtain ⟨f,_,b,_,hs,_⟩ := d6_integer_tensor_spectral_realization q A hA
  have hu := d6_controlled_worst_case_upper q f b (1/(Tensor.norm (Tensor.castTensor A))^3) hs
  rw [← hmin] at hu
  exact ⟨d6ControlledCalendar q f b,le_antisymm hu (d6_worst_case_spectral_lower_bound q _)⟩

/-- Equality with the actual infimum over common machines and supremum
    over all labels and independent behavioral adaptive policies. No tensor
    expression was inserted into the definition of this minimax. -/
theorem d6_minimax_spectral_formula (q : ℕ) :
    d6MinimaxError q=1-1/(Tensor.integerMinimum q)^3 := by
  apply le_antisymm
  · obtain ⟨M,hM⟩ := d6_exists_machine_spectral_worst q
    have hb : BddBelow (Set.range (d6WorstCaseError q)) := by
      refine ⟨0,?_⟩
      rintro x ⟨N,rfl⟩
      exact (d6_worst_case_error_bounds q N).1
    have h : d6MinimaxError q ≤ d6WorstCaseError q M := csInf_le hb (Set.mem_range_self M)
    rwa [hM] at h
  · exact d6_minimax_spectral_lower_bound q

theorem d6_minimax_attained (q : ℕ) :
    ∃ M : D6Machine q, d6WorstCaseError q M=d6MinimaxError q := by
  obtain ⟨M,hM⟩ := d6_exists_machine_spectral_worst q
  exact ⟨M,hM.trans (d6_minimax_spectral_formula q).symm⟩

end DegreeSix.Causal

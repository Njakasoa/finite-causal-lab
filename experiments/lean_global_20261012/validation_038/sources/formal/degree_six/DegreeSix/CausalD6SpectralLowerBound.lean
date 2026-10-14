import DegreeSix.CausalCalendarSpectralOptimality

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal

theorem d6_calendar_inverse_cube_le_minimum (q : ℕ) (f : Calendar (D6Label q) D6State) :
    1/(Tensor.norm (Tensor.castTensor (calendarTensor f)))^3 ≤
      1/(Tensor.integerMinimum q)^3 := by
  have hm := Tensor.integer_minimum_positive q
  have hb := Tensor.integer_minimum_le q (d6_calendar_tensor_mem q f)
  exact div_le_div_of_nonneg_left (by norm_num : (0 : ℝ) ≤ 1) (pow_pos hm 3)
    (pow_le_pow_left₀ hm.le hb 3)

/-- A lower bound on the original behavioral worst-case error of every
    common machine. It is derived through zero-action transcripts only. -/
theorem d6_worst_case_spectral_lower_bound (q : ℕ) (M : D6Machine q) :
    1-1/(Tensor.integerMinimum q)^3 ≤ d6WorstCaseError q M := by
  obtain ⟨f,b,_,hs⟩ := d6_calendar_success_from_worst q M
  have hnonneg : 0 ≤ 1-d6WorstCaseError q M :=
    sub_nonneg.mpr (d6_worst_case_error_bounds q M).2
  have h := (calendar_uniform_success_le_inverse_cube f b _ hnonneg hs).trans
    (d6_calendar_inverse_cube_le_minimum q f)
  linarith

theorem d6_minimax_spectral_lower_bound (q : ℕ) :
    1-1/(Tensor.integerMinimum q)^3 ≤ d6MinimaxError q := by
  apply le_csInf (show (Set.range (d6WorstCaseError q)).Nonempty from
    ⟨_,Set.mem_range_self (d6ConstantMachine q)⟩)
  rintro x ⟨M,rfl⟩
  exact d6_worst_case_spectral_lower_bound q M

end DegreeSix.Causal

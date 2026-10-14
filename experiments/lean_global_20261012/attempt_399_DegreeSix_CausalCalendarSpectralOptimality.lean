import DegreeSix.CausalCalendarSpectralBound
import DegreeSix.CausalCalendarSpectralAttainment
import DegreeSix.CausalCalendarRealization

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical
variable {L : Type*} [Fintype L] [Nonempty L]

theorem calendar_uniform_success_le_inverse_cube (f : Calendar L D6State)
    (b : CalendarEmissions L D6State) (s : ℝ) (hs : 0 ≤ s)
    (hb : ∀ i, s ≤ b 0 (f 0 i) i*(b 1 (f 1 i) i*b 2 (f 2 i) i)) :
    s ≤ 1/(Tensor.norm (Tensor.castTensor (calendarTensor f)))^3 := by
  let r : ℝ := s^((3 : ℝ)⁻¹)
  have hr : 0 ≤ r := Real.rpow_nonneg hs _
  have hc : r^3=s := Real.rpow_inv_natCast_pow hs (by decide : (3 : ℕ) ≠ 0)
  have hn := calendar_tensor_norm_positive f
  have hm := calendar_spectral_bound f b r hr (by intro i; rw [hc]; exact hb i)
  have hp := pow_le_pow_left₀ (mul_nonneg hr hn.le) hm 3
  rw [mul_pow,hc,one_pow] at hp
  exact (le_div_iff₀ (pow_pos hn 3)).mpr hp

theorem calendar_spectral_upper_label (f : Calendar L D6State)
    (b : CalendarEmissions L D6State) :
    ∃ i, b 0 (f 0 i) i*(b 1 (f 1 i) i*b 2 (f 2 i) i) ≤
      1/(Tensor.norm (Tensor.castTensor (calendarTensor f)))^3 := by
  obtain ⟨i,_,hi⟩ := Finset.exists_min_image Finset.univ
    (fun i => b 0 (f 0 i) i*(b 1 (f 1 i) i*b 2 (f 2 i) i)) Finset.univ_nonempty
  refine ⟨i,calendar_uniform_success_le_inverse_cube f b _ ?_ ?_⟩
  · exact mul_nonneg ((b 0 _).nonnegative i)
      (mul_nonneg ((b 1 _).nonnegative i) ((b 2 _).nonnegative i))
  · intro j
    exact hi j (Finset.mem_univ j)

/-- The guaranteed constant-action success is exactly the inverse cube
    of the actual tensor norm: an admissible supported calendar attains it,
    and every normalized calendar has some label at or below it. -/
theorem calendar_spectral_optimality (f : Calendar L D6State) :
    ∃ b : CalendarEmissions L D6State, CalendarSupported f b ∧
      (∀ i, 1/(Tensor.norm (Tensor.castTensor (calendarTensor f)))^3 ≤
        b 0 (f 0 i) i*(b 1 (f 1 i) i*b 2 (f 2 i) i)) ∧
      ∀ c : CalendarEmissions L D6State, ∃ i,
        c 0 (f 0 i) i*(c 1 (f 1 i) i*c 2 (f 2 i) i) ≤
          1/(Tensor.norm (Tensor.castTensor (calendarTensor f)))^3 := by
  obtain ⟨b,hb,hs⟩ := calendar_spectral_attainment f
  exact ⟨b,hb,hs,calendar_spectral_upper_label f⟩

theorem d6_integer_tensor_spectral_realization (q : ℕ) (A : Tensor.IntegerTensor)
    (hA : A∈Tensor.integerDomain q) :
    ∃ f : Calendar (D6Label q) D6State, calendarTensor f=A ∧
      ∃ b : CalendarEmissions (D6Label q) D6State, CalendarSupported f b ∧
        (∀ i, 1/(Tensor.norm (Tensor.castTensor A))^3 ≤
          b 0 (f 0 i) i*(b 1 (f 1 i) i*b 2 (f 2 i) i)) ∧
        ∀ c : CalendarEmissions (D6Label q) D6State, ∃ i,
          c 0 (f 0 i) i*(c 1 (f 1 i) i*c 2 (f 2 i) i) ≤
            1/(Tensor.norm (Tensor.castTensor A))^3 := by
  obtain ⟨f,hf⟩ := (d6_tensor_iff_calendar q A).mp hA
  refine ⟨f,hf,?_⟩
  simpa only [hf] using calendar_spectral_optimality f

end DegreeSix.Causal

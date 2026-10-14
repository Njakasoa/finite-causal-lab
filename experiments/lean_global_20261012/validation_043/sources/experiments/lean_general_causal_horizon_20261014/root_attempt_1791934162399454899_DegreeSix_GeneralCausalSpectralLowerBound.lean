import DegreeSix.GeneralCausalNormalForm
import DegreeSix.GeneralCausalCalendarSpectralBound
import DegreeSix.GeneralCausalExecution
import DegreeSix.GeneralTensorGHIntegerDomain

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical

theorem integer_minimum_positive {m T q r : ℕ} (hm : 0 < m) (hT : 0 < T)
    (hn : 0 < m * q + r) : 0 < DegreeSix.GeneralTensor.integerMinimum m T q r := by
  obtain ⟨A, hA, _, he⟩ := DegreeSix.GeneralTensor.integer_minimum_attained
    (T := T) (q := q) (r := r) hm
  have hex : ∃ e, 0 < A e := by
    by_contra hnA
    have hz : ∀ e, A e = 0 := by
      intro e
      have hh := not_exists.mp hnA e
      omega
    change (∑ e, A e) = m * q + r at hA
    simp only [hz, Finset.sum_const_zero] at hA
    omega
  obtain ⟨e, hepos⟩ := hex
  rw [he]
  exact tensor_norm_positive_of_cell hm hT _ e (by
    change (0 : ℝ) < (A e : ℝ)
    exact_mod_cast hepos)

variable {m T q r : ℕ} {L : Type*} [Fintype L] [Nonempty L]

theorem calendar_success_le_inverse_integer_minimum (hm : 0 < m) (hT : 0 < T)
    (hcard : Fintype.card L = m * q + r)
    (f : Calendar T L (Fin m)) (b : CalendarEmissions T L (Fin m))
    (s : ℝ) (hs : 0 ≤ s) (hsuccess : ∀ i, s ≤ calendarSuccess f b i) :
    s ≤ 1 / (DegreeSix.GeneralTensor.integerMinimum m T q r) ^ T := by
  have hmem : tensorNat f ∈ DegreeSix.GeneralTensor.integerDomain m T q r := by
    change (∑ e, tensorNat f e) = m * q + r
    exact (tensor_mass f).trans hcard
  have hn : 0 < m * q + r := by
    rw [← hcard]
    exact Fintype.card_pos
  have hM := integer_minimum_positive hm hT hn
  have hle := DegreeSix.GeneralTensor.integer_minimum_le hm hmem
  have hpow : (DegreeSix.GeneralTensor.integerMinimum m T q r) ^ T ≤
      (DegreeSix.GeneralTensor.norm (tensor f)) ^ T :=
    pow_le_pow_left₀ hM.le hle T
  exact (calendar_success_le_inverse_norm_power hm hT f b s hs hsuccess).trans
    (one_div_le_one_div_of_le (pow_pos hM T) hpow)

/-- The state type is exactly `Fin m`. A constant-action tester and one
    point preparation already force this bound for every common machine. -/
theorem exists_label_constant_success_le_inverse_integer_minimum {A : Type*}
    (hm : 0 < m) (hT : 0 < T) (hcard : Fintype.card L = m * q + r)
    (M : Machine T L (Fin m) A L) (a : A) :
    ∃ i : L, constantSuccessProbability M a i i ≤
      1 / (DegreeSix.GeneralTensor.integerMinimum m T q r) ^ T := by
  let : Nonempty (Fin m) := ⟨⟨0, hm⟩⟩
  obtain ⟨i, _, hi⟩ := Finset.exists_min_image Finset.univ
    (fun i => constantSuccessProbability M a i i)
    ⟨Classical.choice inferInstance, Finset.mem_univ _⟩
  obtain ⟨f, b, _, hdom⟩ := exists_calendar_normal_form M a
  refine ⟨i, calendar_success_le_inverse_integer_minimum hm hT hcard f b
    (constantSuccessProbability M a i i) (constant_success_nonnegative M a i i) ?_⟩
  intro j
  exact (hi j (Finset.mem_univ _)).trans (hdom j)

theorem exists_label_transcript_success_le_inverse_integer_minimum {A : Type*} [Fintype A]
    (hm : 0 < m) (hT : 0 < T) (hcard : Fintype.card L = m * q + r)
    (M : Machine T L (Fin m) A L) (a : A) :
    ∃ i : L, transcriptLaw M (deterministicPolicy (constantDeterministicPolicy a)) i
      (constantTranscript a i) ≤ 1 / (DegreeSix.GeneralTensor.integerMinimum m T q r) ^ T := by
  simpa only [constant_transcript_probability] using
    exists_label_constant_success_le_inverse_integer_minimum hm hT hcard M a

end DegreeSix.GeneralCausal

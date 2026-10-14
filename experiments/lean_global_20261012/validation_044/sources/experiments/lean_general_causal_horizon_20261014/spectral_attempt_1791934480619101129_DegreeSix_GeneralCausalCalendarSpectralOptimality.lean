import DegreeSix.GeneralCausalCalendarSpectralAttainment
import DegreeSix.GeneralCausalCalendarRealization
import DegreeSix.GeneralTensorGHIntegerDomain

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open DegreeSix.GeneralTensor
variable {m T : ℕ} {L : Type*} [Fintype L] [Nonempty L]

theorem calendar_spectral_upper_label (hm : 0 < m) (hT : 0 < T)
    (f : Calendar T L (Fin m)) (b : CalendarEmissions T L (Fin m)) :
    ∃ i, calendarSuccess f b i ≤ 1 / (DegreeSix.GeneralTensor.norm (tensor f)) ^ T := by
  obtain ⟨i, _, hi⟩ := Finset.exists_min_image Finset.univ
    (calendarSuccess f b) Finset.univ_nonempty
  refine ⟨i, calendar_success_le_inverse_norm_power hm hT f b _
    (calendar_success_nonnegative f b i) ?_⟩
  intro j
  exact hi j (Finset.mem_univ j)

/-- The common-success optimum of a fixed calendar is attained and equals
the inverse `T`-th power of its genuine independent-mode tensor norm. -/
theorem calendar_spectral_optimality (hm : 0 < m) (hT : 2 ≤ T)
    (f : Calendar T L (Fin m)) :
    ∃ b : CalendarEmissions T L (Fin m), CalendarSupported f b ∧
      (∀ i, 1 / (DegreeSix.GeneralTensor.norm (tensor f)) ^ T ≤ calendarSuccess f b i) ∧
      ∀ c : CalendarEmissions T L (Fin m), ∃ i,
        calendarSuccess f c i ≤ 1 / (DegreeSix.GeneralTensor.norm (tensor f)) ^ T := by
  obtain ⟨b, hb, hs⟩ := calendar_spectral_attainment hm hT f
  exact ⟨b, hb, hs, calendar_spectral_upper_label hm (by omega) f⟩

/-- Every natural tensor of the displayed mass has a supported spectral
realization on the original finite label type, with matching upper bound. -/
theorem integer_tensor_spectral_realization (hm : 0 < m) (hT : 2 ≤ T)
    (A : IntegerTensor m T) (hA : (∑ e, A e) = Fintype.card L) :
    ∃ f : Calendar T L (Fin m), tensorNat f = A ∧
      ∃ b : CalendarEmissions T L (Fin m), CalendarSupported f b ∧
        (∀ i, 1 / (DegreeSix.GeneralTensor.norm (integerToReal A)) ^ T ≤
          calendarSuccess f b i) ∧
        ∀ c : CalendarEmissions T L (Fin m), ∃ i,
          calendarSuccess f c i ≤ 1 / (DegreeSix.GeneralTensor.norm (integerToReal A)) ^ T := by
  let f := realizedCalendar A hA
  have hf : tensorNat f = A := realized_calendar_tensorNat A hA
  have ht : tensor f = integerToReal A := realized_calendar_tensor A hA
  refine ⟨f, hf, ?_⟩
  simpa only [ht] using calendar_spectral_optimality hm hT f

/-- A genuine minimizer over all natural tensors, not only balanced or GH
tensors, yields a supported calendar attaining the inverse integer minimum. -/
theorem integer_minimum_calendar_attainment {q r : ℕ} (hm : 0 < m) (hT : 2 ≤ T)
    (hcard : Fintype.card L = m * q + r) :
    ∃ f : Calendar T L (Fin m), ∃ b : CalendarEmissions T L (Fin m),
      CalendarSupported f b ∧
      DegreeSix.GeneralTensor.norm (tensor f) = integerMinimum m T q r ∧
      ∀ i, 1 / (integerMinimum m T q r) ^ T ≤ calendarSuccess f b i := by
  obtain ⟨A, hA, _, he⟩ := integer_minimum_attained (T := T) hm
  have hmass : (∑ e, A e) = Fintype.card L := hA.trans hcard.symm
  let f := realizedCalendar A hmass
  have hnorm : DegreeSix.GeneralTensor.norm (tensor f) = integerMinimum m T q r := by
    rw [realized_calendar_tensor, ← he]
  obtain ⟨b, hb, hs⟩ := calendar_spectral_attainment hm hT f
  refine ⟨f, b, hb, hnorm, ?_⟩
  simpa only [hnorm] using hs

end DegreeSix.GeneralCausal

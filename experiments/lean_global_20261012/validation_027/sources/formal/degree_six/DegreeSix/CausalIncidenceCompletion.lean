import DegreeSix.CausalCalendarTensor

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical
variable {L S : Type*} [Fintype L]

/-- Complete a subprobability without rescaling any of its weights. -/
def fillProbability (w : L → ℝ) (hw : ∀ i, 0 ≤ w i) (hs : (∑ i, w i) ≤ 1)
    (i0 : L) : Distribution L :=
  ⟨fun i => w i+(1-∑ j, w j)*pure i0 i,
    fun i => add_nonneg (hw i) (mul_nonneg (sub_nonneg.mpr hs) ((pure i0).nonnegative i)),by
      rw [Finset.sum_add_distrib,← Finset.mul_sum,(pure i0).normalized]
      ring⟩

theorem fill_probability_dominates (w : L → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hs : (∑ i, w i) ≤ 1) (i0 i : L) : w i ≤ fillProbability w hw hs i0 i := by
  change w i ≤ w i+(1-∑ j, w j)*pure i0 i
  exact le_add_of_nonneg_right (mul_nonneg (sub_nonneg.mpr hs) ((pure i0).nonnegative i))

theorem fill_probability_zero (w : L → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hs : (∑ i, w i) ≤ 1) (i0 i : L) (hi : w i=0) (hne : i≠i0) :
    fillProbability w hw hs i0 i=0 := by
  change w i+(1-∑ j, w j)*pure i0 i=0
  simp only [hi,pure,hne,ite_false,mul_zero,add_zero]

def blockRepresentative [Nonempty L] (f : L → S) (s : S) : L :=
  if h : ∃ i, f i=s then Classical.choose h else Classical.choice inferInstance

theorem block_representative_mem [Nonempty L] (f : L → S) (s : S) (h : ∃ i, f i=s) :
    f (blockRepresentative f s)=s := by
  rw [blockRepresentative,dite_eq_left h]
  exact Classical.choose_spec h

def completedCalendarEmissions [Nonempty L] (f : Calendar L D6State)
    (w : Fin 3 → D6State → L → ℝ) (hw : ∀ t s i, 0 ≤ w t s i)
    (hs : ∀ t s, (∑ i, w t s i) ≤ 1) : CalendarEmissions L D6State :=
  fun t s => fillProbability (w t s) (hw t s) (hs t s) (blockRepresentative (f t) s)

theorem completed_calendar_dominates [Nonempty L] (f : Calendar L D6State)
    (w : Fin 3 → D6State → L → ℝ) (hw : ∀ t s i, 0 ≤ w t s i)
    (hs : ∀ t s, (∑ i, w t s i) ≤ 1) (t : Fin 3) (s : D6State) (i : L) :
    w t s i ≤ completedCalendarEmissions f w hw hs t s i :=
  fill_probability_dominates _ _ _ _ _

theorem completed_calendar_supported [Nonempty L] (f : Calendar L D6State)
    (w : Fin 3 → D6State → L → ℝ) (hw : ∀ t s i, 0 ≤ w t s i)
    (hs : ∀ t s, (∑ i, w t s i) ≤ 1)
    (hz : ∀ t s i, f t i≠s → w t s i=0) :
    CalendarSupported f (completedCalendarEmissions f w hw hs) := by
  intro t s h i hi
  apply fill_probability_zero _ _ _ _ _ (hz t s i hi)
  intro he
  apply hi
  rw [he]
  exact block_representative_mem (f t) s h

end DegreeSix.Causal

import DegreeSix.CausalCalendarMachine

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical
variable {L S : Type*} [Fintype L]

theorem map_weight_ge_of_fixed (d : Distribution L) (f : L → L) (i : L)
    (h : f i=i) : d i≤map f d i := by
  have hs := Finset.single_le_sum
    (s := Finset.univ) (f := fun j => d j*pure (f j) i)
    (fun j _ => mul_nonneg (d.nonnegative j) ((pure (f j)).nonnegative i)) (Finset.mem_univ i)
  simpa [map,bind,pure,h] using hs

theorem map_weight_zero_of_avoided (d : Distribution L) (f : L → L) (i : L)
    (h : ∀ j, f j≠i) : map f d i=0 := by
  simp only [map,bind,pure]
  apply Finset.sum_eq_zero
  intro j _
  simp [(h j).symm]

/-- Keep all labels in the block; send other labels to one representative.
    This avoids division even when the block originally had zero mass. -/
def blockRedirect (f : L → S) (s : S) (h : ∃ i, f i=s) (i : L) : L :=
  if f i=s then i else Classical.choose h

omit [Fintype L] in
theorem block_redirect_mem (f : L → S) (s : S) (h : ∃ i, f i=s) (i : L) :
    f (blockRedirect f s h i)=s := by
  unfold blockRedirect
  split
  · assumption
  · exact Classical.choose_spec h

/-- Empty blocks retain an arbitrary normalized line. Occupied blocks
    receive all mass in their own fiber, including zero-mass fibers. -/
def prunedEmission (f : L → S) (s : S) (d : Distribution L) : Distribution L :=
  if h : ∃ i, f i=s then map (blockRedirect f s h) d else d

theorem pruned_emission_dominates (f : L → S) (s : S) (d : Distribution L)
    (i : L) (hi : f i=s) : d i≤prunedEmission f s d i := by
  have h : ∃ j, f j=s := ⟨i,hi⟩
  simp only [prunedEmission,dite_eq_left h]
  apply map_weight_ge_of_fixed
  simp [blockRedirect,hi]

theorem pruned_emission_support (f : L → S) (s : S) (d : Distribution L)
    (h : ∃ i, f i=s) (j : L) (hj : f j≠s) : prunedEmission f s d j=0 := by
  simp only [prunedEmission,dite_eq_left h]
  apply map_weight_zero_of_avoided
  intro i he
  exact hj (he ▸ block_redirect_mem f s h i)

def prunedCalendarEmissions (f : Calendar L S) (b : CalendarEmissions L S) :
    CalendarEmissions L S := fun t s => prunedEmission (f t) s (b t s)

theorem pruned_calendar_support (f : Calendar L S) (b : CalendarEmissions L S)
    (t : Fin 3) (s : S) (h : ∃ i, f t i=s) (j : L) (hj : f t j≠s) :
    prunedCalendarEmissions f b t s j=0 :=
  pruned_emission_support (f t) s (b t s) h j hj

end DegreeSix.Causal

import DegreeSix.GeneralTensorIGOrientationTransport
import Mathlib.Data.Fintype.EquivFin

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor

/-- True fibers count exactly the designated high states. -/
theorem high_true_fiber_card {m : ℕ} (high : Fin m → Bool) :
    Fintype.card {i : Fin m // high i = true} = highSize high := by
  rw [Fintype.card_subtype]
  rfl

/-- False fibers count the complementary low states. -/
theorem high_false_fiber_card {m : ℕ} (high : Fin m → Bool) :
    Fintype.card {i : Fin m // high i = false} = lowSize high := by
  rw [Fintype.card_subtype]
  unfold lowSize
  congr 1
  ext i
  simp only [Finset.mem_filter, Finset.mem_univ, true_and]
  cases high i <;> decide

/-- Equal high cardinalities give equal fibers of both Boolean values. -/
theorem high_fiber_cards_eq {m : ℕ} (high hcanon : Fin m → Bool)
    (hh : highSize high = highSize hcanon) (b : Bool) :
    Fintype.card {i : Fin m // high i = b} =
      Fintype.card {i : Fin m // hcanon i = b} := by
  cases b
  · rw [high_false_fiber_card, high_false_fiber_card]
    have h1 := low_high_sizes high
    have h2 := low_high_sizes hcanon
    omega
  · rw [high_true_fiber_card, high_true_fiber_card]
    exact hh

/-- A permutation is constructed by independently matching the two fibers.
Its direction follows the pullback convention used for tensor relabeling. -/
def highAlignmentPermutation {m : ℕ} (high hcanon : Fin m → Bool)
    (hh : highSize high = highSize hcanon) : Equiv.Perm (Fin m) :=
  Equiv.ofFiberEquiv (fun b : Bool => Fintype.equivOfCardEq
    (high_fiber_cards_eq hcanon high hh.symm b))

theorem high_alignment_permutation_apply {m : ℕ}
    (high hcanon : Fin m → Bool) (hh : highSize high = highSize hcanon)
    (i : Fin m) : high (highAlignmentPermutation high hcanon hh i) = hcanon i := by
  exact Equiv.ofFiberEquiv_map _ i

/-- The independent orientation is sent to one given common high group. -/
def canonicalOrientationPermutation {m T : ℕ}
    (high : Fin T → Fin m → Bool) (hcanon : Fin m → Bool)
    (hh : ∀ t, highSize (high t) = highSize hcanon) :
    Fin T → Equiv.Perm (Fin m) :=
  fun t => highAlignmentPermutation (high t) hcanon (hh t)

theorem relabel_high_canonical {m T : ℕ}
    (high : Fin T → Fin m → Bool) (hcanon : Fin m → Bool)
    (hh : ∀ t, highSize (high t) = highSize hcanon) :
    relabelHigh (canonicalOrientationPermutation high hcanon hh) high = fun _ => hcanon := by
  funext t i
  exact high_alignment_permutation_apply (high t) hcanon (hh t) i

/-- No orientation permutation is a premise: each one is constructed from
finite fiber cardinalities. The assertion also covers the empty set of modes. -/
theorem exists_canonical_orientation {m T r : ℕ}
    (high : Fin T → Fin m → Bool) (hcanon : Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r) (hc : highSize hcanon = r) :
    ∃ σ : Fin T → Equiv.Perm (Fin m), relabelHigh σ high = fun _ => hcanon := by
  let heq : ∀ t, highSize (high t) = highSize hcanon := fun t => (hh t).trans hc.symm
  exact ⟨canonicalOrientationPermutation high hcanon heq,
    relabel_high_canonical high hcanon heq⟩

theorem relabel_high_canonical_inverse {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (high : Fin T → Fin m → Bool)
    (hcanon : Fin m → Bool) (hσ : relabelHigh σ high = fun _ => hcanon) :
    relabelHigh (fun t => (σ t).symm) (fun _ => hcanon) = high := by
  rw [← hσ, relabel_high_inverse]

end DegreeSix.GeneralTensor

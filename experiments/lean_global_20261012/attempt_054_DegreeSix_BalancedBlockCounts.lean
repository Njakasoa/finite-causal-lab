import DegreeSix.CloneBlocks

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Blocks
open scoped BigOperators

variable {I : Type*} [DecidableEq I]

omit [DecidableEq I] in
/-- A balanced block whose mean is strictly between two consecutive integers
    uses exactly those two degree levels. This holds for every finite block. -/
theorem balanced_two_levels (S : Finset I) (D : I → ℕ) (b : ℕ)
    (hb : ∀ i ∈ S, ∀ j ∈ S, D i≤D j+1)
    (hl : S.card*b<∑ i ∈ S, D i) (hu : (∑ i ∈ S, D i)<S.card*(b+1)) :
    ∀ i ∈ S, b≤D i ∧ D i≤b+1 := by
  intro i hi
  constructor
  · by_contra hn
    have hj : ∀ j ∈ S, D j≤b := by
      intro j hj
      have h := hb j hj i hi
      omega
    have hs := Finset.sum_le_sum hj
    have hc : (∑ _j ∈ S, b)=S.card*b := by simp
    rw [hc] at hs
    omega
  · by_contra hn
    have hj : ∀ j ∈ S, b+1≤D j := by
      intro j hj
      have h := hb i hi j hj
      omega
    have hs := Finset.sum_le_sum hj
    have hc : (∑ _j ∈ S, (b+1))=S.card*(b+1) := by simp
    rw [hc] at hs
    omega

theorem two_level_sum (S : Finset I) (D : I → ℕ) (b : ℕ)
    (hD : ∀ i ∈ S, b≤D i ∧ D i≤b+1) :
    (∑ i ∈ S, D i)=S.card*b+(S.filter (fun i => D i=b+1)).card := by
  have he : ∀ i ∈ S, D i=b+if D i=b+1 then 1 else 0 := by
    intro i hi
    have h := hD i hi
    split_ifs <;> omega
  calc
    _ = ∑ i ∈ S, (b+if D i=b+1 then 1 else 0) := Finset.sum_congr rfl he
    _ = _ := by
      rw [Finset.sum_add_distrib,Finset.card_filter]
      simp only [Finset.sum_const,nsmul_eq_mul,Nat.cast_id]

/-- Divisibility of the marked count follows from exact block cardinality
    and sum, rather than an assumption that the final clone is replicated. -/
theorem replicated_mark_count (S : Finset I) (D : I → ℕ) (b s N j : ℕ)
    (hD : ∀ i ∈ S, b≤D i ∧ D i≤b+1) (hcard : S.card=s*N)
    (hsum : (∑ i ∈ S, D i)=s*(N*b+j)) :
    (S.filter (fun i => D i=b+1)).card=s*j := by
  have h := two_level_sum S D b hD
  rw [hcard,hsum] at h
  nlinarith

end DegreeSix.Blocks

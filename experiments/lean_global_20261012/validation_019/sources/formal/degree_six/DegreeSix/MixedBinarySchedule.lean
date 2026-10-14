import DegreeSix.BinarySchedule

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.FiniteAssignment
open scoped BigOperators

def splitHigh (a : ℕ) (t : Fin 3) : ℕ := a/3+if t.val<a%3 then 1 else 0

theorem split_high_sum (a : ℕ) : (∑ t, splitHigh a t)=a := by
  simp only [Fin.sum_univ_three,splitHigh,Fin.val_zero,Fin.val_one,Fin.val_two]
  split_ifs <;> omega

theorem split_high_bounds (a b H : ℕ) (h : 3*H=a+2*b) (t : Fin 3) :
    splitHigh a t≤a ∧ splitHigh a t≤H ∧ H-splitHigh a t≤b := by
  have ht := t.isLt
  unfold splitHigh
  split_ifs <;> omega

/-- A mixed schedule with a rows in layer one and b rows in layer two,
    and exactly H high incidences in every mode. All counts may vanish. -/
theorem exists_mixed_binary_schedule (a b H : ℕ) (h : 3*H=a+2*b) :
    ∃ s : (Fin a ⊕ Fin b) → Fin 3 → Fin 2,
      (∀ r, (∑ t, (s (Sum.inl r) t).val)=1) ∧
      (∀ r, (∑ t, (s (Sum.inr r) t).val)=2) ∧
      ∀ t, fiberCount (fun r => s r t) 1=H := by
  classical
  have hb (t : Fin 3) := split_high_bounds a b H h t
  obtain ⟨s0,h0,hc0⟩ := exists_binary_schedule 0 a (splitHigh a)
    (fun t => (hb t).1) (by simpa using split_high_sum a)
  have hs1 : (∑ t, (H-splitHigh a t))=2*b := by
    have he : (∑ t, (H-splitHigh a t))+(∑ t, splitHigh a t)=3*H := by
      rw [← Finset.sum_add_distrib]
      simp only [Nat.sub_add_cancel (hb _).2.1,Finset.sum_const,Finset.card_univ,
        Fintype.card_fin,smul_eq_mul]
    rw [split_high_sum] at he
    omega
  obtain ⟨s1,h1,hc1⟩ := exists_binary_schedule 1 b (fun t => H-splitHigh a t)
    (fun t => (hb t).2.2) (by simpa using hs1)
  refine ⟨Sum.elim s0 s1,h0,h1,?_⟩
  intro t
  unfold fiberCount
  rw [Fintype.sum_sum_type]
  change fiberCount (fun r => s0 r t) 1+fiberCount (fun r => s1 r t) 1=H
  rw [hc0,hc1,Nat.add_sub_of_le (hb t).2.1]

/-- Refine the mixed binary pattern to individual labels while preserving
    every row's layer. Only row mass and uniform type totals are required. -/
theorem exists_mixed_typed_schedule {C : Type*} [Fintype C] [DecidableEq C]
    (a b H : ℕ) (h : 3*H=a+2*b)
    (side : Fin 3 → C → Fin 2) (d : Fin 3 → C → ℕ)
    (hrow : ∀ t, (∑ c, d t c)=a+b)
    (hhigh : ∀ t, (∑ c, if side t c=1 then d t c else 0)=H) :
    ∃ v : (Fin a ⊕ Fin b) → Fin 3 → C,
      (∀ r, (∑ t, (side t (v (Sum.inl r) t)).val)=1) ∧
      (∀ r, (∑ t, (side t (v (Sum.inr r) t)).val)=2) ∧
      ∀ t c, fiberCount (fun r => v r t) c=d t c := by
  classical
  obtain ⟨s,hs0,hs1,hsc⟩ := exists_mixed_binary_schedule a b H h
  have hex (t : Fin 3) : ∃ f : (Fin a ⊕ Fin b) → C,
      (∀ r, side t (f r)=s r t) ∧ ∀ c, fiberCount f c=d t c := by
    apply exists_refined_assignment (fun r => s r t) (side t) (d t)
    intro u
    fin_cases u
    · change fiberCount (fun r => s r t) 0=(∑ c, if side t c=0 then d t c else 0)
      have ht := binary_fiber_total (fun r => s r t)
      have hw := binary_weight_total (side t) (d t)
      rw [Fintype.card_sum,Fintype.card_fin,Fintype.card_fin,hsc] at ht
      rw [hrow,hhigh] at hw
      omega
    · change fiberCount (fun r => s r t) 1=(∑ c, if side t c=1 then d t c else 0)
      rw [hhigh]
      exact hsc t
  choose f hf hfc using hex
  refine ⟨fun r t => f t r,?_,?_,hfc⟩
  · intro r
    simp only [hf]
    exact hs0 r
  · intro r
    simp only [hf]
    exact hs1 r

end DegreeSix.FiniteAssignment

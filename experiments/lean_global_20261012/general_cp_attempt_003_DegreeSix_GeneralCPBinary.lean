import DegreeSix.BinarySchedule

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCP
open scoped BigOperators
open DegreeSix.FiniteAssignment

/-- A greedy first column includes all full rows and only positive rows.
The finite mode type, the layer index, and the counts may be degenerate. -/
theorem exists_first_column {Mode : Type*} [Fintype Mode] [DecidableEq Mode]
    (N j : ℕ) (H : Mode → ℕ) (hH : ∀ t, H t ≤ N + 1)
    (hs : (∑ t, H t) = j * (N + 1)) :
    ∃ S : Finset Mode, S.card = j ∧
      (∀ t ∈ S, 0 < H t) ∧ (∀ t, H t = N + 1 → t ∈ S) := by
  classical
  let full : Finset Mode := Finset.univ.filter (fun t => H t = N + 1)
  let positive : Finset Mode := Finset.univ.filter (fun t => 0 < H t)
  have hfp : full ⊆ positive := by
    intro t ht
    simp only [full, positive, Finset.mem_filter, Finset.mem_univ, true_and] at *
    omega
  have hfullsum : (∑ t ∈ full, H t) = full.card * (N + 1) := by
    calc
      _ = ∑ _t ∈ full, (N + 1) := by
        apply Finset.sum_congr rfl
        intro t ht
        exact (Finset.mem_filter.mp ht).2
      _ = _ := by simp
  have hfullle : full.card * (N + 1) ≤ j * (N + 1) := by
    rw [← hfullsum, ← hs]
    exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ full)
      (fun _ _ _ => Nat.zero_le _)
  have hfullcard : full.card ≤ j := Nat.le_of_mul_le_mul_right hfullle (by omega)
  have hpositivesum : (∑ t ∈ positive, H t) = ∑ t, H t := by
    apply Finset.sum_subset (Finset.subset_univ positive)
    intro t _ ht
    have hn : ¬ 0 < H t := by simpa [positive] using ht
    omega
  have hpositivele : j * (N + 1) ≤ positive.card * (N + 1) := by
    calc
      _ = positive.sum H := hs.symm.trans hpositivesum.symm
      _ ≤ _ := by
        simpa only [nsmul_eq_mul, Nat.cast_id] using
          (Finset.sum_le_card_nsmul positive H (N + 1) (fun t _ => hH t))
  have hpositivecard : j ≤ positive.card :=
    Nat.le_of_mul_le_mul_right hpositivele (by omega)
  obtain ⟨S, hfS, hSp, hSc⟩ :=
    Finset.exists_subsuperset_card_eq hfp hfullcard hpositivecard
  refine ⟨S, hSc, ?_, ?_⟩
  · intro t ht
    exact (Finset.mem_filter.mp (hSp ht)).2
  · intro t ht
    apply hfS
    simp [full, ht]

/-- CP.2 binary realization for arbitrary finite mode types. The construction
is induction on the natural mass; zero mass, j=0, and j=card Mode are included.
For positive mass the hypotheses themselves force j≤card Mode. -/
theorem exists_binary_schedule {Mode : Type*} [Fintype Mode] [DecidableEq Mode]
    (N j : ℕ) (H : Mode → ℕ) (hH : ∀ t, H t ≤ N)
    (hs : (∑ t, H t) = j * N) :
    ∃ b : Fin N → Mode → Fin 2,
      (∀ x, (∑ t, (b x t).val) = j) ∧
      ∀ t, fiberCount (fun x => b x t) 1 = H t := by
  classical
  induction N generalizing H with
  | zero =>
      refine ⟨fun x => Fin.elim0 x, ?_, ?_⟩
      · intro x
        exact Fin.elim0 x
      · intro t
        have ht := hH t
        simp only [fiberCount, Finset.univ_eq_empty, Finset.sum_empty]
        omega
  | succ N ih =>
      obtain ⟨S, hSc, hSpos, hSfull⟩ := exists_first_column N j H hH hs
      let indicator : Mode → ℕ := fun t => if t ∈ S then 1 else 0
      let H' : Mode → ℕ := fun t => H t - indicator t
      have hindicator : (∑ t, indicator t) = j := by
        simpa [indicator, ← Finset.sum_filter] using hSc
      have hindle (t : Mode) : indicator t ≤ H t := by
        by_cases ht : t ∈ S
        · have hh := hSpos t ht
          simp only [indicator, ite_eq_left ht]
          omega
        · simp [indicator, ht]
      have hH' (t : Mode) : H' t ≤ N := by
        have hh := hH t
        by_cases ht : t ∈ S
        · simp only [H', indicator, ite_eq_left ht]
          omega
        · have hn : H t ≠ N + 1 := fun he => ht (hSfull t he)
          simp only [H', indicator, ite_eq_right ht, Nat.sub_zero]
          omega
      have hsumadd : (∑ t, H' t) + (∑ t, indicator t) = ∑ t, H t := by
        rw [← Finset.sum_add_distrib]
        apply Finset.sum_congr rfl
        intro t _
        exact Nat.sub_add_cancel (hindle t)
      have hsum' : (∑ t, H' t) = j * N := by
        rw [hindicator, hs, Nat.mul_succ] at hsumadd
        exact Nat.add_right_cancel hsumadd
      obtain ⟨b, hb, hbc⟩ := ih H' hH' hsum'
      let first : Mode → Fin 2 := fun t => if t ∈ S then 1 else 0
      refine ⟨Fin.cases first b, ?_, ?_⟩
      · intro x
        refine Fin.cases ?_ (fun y => ?_) x
        · calc
            _ = ∑ t, indicator t := by
              apply Finset.sum_congr rfl
              intro t _
              by_cases ht : t ∈ S <;> simp [first, indicator, ht]
            _ = j := hindicator
        · exact hb y
      · intro t
        unfold fiberCount
        rw [Fin.sum_univ_succ]
        change (if first t = 1 then 1 else 0) + fiberCount (fun x => b x t) 1 = H t
        rw [hbc]
        have hi : (if first t = 1 then 1 else 0) = indicator t := by
          by_cases ht : t ∈ S <;> simp [first, indicator, ht]
        rw [hi]
        exact Nat.add_sub_of_le (hindle t)

/-- Refine each binary mode pattern into arbitrary individual labels. Only
per-mode mass and the global layer moment are assumed; labels or types may
be absent and individual degrees may vanish. -/
theorem exists_typed_schedule {Mode Label : Type*}
    [Fintype Mode] [DecidableEq Mode] [Fintype Label] [DecidableEq Label]
    (N j : ℕ) (side : Mode → Label → Fin 2) (d : Mode → Label → ℕ)
    (hrow : ∀ t, (∑ i, d t i) = N)
    (hhigh : (∑ t, ∑ i, if side t i = 1 then d t i else 0) = j * N) :
    ∃ v : Fin N → Mode → Label,
      (∀ x, (∑ t, (side t (v x t)).val) = j) ∧
      ∀ t i, fiberCount (fun x => v x t) i = d t i := by
  classical
  let H : Mode → ℕ := fun t => ∑ i, if side t i = 1 then d t i else 0
  have hH (t : Mode) : H t ≤ N := by
    rw [← hrow t]
    apply Finset.sum_le_sum
    intro i _
    split <;> omega
  obtain ⟨b, hb, hbc⟩ := exists_binary_schedule N j H hH hhigh
  have hex (t : Mode) : ∃ f : Fin N → Label,
      (∀ x, side t (f x) = b x t) ∧ ∀ i, fiberCount f i = d t i := by
    apply exists_refined_assignment (fun x => b x t) (side t) (d t)
    intro a
    fin_cases a
    · change fiberCount (fun x => b x t) 0 =
        (∑ i, if side t i = 0 then d t i else 0)
      have ht := binary_fiber_total (fun x => b x t)
      have hw := binary_weight_total (side t) (d t)
      rw [hrow t] at hw
      rw [Fintype.card_fin, hbc] at ht
      change _ + H t = N at hw
      omega
    · exact hbc t
  choose f hf hfc using hex
  refine ⟨fun x t => f t x, ?_, hfc⟩
  intro x
  simp only [hf]
  exact hb x

end DegreeSix.GeneralCP

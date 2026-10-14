import DegreeSix.FiniteAssignment

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.FiniteAssignment
open scoped BigOperators

/-- Splitting a natural multiplicity table into its two types loses no mass. -/
theorem binary_weight_total {C : Type*} [Fintype C] (side : C → Fin 2) (d : C → ℕ) :
    (∑ c, if side c=0 then d c else 0)+(∑ c, if side c=1 then d c else 0)=∑ c, d c := by
  classical
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro c _
  generalize side c=a
  fin_cases a <;> simp

theorem binary_fiber_total {I : Type*} [Fintype I] (f : I → Fin 2) :
    fiberCount f 0+fiberCount f 1=Fintype.card I := by
  classical
  unfold fiberCount
  rw [← Finset.sum_add_distrib]
  calc
    _ = ∑ _i : I, (1 : ℕ) := by
      apply Finset.sum_congr rfl
      intro i _
      generalize f i=a
      fin_cases a <;> simp
    _ = _ := by simp

def modePattern (l : Fin 2) (a t : Fin 3) : Fin 2 :=
  if a=t then (if l=0 then 1 else 0) else (if l=0 then 0 else 1)

theorem mode_pattern_weight (l : Fin 2) (a : Fin 3) :
    (∑ t, (modePattern l a t).val)=l.val+1 := by
  fin_cases l <;> fin_cases a <;> decide

/-- Every three-mode binary degree table of row weight one or two has a
    finite schedule. All N, including zero, and zero type counts are covered. -/
theorem exists_binary_schedule (l : Fin 2) (N : ℕ) (H : Fin 3 → ℕ)
    (hH : ∀ t, H t≤N) (hs : (∑ t, H t)=(l.val+1)*N) :
    ∃ b : Fin N → Fin 3 → Fin 2,
      (∀ r, (∑ t, (b r t).val)=l.val+1) ∧
      ∀ t, fiberCount (fun r => b r t) 1=H t := by
  classical
  let k : Fin 3 → ℕ := fun t => if l=0 then H t else N-H t
  have hk : (∑ t, k t)=N := by
    fin_cases l
    · simpa [k] using hs
    · have hadd : (∑ t, (N-H t))+(∑ t, H t)=3*N := by
        rw [← Finset.sum_add_distrib]
        simp only [Nat.sub_add_cancel (hH _),Finset.sum_const,Finset.card_univ,
          Fintype.card_fin,smul_eq_mul]
      have hs' : (∑ t, H t)=2*N := by simpa using hs
      change (∑ t, (N-H t))=N
      omega
  obtain ⟨g,hg⟩ := exists_assignment (I:=Fin N) k (by simpa using hk.symm)
  refine ⟨fun r t => modePattern l (g r) t,fun r => mode_pattern_weight l (g r),?_⟩
  intro t
  fin_cases l
  · change fiberCount (fun r => modePattern 0 (g r) t) 1=H t
    have he : fiberCount (fun r => modePattern 0 (g r) t) 1=fiberCount g t := by
      unfold fiberCount
      apply Finset.sum_congr rfl
      intro r _
      by_cases h : g r=t <;> simp [modePattern,h]
    rw [he,hg]
    rfl
  · change fiberCount (fun r => modePattern 1 (g r) t) 1=H t
    have he : fiberCount (fun r => modePattern 1 (g r) t) 0=fiberCount g t := by
      unfold fiberCount
      apply Finset.sum_congr rfl
      intro r _
      by_cases h : g r=t <;> simp [modePattern,h]
    have htotal := binary_fiber_total (fun r => modePattern 1 (g r) t)
    rw [he,hg] at htotal
    have hgt : k t=N-H t := rfl
    rw [hgt,Fintype.card_fin] at htotal
    have ht := hH t
    omega

/-- Realize any prescribed label degrees whose per-mode sums equal N and
    whose global high count equals the required row weight times N. -/
theorem exists_typed_schedule {C : Type*} [Fintype C] [DecidableEq C]
    (l : Fin 2) (N : ℕ) (side : Fin 3 → C → Fin 2) (d : Fin 3 → C → ℕ)
    (hrow : ∀ t, (∑ c, d t c)=N)
    (hhigh : (∑ t, ∑ c, if side t c=1 then d t c else 0)=(l.val+1)*N) :
    ∃ v : Fin N → Fin 3 → C,
      (∀ r, (∑ t, (side t (v r t)).val)=l.val+1) ∧
      ∀ t c, fiberCount (fun r => v r t) c=d t c := by
  classical
  let H : Fin 3 → ℕ := fun t => ∑ c, if side t c=1 then d t c else 0
  have hH : ∀ t, H t≤N := by
    intro t
    rw [← hrow t]
    apply Finset.sum_le_sum
    intro c _
    split <;> omega
  obtain ⟨b,hb,hbc⟩ := exists_binary_schedule l N H hH hhigh
  have hex (t : Fin 3) : ∃ f : Fin N → C,
      (∀ r, side t (f r)=b r t) ∧ ∀ c, fiberCount f c=d t c := by
    apply exists_refined_assignment (fun r => b r t) (side t) (d t)
    intro a
    fin_cases a
    · change fiberCount (fun r => b r t) 0=(∑ c, if side t c=0 then d t c else 0)
      have ht := binary_fiber_total (fun r => b r t)
      have hw := binary_weight_total (side t) (d t)
      rw [hrow t] at hw
      rw [Fintype.card_fin,hbc] at ht
      change _+H t=N at hw
      omega
    · exact hbc t
  choose f hf hfc using hex
  refine ⟨fun r t => f t r,?_,hfc⟩
  intro r
  simp only [hf]
  exact hb r

end DegreeSix.FiniteAssignment

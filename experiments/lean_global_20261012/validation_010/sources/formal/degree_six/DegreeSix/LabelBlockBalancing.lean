import DegreeSix.IntegerBlockBalancing

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Partitions
open scoped BigOperators

variable {I C : Type*} [Fintype I] [DecidableEq I]

def blockKey (g : Fin 3 → I → C) (r : Fin 3 × I) : Fin 3 × C := (r.1,g r.1 r.2)

def degreeCharge (a : C → ℝ) (g : Fin 3 → I → C) (D : (Fin 3 × I) → ℕ) :
    Populations.Population I := fun t i => (D (t,i) : ℝ)-a (g t i)

def swapLabels (t : Fin 3) (i j : I) : LabelPermutations I :=
  fun r => if r=t then Equiv.swap i j else Equiv.refl I

omit [Fintype I] in
theorem swap_labels_preserves_categories (g : Fin 3 → I → C) (t : Fin 3) (i j : I)
    (hg : g t i=g t j) : ∀ r k, g r (swapLabels t i j r k)=g r k := by
  intro r k
  by_cases hr : r=t
  · subst r
    simp only [swapLabels,ite_true]
    by_cases hi : k=i
    · subst k
      rw [Equiv.swap_apply_left,hg]
    by_cases hj : k=j
    · subst k
      rw [Equiv.swap_apply_right,hg]
    · rw [Equiv.swap_apply_of_ne_of_ne hi hj]
  · simp [swapLabels,hr]

omit [Fintype I] in
/-- A unit degree transfer is exactly a convex mixture with a permitted
    within-block label swap, including the common fractional charge offset. -/
theorem charge_transfer_mix (a : C → ℝ) (g : Fin 3 → I → C)
    (D : (Fin 3 × I) → ℕ) (t : Fin 3) (i j : I)
    (hg : g t i=g t j) (hd : D (t,j)+2≤D (t,i)) :
    degreeCharge a g (Blocks.transfer D (t,i) (t,j))=
      Populations.mixPopulation (1/((D (t,i) : ℝ)-(D (t,j) : ℝ)))
        (degreeCharge a g D) (permuteLabels (swapLabels t i j) (degreeCharge a g D)) := by
  have hne : i≠j := by
    intro he
    subst j
    omega
  have hr : (D (t,j) : ℝ)+2≤(D (t,i) : ℝ) := by exact_mod_cast hd
  have hw := Coupling.balancing_weight hr
  funext r k
  by_cases ht : r=t
  · subst r
    by_cases hi : k=i
    · subst k
      simp only [degreeCharge,Blocks.transfer,ite_true,Populations.mixPopulation,
        permuteLabels,swapLabels,Equiv.swap_apply_left]
      rw [Nat.cast_sub (by omega : 1≤D (t,i)),Nat.cast_one,← hg]
      nlinarith [hw.2.2.1]
    by_cases hj : k=j
    · subst k
      simp only [degreeCharge,Blocks.transfer,Prod.mk.injEq,true_and,Ne.symm hne,
        ite_false,ite_true,Populations.mixPopulation,permuteLabels,swapLabels,
        Equiv.swap_apply_right,Nat.cast_add,Nat.cast_one,hg]
      nlinarith [hw.2.2.2]
    · simp only [degreeCharge,Blocks.transfer,Prod.mk.injEq,true_and,hi,hj,
        ite_false,Populations.mixPopulation,permuteLabels,swapLabels,ite_true,
        Equiv.swap_apply_of_ne_of_ne hi hj]
      ring
  · have hri : (r,k)≠(t,i) := by intro he; exact ht (congrArg Prod.fst he)
    have hrj : (r,k)≠(t,j) := by intro he; exact ht (congrArg Prod.fst he)
    simp only [degreeCharge,Blocks.transfer,hri,hrj,ite_false,Populations.mixPopulation,
      permuteLabels,swapLabels,ht,Equiv.refl_apply]
    ring

theorem block_moves_profile_certificate {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {g : Fin 3 → I → C} (a : C → ℝ)
    {D E : (Fin 3 × I) → ℕ} {R : ℝ} (h : Blocks.Moves (blockKey g) D E)
    (hc : ProfileCertificate u allowed g (degreeCharge a g D) R) :
    ProfileCertificate u allowed g (degreeCharge a g E) R := by
  induction h with
  | refl => exact hc
  | step prior x y hγ hd ih =>
    obtain ⟨t,i⟩ := x
    obtain ⟨r,j⟩ := y
    have ht : t=r := congrArg Prod.fst hγ
    subst r
    have hg : g t i=g t j := congrArg Prod.snd hγ
    rw [charge_transfer_mix a g _ t i j hg hd]
    apply profile_certificate_permute_mix ih (swapLabels t i j)
      (swap_labels_preserves_categories g t i j hg)
    · exact (Coupling.balancing_weight (by exact_mod_cast hd)).1
    · exact (Coupling.balancing_weight (by exact_mod_cast hd)).2.1

/-- Every finite integer degree profile is balanced within its mode/category
    blocks by an actual terminating comparison chain. All block degree sums
    are preserved, and the final admissible real coupling has the same bound. -/
theorem exists_balanced_profile_certificate {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} (g : Fin 3 → I → C) (a : C → ℝ)
    (D : (Fin 3 × I) → ℕ) (R : ℝ)
    (hc : ProfileCertificate u allowed g (degreeCharge a g D) R) :
    ∃ E, ProfileCertificate u allowed g (degreeCharge a g E) R ∧
      (∀ t i j, g t i=g t j → E (t,i)≤E (t,j)+1) ∧
      (∀ w : (Fin 3 × C) → ℝ,
        (∑ r, (E r : ℝ)*w (blockKey g r))=∑ r, (D r : ℝ)*w (blockKey g r)) ∧
      Blocks.Moves (blockKey g) D E := by
  obtain ⟨E,h,hb⟩ := Blocks.exists_balanced_moves (blockKey g) D
  refine ⟨E,block_moves_profile_certificate a h hc,?_,Blocks.moves_block_moment h,h⟩
  intro t i j hg
  exact hb (t,i) (t,j) (Prod.ext rfl hg)

theorem exists_balanced_bounded_profile_certificate {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} (g : Fin 3 → I → C) (a : C → ℝ)
    (D : (Fin 3 × I) → ℕ) (R : ℝ) (L U : (Fin 3 × C) → ℕ)
    (hc : ProfileCertificate u allowed g (degreeCharge a g D) R)
    (hD : ∀ r, L (blockKey g r)≤D r ∧ D r≤U (blockKey g r)) :
    ∃ E, ProfileCertificate u allowed g (degreeCharge a g E) R ∧
      (∀ t i j, g t i=g t j → E (t,i)≤E (t,j)+1) ∧
      (∀ r, L (blockKey g r)≤E r ∧ E r≤U (blockKey g r)) ∧
      (∀ w : (Fin 3 × C) → ℝ,
        (∑ r, (E r : ℝ)*w (blockKey g r))=∑ r, (D r : ℝ)*w (blockKey g r)) ∧
      Blocks.Moves (blockKey g) D E := by
  obtain ⟨E,hc',hb,hm,h⟩ := exists_balanced_profile_certificate g a D R hc
  exact ⟨E,hc',hb,Blocks.moves_bounds h L U hD,hm,h⟩

end DegreeSix.Partitions

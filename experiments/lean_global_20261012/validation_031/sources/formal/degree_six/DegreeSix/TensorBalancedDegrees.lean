import DegreeSix.TensorMarginBalancing

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def BalancedDegrees (D : DegreeTable) : Prop := ∀ t i j, D (t,i)≤D (t,j)+1

/-- At the prescribed total mass, the only two balanced natural margin levels
    are exactly q and q+1, for every q, including q=0. -/
theorem balanced_degrees_levels (q : ℕ) (D : DegreeTable)
    (hs : ∀ t, (∑ i, D (t,i))=16*q+10) (hb : BalancedDegrees D) :
    ∀ t i, q≤D (t,i) ∧ D (t,i)≤q+1 := by
  intro t i
  apply DegreeSix.Blocks.balanced_two_levels Finset.univ (fun i => D (t,i)) q
    (fun i _ j _ => hb t i j)
  · simp only [Finset.card_univ,Fintype.card_fin,hs]
    omega
  · simp only [Finset.card_univ,Fintype.card_fin,hs]
    omega
  · exact Finset.mem_univ i

theorem balanced_degrees_high_count (q : ℕ) (D : DegreeTable)
    (hs : ∀ t, (∑ i, D (t,i))=16*q+10) (hb : BalancedDegrees D) (t : Fin 3) :
    (Finset.univ.filter (fun i => D (t,i)=q+1)).card=10 := by
  have he := DegreeSix.Blocks.two_level_sum Finset.univ (fun i => D (t,i)) q
    (fun i _ => balanced_degrees_levels q D hs hb t i)
  simp only [Finset.card_univ,Fintype.card_fin,hs] at he
  omega

theorem balanced_degrees_low_count (q : ℕ) (D : DegreeTable)
    (hs : ∀ t, (∑ i, D (t,i))=16*q+10) (hb : BalancedDegrees D) (t : Fin 3) :
    (Finset.univ.filter (fun i => D (t,i)=q)).card=6 := by
  have h (i : Labels) : (if D (t,i)=q then (1 : ℕ) else 0)+
      (if D (t,i)=q+1 then 1 else 0)=1 := by
    have hi := balanced_degrees_levels q D hs hb t i
    split_ifs <;> omega
  have he := Finset.sum_congr (s₁ := Finset.univ) rfl (fun i _ => h i)
  rw [Finset.sum_add_distrib] at he
  have hl : (∑ i : Labels, if D (t,i)=q then (1 : ℕ) else 0)=
      (Finset.univ.filter (fun i => D (t,i)=q)).card := by rw [Finset.card_filter]
  have hh : (∑ i : Labels, if D (t,i)=q+1 then (1 : ℕ) else 0)=10 := by
    rw [← Finset.card_filter,balanced_degrees_high_count q D hs hb t]
  rw [hl,hh] at he
  norm_num at he
  omega

/-- High/low types for a balanced tensor are derived from its degrees; they
    need not be prescribed or aligned with the D6 category map. -/
def degreeHigh (q : ℕ) (D : DegreeTable) (t : Fin 3) (i : Labels) : ℕ :=
  if D (t,i)=q+1 then 1 else 0

theorem balanced_degree_eq (q : ℕ) (D : DegreeTable)
    (hs : ∀ t, (∑ i, D (t,i))=16*q+10) (hb : BalancedDegrees D) (t : Fin 3) (i : Labels) :
    D (t,i)=q+degreeHigh q D t i := by
  have hi := balanced_degrees_levels q D hs hb t i
  unfold degreeHigh
  split_ifs <;> omega

theorem balanced_degree_high_sum (q : ℕ) (D : DegreeTable)
    (hs : ∀ t, (∑ i, D (t,i))=16*q+10) (hb : BalancedDegrees D) (t : Fin 3) :
    (∑ i, degreeHigh q D t i)=10 := by
  simp only [degreeHigh,← Finset.card_filter]
  exact balanced_degrees_high_count q D hs hb t

/-- Every feasible relaxed tensor has a competitor with no larger norm and
    exactly six low and ten high margins in each independent mode. -/
theorem exists_two_level_tensor (q : ℕ) {A : RealTensor} (hA : A∈relaxedDomain q) :
    ∃ (D : DegreeTable) (B : RealTensor), B∈relaxedDomain q ∧ HasMargins D B ∧
      norm B≤norm A ∧ BalancedDegrees D ∧
      (∀ t i, D (t,i)=q+degreeHigh q D t i) ∧
      (∀ t, (∑ i, degreeHigh q D t i)=10) := by
  obtain ⟨D,B,hB,hD,hN,hb⟩ := exists_balanced_tensor q hA
  have hs := has_margins_sum hB hD
  exact ⟨D,B,hB,hD,hN,hb,balanced_degree_eq q D hs hb,
    balanced_degree_high_sum q D hs hb⟩

/-- The actual relaxation minimum is attained by a tensor with the two
    prescribed margin levels. This is a theorem about relaxedMinimum itself. -/
theorem balanced_relaxed_minimum_attained (q : ℕ) :
    ∃ (D : DegreeTable) (B : RealTensor), B∈relaxedDomain q ∧ HasMargins D B ∧
      norm B=relaxedMinimum q ∧ BalancedDegrees D ∧
      (∀ t i, D (t,i)=q+degreeHigh q D t i) ∧
      (∀ t, (∑ i, degreeHigh q D t i)=10) := by
  obtain ⟨A,hA,_,he⟩ := relaxed_minimum_attained q
  obtain ⟨D,B,hB,hD,hN,hb,hl,hc⟩ := exists_two_level_tensor q hA
  have hmin : norm B=relaxedMinimum q := by
    apply le_antisymm
    · rw [he]
      exact hN
    · exact relaxed_minimum_le q hB
  exact ⟨D,B,hB,hD,hmin,hb,hl,hc⟩

end DegreeSix.Tensor

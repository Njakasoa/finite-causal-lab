import DegreeSix.PopulationFirstPhase

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Partitions
open scoped BigOperators

variable {I C : Type*} [Fintype I]

abbrev LabelPermutations (I : Type*) := Fin 3 → Equiv.Perm I

def permuteLabels (σ : LabelPermutations I) (p : Populations.Population I) :
    Populations.Population I := fun t i => p t (σ t i)

def permuteLabelWeights (σ : LabelPermutations I) (B : Populations.CategoryWeights I) :
    Populations.CategoryWeights I := fun l i j k => B l (σ 0 i) (σ 1 j) (σ 2 k)

def ProfileCertificate (u : Fin 2 → C → ℝ) (allowed : Fin 2 → C → C → C → Prop)
    (g : Fin 3 → I → C) (δ : Populations.Population I) (R : ℝ) : Prop :=
  ∃ B, LabeledFeasible u allowed g B ∧ ∀ p, labeledObjective B δ p≤R

theorem sum_permuted_pair (σ τ : Equiv.Perm I) (f : I → I → ℝ) :
    (∑ i, ∑ j, f (σ i) (τ j))=∑ i, ∑ j, f i j := by
  calc
    _ = ∑ i, ∑ j, f (σ i) j :=
      Finset.sum_congr rfl (fun i _ => Equiv.sum_comp τ (fun j => f (σ i) j))
    _ = _ := Equiv.sum_comp σ (fun i => ∑ j, f i j)

theorem sum_permuted_triple (σ : LabelPermutations I) (f : I → I → I → ℝ) :
    (∑ i, ∑ j, ∑ k, f (σ 0 i) (σ 1 j) (σ 2 k))=∑ i, ∑ j, ∑ k, f i j k := by
  calc
    _ = ∑ i, ∑ j, ∑ k, f (σ 0 i) j k :=
      Finset.sum_congr rfl (fun i _ => sum_permuted_pair (σ 1) (σ 2)
        (fun j k => f (σ 0 i) j k))
    _ = _ := Equiv.sum_comp (σ 0) (fun i => ∑ j, ∑ k, f i j k)

theorem labeled_objective_permute (σ : LabelPermutations I)
    (B : Populations.CategoryWeights I) (δ p : Populations.Population I) :
    labeledObjective (permuteLabelWeights σ B) (permuteLabels σ δ) (permuteLabels σ p)=
      labeledObjective B δ p := by
  unfold labeledObjective permuteLabels permuteLabelWeights
  congr 1
  · exact Finset.sum_congr rfl (fun t _ => Equiv.sum_comp (σ t)
      (fun i => 2*δ t i*p t i-3*(p t i)^2))
  · exact Finset.sum_congr rfl (fun l _ => sum_permuted_triple σ
      (fun i j k => B l i j k*(p 0 i+p 1 j+p 2 k)^2))

theorem label_margin_permute (σ : LabelPermutations I) (B : Populations.CategoryWeights I)
    (l : Fin 2) (t : Fin 3) (i : I) :
    Populations.categoryMargin (permuteLabelWeights σ B) l t i=
      Populations.categoryMargin B l t (σ t i) := by
  fin_cases t
  · exact sum_permuted_pair (σ 1) (σ 2) (fun j k => B l (σ 0 i) j k)
  · exact sum_permuted_pair (σ 0) (σ 2) (fun j k => B l j (σ 1 i) k)
  · exact sum_permuted_pair (σ 0) (σ 1) (fun j k => B l j k (σ 2 i))

theorem labeled_feasible_permute {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {g : Fin 3 → I → C}
    (σ : LabelPermutations I) (hσ : ∀ t i, g t (σ t i)=g t i)
    {B : Populations.CategoryWeights I} (hB : LabeledFeasible u allowed g B) :
    LabeledFeasible u allowed g (permuteLabelWeights σ B) := by
  refine ⟨fun l i j k => hB.1 l (σ 0 i) (σ 1 j) (σ 2 k),?_,?_⟩
  · intro l i j k hn
    exact hB.2.1 l (σ 0 i) (σ 1 j) (σ 2 k) (by simpa only [hσ] using hn)
  · intro l t i
    rw [label_margin_permute,hB.2.2,hσ]

theorem labeled_feasible_mix {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {g : Fin 3 → I → C}
    {B D : Populations.CategoryWeights I} {a : ℝ}
    (hB : LabeledFeasible u allowed g B) (hD : LabeledFeasible u allowed g D)
    (ha : 0≤a) (ha' : a≤1) : LabeledFeasible u allowed g (Populations.mixWeights a B D) := by
  refine ⟨fun l i j k => add_nonneg (mul_nonneg (sub_nonneg.mpr ha') (hB.1 l i j k))
    (mul_nonneg ha (hD.1 l i j k)),?_,?_⟩
  · intro l i j k hn
    simp [Populations.mixWeights,hB.2.1 l i j k hn,hD.2.1 l i j k hn]
  · intro l t i
    rw [Populations.margin_mix,hB.2.2,hD.2.2]
    ring

theorem labeled_objective_mix (a : ℝ) (B D : Populations.CategoryWeights I)
    (δ ε p : Populations.Population I) :
    labeledObjective (Populations.mixWeights a B D) (Populations.mixPopulation a δ ε) p=
      (1-a)*labeledObjective B δ p+a*labeledObjective D ε p := by
  have hl : (∑ t, ∑ i, (2*Populations.mixPopulation a δ ε t i*p t i-3*(p t i)^2))=
      (1-a)*(∑ t, ∑ i, (2*δ t i*p t i-3*(p t i)^2))+
        a*(∑ t, ∑ i, (2*ε t i*p t i-3*(p t i)^2)) := by
    calc
      _ = ∑ t, ∑ i, ((1-a)*(2*δ t i*p t i-3*(p t i)^2)+
          a*(2*ε t i*p t i-3*(p t i)^2)) := by
        apply Finset.sum_congr rfl
        intro t _
        apply Finset.sum_congr rfl
        intro i _
        unfold Populations.mixPopulation
        ring
      _ = _ := by simp only [Finset.sum_add_distrib,← Finset.mul_sum]
  unfold labeledObjective
  rw [hl]
  simp only [Populations.mixWeights,add_mul,mul_assoc,Finset.sum_add_distrib,← Finset.mul_sum]
  ring

theorem profile_certificate_permute {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {g : Fin 3 → I → C}
    {δ : Populations.Population I} {R : ℝ}
    (h : ProfileCertificate u allowed g δ R) (σ : LabelPermutations I)
    (hσ : ∀ t i, g t (σ t i)=g t i) :
    ProfileCertificate u allowed g (permuteLabels σ δ) R := by
  obtain ⟨B,hB,hR⟩ := h
  refine ⟨permuteLabelWeights σ B,labeled_feasible_permute σ hσ hB,?_⟩
  intro p
  let q := permuteLabels (fun t => (σ t).symm) p
  have he : permuteLabels σ q=p := by
    funext t i
    simp [q,permuteLabels]
  rw [← he,labeled_objective_permute]
  exact hR q

/-- Profile convexity on any finite label set, including all clone sizes.
    Support and layer margins are preserved for arbitrary real charges. -/
theorem profile_certificate_permute_mix {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {g : Fin 3 → I → C}
    {δ : Populations.Population I} {R a : ℝ}
    (h : ProfileCertificate u allowed g δ R) (σ : LabelPermutations I)
    (hσ : ∀ t i, g t (σ t i)=g t i) (ha : 0≤a) (ha' : a≤1) :
    ProfileCertificate u allowed g (Populations.mixPopulation a δ (permuteLabels σ δ)) R := by
  have h' := profile_certificate_permute h σ hσ
  obtain ⟨B,hB,hR⟩ := h
  obtain ⟨D,hD,hS⟩ := h'
  refine ⟨Populations.mixWeights a B D,labeled_feasible_mix hB hD ha ha',?_⟩
  intro p
  rw [labeled_objective_mix]
  have hh := add_le_add (mul_le_mul_of_nonneg_left (hR p) (sub_nonneg.mpr ha'))
    (mul_le_mul_of_nonneg_left (hS p) ha)
  have he : (1-a)*R+a*R=R := by ring
  simpa only [he] using hh

end DegreeSix.Partitions

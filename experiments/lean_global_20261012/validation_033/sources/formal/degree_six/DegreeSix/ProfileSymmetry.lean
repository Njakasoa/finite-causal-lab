import DegreeSix.ProfileComparison

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Coupling
open scoped BigOperators

abbrev LabelPermutations := Fin 3 → Equiv.Perm Labels

def relabelProfile (σ : LabelPermutations) (p : Potential) : Potential :=
  fun t i => p t (σ t i)

def relabelWeights (σ : LabelPermutations) (B : Weights) : Weights :=
  fun l i j k => B l (σ 0 i) (σ 1 j) (σ 2 k)

theorem sum_relabel_pair (σ τ : Equiv.Perm Labels) (f : Labels → Labels → ℝ) :
    (∑ i, ∑ j, f (σ i) (τ j))=∑ i, ∑ j, f i j := by
  calc
    _ = ∑ i, ∑ j, f (σ i) j := by
      apply Finset.sum_congr rfl
      intro i _
      exact Equiv.sum_comp τ (fun j => f (σ i) j)
    _ = _ := Equiv.sum_comp σ (fun i => ∑ j, f i j)

theorem total_relabel (σ : LabelPermutations) (B : Weights) :
    total (relabelWeights σ B)=total B := by
  unfold total relabelWeights
  apply Finset.sum_congr rfl
  intro l _
  calc
    _ = ∑ i, ∑ j, ∑ k, B l (σ 0 i) j k := by
      apply Finset.sum_congr rfl
      intro i _
      exact sum_relabel_pair (σ 1) (σ 2) (fun j k => B l (σ 0 i) j k)
    _ = _ := Equiv.sum_comp (σ 0) (fun i => ∑ j, ∑ k, B l i j k)

theorem dot_relabel (σ : LabelPermutations) (p q : Potential) :
    dot (relabelProfile σ p) (relabelProfile σ q)=dot p q := by
  unfold dot relabelProfile
  apply Finset.sum_congr rfl
  intro t _
  exact Equiv.sum_comp (σ t) (fun i => p t i*q t i)

theorem centered_relabel (σ : LabelPermutations) {p : Potential} (hp : centered p) :
    centered (relabelProfile σ p) := by
  intro t
  change (∑ i, p t (σ t i))=0
  rw [Equiv.sum_comp (σ t) (fun i => p t i)]
  exact hp t

theorem quadratic_relabel (σ : LabelPermutations) (B : Weights) (p : Potential) :
    quadratic (relabelWeights σ B) (relabelProfile σ p)=quadratic B p := by
  exact total_relabel σ (fun l i j k => B l i j k*
    ((p 0 i-p 1 j)*(p 0 i-p 1 j)+(p 0 i-p 2 k)*(p 0 i-p 2 k)+
      (p 1 j-p 2 k)*(p 1 j-p 2 k)))

theorem objective_relabel (σ : LabelPermutations) (B : Weights) (δ p : Potential) :
    objective (relabelWeights σ B) (relabelProfile σ δ) (relabelProfile σ p)=
      objective B δ p := by
  rw [objective,objective,dot_relabel,quadratic_relabel]

theorem bound_relabel (σ : LabelPermutations) {B : Weights} {δ : Potential} {R : ℝ}
    (h : EnergyBound B δ R) :
    EnergyBound (relabelWeights σ B) (relabelProfile σ δ) R := by
  intro p hp
  let q := relabelProfile (fun t => (σ t).symm) p
  have hq : centered q := centered_relabel _ hp
  have he : relabelProfile σ q=p := by
    funext t i
    simp [q,relabelProfile]
  rw [← he,objective_relabel]
  exact h q hq

theorem margin_relabel (σ : LabelPermutations) (B : Weights)
    (l : Fin 2) (t : Fin 3) (i : Labels) :
    margin (relabelWeights σ B) l t i=margin B l t (σ t i) := by
  fin_cases t
  · exact sum_relabel_pair (σ 1) (σ 2) (fun j k => B l (σ 0 i) j k)
  · exact sum_relabel_pair (σ 0) (σ 2) (fun j k => B l j (σ 1 i) k)
  · exact sum_relabel_pair (σ 0) (σ 1) (fun j k => B l j k (σ 2 i))

/-- Relabelings may exchange marked and unmarked labels. Only the low/high
    support and layer targets must be preserved. -/
def RespectsTypes (σ : LabelPermutations) : Prop :=
  (∀ l t i, target l t (σ t i)=target l t i) ∧
  (∀ l i j k, allowed l (σ 0 i) (σ 1 j) (σ 2 k) ↔ allowed l i j k)

theorem feasible_relabel {σ : LabelPermutations} (hσ : RespectsTypes σ)
    {B : Weights} (hB : Feasible B) : Feasible (relabelWeights σ B) := by
  refine ⟨fun l i j k => hB.1 l (σ 0 i) (σ 1 j) (σ 2 k),?_,?_⟩
  · intro l i j k hn
    exact hB.2.1 l (σ 0 i) (σ 1 j) (σ 2 k) (fun ha => hn ((hσ.2 l i j k).mp ha))
  · intro l t i
    rw [margin_relabel,hB.2.2,hσ.1]

/-- The actual fixed-dimensional balancing step: mixing a profile with a
    permitted permutation has an explicit feasible witness of no greater energy. -/
theorem permutation_mix_bound {σ : LabelPermutations} (hσ : RespectsTypes σ)
    {B : Weights} (hB : Feasible B) {δ : Potential} {R a : ℝ}
    (hR : EnergyBound B δ R) (ha : 0 ≤ a) (ha' : a ≤ 1) :
    ∃ C : Weights, Feasible C ∧
      EnergyBound C (mixProfile a δ (relabelProfile σ δ)) R := by
  refine ⟨mixWeights a B (relabelWeights σ B),
    feasible_mix ha ha' hB (feasible_relabel hσ hB),?_⟩
  have h := bound_mix ha ha' hR (bound_relabel σ hR)
  have hr : (1-a)*R+a*R=R := by ring
  simpa only [hr] using h

end DegreeSix.Coupling

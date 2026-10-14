import DegreeSix.PopulationEquivalence

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Partitions
open scoped BigOperators

variable {I C : Type*} [Fintype I] [Fintype C] [DecidableEq C]

omit [Fintype C] in
theorem count_eq_indicator (g : I → C) (c : C) :
    count g c=∑ i, if g i=c then (1 : ℝ) else 0 := by
  rw [← Finset.sum_filter]
  simp [count,fiber]

def cloneMap (g : Fin 3 → I → C) (s : ℕ) : Fin 3 → (I × Fin s) → C :=
  fun t i => g t i.1

omit [Fintype C] in
theorem count_clone (g : I → C) (s : ℕ) (c : C) :
    count (fun i : I × Fin s => g i.1) c=(s : ℝ)*count g c := by
  rw [count_eq_indicator,Fintype.sum_prod_type]
  change (∑ i : I, ∑ _k : Fin s, (if g i=c then (1 : ℝ) else 0))=_
  simp only [Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul]
  rw [← Finset.mul_sum,← count_eq_indicator]

omit [Fintype C] in
theorem clone_population (g : Fin 3 → I → C) (s : ℕ) :
    (fun t => count (cloneMap g s t))=(s : ℝ) • (fun t => count (g t)) := by
  funext t c
  exact count_clone (g t) s c

omit [DecidableEq C] in
theorem certificate_smul_iff (u : Fin 2 → C → ℝ)
    (allowed : Fin 2 → C → C → C → Prop) (δ : C → ℝ)
    (n : Populations.Population C) (R s : ℝ) (hs : 0<s) :
    Populations.Certificate u allowed δ (s • n) (s*R) ↔
      Populations.Certificate u allowed δ n R := by
  constructor
  · intro h
    have h' := Populations.certificate_smul h (le_of_lt (inv_pos.mpr hs))
    have hn : s⁻¹ • (s • n)=n := by
      rw [smul_smul,inv_mul_cancel₀ (ne_of_gt hs),one_smul]
    have hr : s⁻¹*(s*R)=R := by
      rw [← mul_assoc,inv_mul_cancel₀ (ne_of_gt hs),one_mul]
    simpa only [hn,hr] using h'
  · intro h
    exact Populations.certificate_smul h (le_of_lt hs)

/-- Exact replication at the level of all finite energy upper certificates.
    Each direction constructs a feasible witness. It applies to any category
    list and hence to mode-dependent charges encoded as (mode, category).
    Clones are mathematical comparison objects, not simulator memory. -/
theorem replication_certificate_iff (u : Fin 2 → C → ℝ)
    (allowed : Fin 2 → C → C → C → Prop) (g : Fin 3 → I → C)
    (hu : ∀ c, u 0 c+u 1 c=1) (δ : C → ℝ) (R : ℝ)
    (s : ℕ) (hs : 0<s) :
    (∃ B : Populations.CategoryWeights (I × Fin s),
      LabeledFeasible u allowed (cloneMap g s) B ∧
      ∀ p, labeledObjective B (fun t i => δ (g t i.1)) p≤(s : ℝ)*R) ↔
    (∃ B : Populations.CategoryWeights I,
      LabeledFeasible u allowed g B ∧
      ∀ p, labeledObjective B (fun t i => δ (g t i)) p≤R) := by
  refine (population_certificate_iff u allowed (cloneMap g s) hu δ ((s : ℝ)*R)).trans ?_
  rw [clone_population,certificate_smul_iff u allowed δ _ R s (by exact_mod_cast hs)]
  exact (population_certificate_iff u allowed g hu δ R).symm

end DegreeSix.Partitions

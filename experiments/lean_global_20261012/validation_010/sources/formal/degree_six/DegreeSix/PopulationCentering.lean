import DegreeSix.PopulationD6

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Partitions
open scoped BigOperators

variable {I : Type*} [Fintype I]

def labelCentered (p : Populations.Population I) : Prop := ∀ t, ∑ i, p t i=0

def labelMean (p : Populations.Population I) (t : Fin 3) : ℝ :=
  (∑ i, p t i)/(Fintype.card I : ℝ)

def centerLabels (p : Populations.Population I) : Populations.Population I :=
  fun t i => p t i-labelMean p t

def shiftLabels (p : Populations.Population I) (a : Fin 3 → ℝ) :
    Populations.Population I := fun t i => p t i+a t

def labelCost (B : Populations.CategoryWeights I) (p : Populations.Population I) : ℝ :=
  ∑ l, ∑ i, ∑ j, ∑ k, B l i j k*(p 0 i+p 1 j+p 2 k)^2

def labelLinear (δ p : Populations.Population I) : ℝ :=
  ∑ t, ∑ i, (2*δ t i*p t i-3*(p t i)^2)

def NormalizedMargins (B : Populations.CategoryWeights I) : Prop :=
  ∀ t i, Populations.categoryMargin B 0 t i+Populations.categoryMargin B 1 t i=1

theorem center_labels_centered [Nonempty I] (p : Populations.Population I) :
    labelCentered (centerLabels p) := by
  have hm : (Fintype.card I : ℝ)≠0 := by exact_mod_cast (ne_of_gt Fintype.card_pos)
  intro t
  simp only [centerLabels,Finset.sum_sub_distrib,Finset.sum_const,
    Finset.card_univ,nsmul_eq_mul,labelMean]
  rw [mul_div_cancel₀ _ hm,sub_self]

theorem shift_center_labels (p : Populations.Population I) :
    shiftLabels (centerLabels p) (labelMean p)=p := by
  funext t i
  simp [shiftLabels,centerLabels]

theorem normalized_total_mass {B : Populations.CategoryWeights I} (hB : NormalizedMargins B) :
    (∑ l, ∑ i, ∑ j, ∑ k, B l i j k)=(Fintype.card I : ℝ) := by
  unfold NormalizedMargins at hB
  rw [Fin.sum_univ_two,← Finset.sum_add_distrib]
  calc
    _ = ∑ i, (Populations.categoryMargin B 0 0 i+Populations.categoryMargin B 1 0 i) := rfl
    _ = _ := by simp only [hB,Finset.sum_const,Finset.card_univ,nsmul_eq_mul,mul_one]

theorem normalized_first_moment {B : Populations.CategoryWeights I} (hB : NormalizedMargins B)
    (p : Populations.Population I) :
    (∑ l, ∑ i, ∑ j, ∑ k, B l i j k*(p 0 i+p 1 j+p 2 k))=
      ∑ t, ∑ i, p t i := by
  conv_lhs =>
    enter [2,l]
    rw [← sum_margin_tests B l p]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro t _
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  rw [Fin.sum_univ_two,← add_mul,hB,one_mul]

theorem centered_cost_shift {B : Populations.CategoryWeights I} (hB : NormalizedMargins B)
    {p : Populations.Population I} (hp : labelCentered p) (a : Fin 3 → ℝ) :
    labelCost B (shiftLabels p a)=labelCost B p+
      (Fintype.card I : ℝ)*(a 0+a 1+a 2)^2 := by
  unfold labelCentered at hp
  have hcell (l : Fin 2) (i j k : I) :
      B l i j k*(shiftLabels p a 0 i+shiftLabels p a 1 j+shiftLabels p a 2 k)^2=
      B l i j k*(p 0 i+p 1 j+p 2 k)^2+
      2*(a 0+a 1+a 2)*(B l i j k*(p 0 i+p 1 j+p 2 k))+
      (a 0+a 1+a 2)^2*B l i j k := by
    unfold shiftLabels
    ring
  unfold labelCost
  simp only [hcell,Finset.sum_add_distrib,← Finset.mul_sum]
  rw [normalized_first_moment hB,normalized_total_mass hB]
  simp only [hp,Finset.sum_const_zero,mul_zero,add_zero]
  ring

theorem centered_linear_shift {δ p : Populations.Population I}
    (hδ : labelCentered δ) (hp : labelCentered p) (a : Fin 3 → ℝ) :
    labelLinear δ (shiftLabels p a)=labelLinear δ p-
      3*(Fintype.card I : ℝ)*(a 0^2+a 1^2+a 2^2) := by
  unfold labelCentered at hδ hp
  have hcell (t : Fin 3) (i : I) :
      2*δ t i*shiftLabels p a t i-3*(shiftLabels p a t i)^2=
      (2*δ t i*p t i-3*(p t i)^2)+2*a t*δ t i-6*a t*p t i-3*(a t)^2 := by
    unfold shiftLabels
    ring
  unfold labelLinear
  simp only [hcell,Finset.sum_sub_distrib,Finset.sum_add_distrib,← Finset.mul_sum,
    Finset.sum_const,Finset.card_univ,nsmul_eq_mul,hδ,hp,mul_zero,add_zero,sub_zero]
  simp only [Fin.sum_univ_three]
  ring

/-- The three mode means contribute only an explicit nonnegative quadratic
    penalty. This is valid for all normalized arrays, including singular ones. -/
theorem centered_objective_shift {B : Populations.CategoryWeights I}
    (hB : NormalizedMargins B) {δ p : Populations.Population I}
    (hδ : labelCentered δ) (hp : labelCentered p) (a : Fin 3 → ℝ) :
    labeledObjective B δ (shiftLabels p a)=labeledObjective B δ p-
      (Fintype.card I : ℝ)*((a 0-a 1)^2+(a 0-a 2)^2+(a 1-a 2)^2) := by
  change labelLinear δ (shiftLabels p a)+labelCost B (shiftLabels p a)=
    (labelLinear δ p+labelCost B p)-_
  rw [centered_linear_shift hδ hp,centered_cost_shift hB hp]
  ring

theorem objective_le_centered [Nonempty I] {B : Populations.CategoryWeights I}
    (hB : NormalizedMargins B) {δ : Populations.Population I} (hδ : labelCentered δ)
    (p : Populations.Population I) :
    labeledObjective B δ p≤labeledObjective B δ (centerLabels p) := by
  have h := centered_objective_shift hB hδ (center_labels_centered p) (labelMean p)
  rw [shift_center_labels] at h
  have hn : 0≤(Fintype.card I : ℝ)*
      ((labelMean p 0-labelMean p 1)^2+(labelMean p 0-labelMean p 2)^2+
        (labelMean p 1-labelMean p 2)^2) := by
    exact mul_nonneg (Nat.cast_nonneg _) (add_nonneg
      (add_nonneg (sq_nonneg _) (sq_nonneg _)) (sq_nonneg _))
  linarith

def centeredLabelEnergy (B : Populations.CategoryWeights I)
    (δ : Populations.Population I) : EReal :=
  ⨆ p : {p : Populations.Population I // labelCentered p}, (labeledObjective B δ p.val : EReal)

/-- All finite centered profiles have the same restricted and unrestricted
    dual energies, with equality also at infinity. -/
theorem labeled_energy_eq_centered [Nonempty I] {B : Populations.CategoryWeights I}
    (hB : NormalizedMargins B) {δ : Populations.Population I} (hδ : labelCentered δ) :
    labeledEnergy B δ=centeredLabelEnergy B δ := by
  apply le_antisymm
  · apply iSup_le
    intro p
    exact le_trans (EReal.coe_le_coe_iff.mpr (objective_le_centered hB hδ p))
      (le_iSup_of_le ⟨centerLabels p,center_labels_centered p⟩ le_rfl)
  · apply iSup_le
    intro p
    exact le_iSup_of_le p.val le_rfl

theorem feasible_normalized {C : Type*} [Fintype C] [DecidableEq C]
    {u : Fin 2 → C → ℝ} {allowed : Fin 2 → C → C → C → Prop}
    {g : Fin 3 → I → C} {B : Populations.CategoryWeights I}
    (hB : LabeledFeasible u allowed g B) (hu : ∀ c, u 0 c+u 1 c=1) :
    NormalizedMargins B := by
  intro t i
  rw [hB.2.2,hB.2.2,hu]

/-- Population certificates can now be applied starting with the physically
    centered dual, rather than an unproved unrestricted upper bound. -/
theorem centered_population_certificate_iff [Nonempty I]
    {C : Type*} [Fintype C] [DecidableEq C] (u : Fin 2 → C → ℝ)
    (allowed : Fin 2 → C → C → C → Prop) (g : Fin 3 → I → C)
    (hu : ∀ c, u 0 c+u 1 c=1) (δ : C → ℝ)
    (hδ : labelCentered (fun t i => δ (g t i))) (R : ℝ) :
    (∃ B, LabeledFeasible u allowed g B ∧
      ∀ p, labelCentered p → labeledObjective B (fun t i => δ (g t i)) p≤R) ↔
      Populations.Certificate u allowed δ (fun t => count (g t)) R := by
  rw [← population_certificate_iff u allowed g hu δ R]
  constructor
  · rintro ⟨B,hB,hR⟩
    refine ⟨B,hB,fun p => ?_⟩
    exact le_trans (objective_le_centered (feasible_normalized hB hu) hδ p)
      (hR (centerLabels p) (center_labels_centered p))
  · rintro ⟨B,hB,hR⟩
    exact ⟨B,hB,fun p _ => hR p⟩

theorem d6_labeled_energy_eq {B : Coupling.Weights} (hB : Coupling.Feasible B)
    {δ : Coupling.Potential} (hδ : Coupling.centered δ) :
    labeledEnergy B δ=Coupling.energy B δ := by
  rw [labeled_energy_eq_centered (feasible_normalized
    ((d6_feasible_iff B).mpr hB) d6_targets_normalized) hδ]
  change (⨆ p : {p : Coupling.Potential // Coupling.centered p},
    (labeledObjective B δ p.val : EReal))=_
  simp only [d6_objective hB,Coupling.energy]

end DegreeSix.Partitions

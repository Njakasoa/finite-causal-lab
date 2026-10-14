import DegreeSix.GeneralLabeledMixing
import DegreeSix.GeneralPopulationUniformEnergy
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.Labeled.Centering
open scoped BigOperators

variable {Mode Label Layer : Type*}
variable [Fintype Mode] [Fintype Label] [Fintype Layer]
variable [DecidableEq Mode]

def Centered (p : Population Mode Label) : Prop := ∀ t, (∑ i, p t i)=0

def mean (p : Population Mode Label) (t : Mode) : ℝ :=
  (∑ i, p t i)/(Fintype.card Label : ℝ)

def center (p : Population Mode Label) : Population Mode Label :=
  fun t i => p t i-mean p t

def shift (p : Population Mode Label) (μ : Mode → ℝ) : Population Mode Label :=
  fun t i => p t i+μ t

def NormalizedMargins (B : Layer × (Mode → Label) → ℝ) : Prop :=
  ∀ t i, (∑ l, labeledMargin B l t i)=1

def cost (B : Layer × (Mode → Label) → ℝ) (p : Population Mode Label) : ℝ :=
  ∑ z, B z*(∑ t, p t (z.2 t))^2

def linear (H : ℝ) (δ p : Population Mode Label) : ℝ :=
  ∑ t, ∑ i, (2*δ t i*p t i-H*(p t i)^2)

/-- The true restricted supremum over the separately centered potential
space. No finite energy, rank or connectedness is built into it. -/
def centeredEnergy (H : ℝ) (δ : Population Mode Label)
    (B : Layer × (Mode → Label) → ℝ) : EReal :=
  ⨆ p : {p : Population Mode Label // Centered p}, (labeledObjective H δ B p.val : EReal)

omit [Fintype Mode] [DecidableEq Mode] in
theorem center_centered [Nonempty Label] (p : Population Mode Label) : Centered (center p) := by
  have hm : (Fintype.card Label : ℝ)≠0 := by exact_mod_cast Nat.ne_of_gt Fintype.card_pos
  intro t
  simp only [center,Finset.sum_sub_distrib,Finset.sum_const,Finset.card_univ,
    nsmul_eq_mul,mean]
  rw [mul_div_cancel₀ _ hm,sub_self]

omit [Fintype Mode] [DecidableEq Mode] in
theorem shift_center (p : Population Mode Label) : shift (center p) (mean p)=p := by
  funext t i
  simp [shift,center]

/-- A single mode witnesses the normalized total cell mass. The mode type
is explicitly nonempty; labels need not be nonempty for this identity. -/
theorem normalized_total_mass [Nonempty Mode] {B : Layer × (Mode → Label) → ℝ}
    (hB : NormalizedMargins B) : (∑ z, B z)=(Fintype.card Label : ℝ) := by
  classical
  unfold NormalizedMargins at hB
  let s : Mode := Classical.choice inferInstance
  have h := Mixing.total_margin_test B s (fun _ => 1)
  simpa only [hB,one_mul,mul_one,Finset.sum_const,Finset.card_univ,nsmul_eq_mul] using h

theorem normalized_first_moment {B : Layer × (Mode → Label) → ℝ}
    (hB : NormalizedMargins B) (p : Population Mode Label) :
    (∑ z, B z*(∑ t, p t (z.2 t)))=∑ t, ∑ i, p t i := by
  unfold NormalizedMargins at hB
  calc
    _=∑ t, ∑ z, B z*p t (z.2 t) := by
      simp only [Finset.mul_sum]
      rw [Finset.sum_comm]
    _=_ := by
      apply Finset.sum_congr rfl
      intro t _
      rw [Mixing.total_margin_test B t (p t)]
      simp only [hB,one_mul]

omit [Fintype Label] [Fintype Layer] [DecidableEq Mode] in
theorem edge_shift_sum (p : Population Mode Label) (μ : Mode → ℝ)
    (z : Layer × (Mode → Label)) :
    (∑ t, shift p μ t (z.2 t))=(∑ t, p t (z.2 t))+∑ t, μ t := by
  simp only [shift,Finset.sum_add_distrib]

theorem centered_cost_shift [Nonempty Mode] {B : Layer × (Mode → Label) → ℝ}
    (hB : NormalizedMargins B) {p : Population Mode Label} (hp : Centered p) (μ : Mode → ℝ) :
    cost B (shift p μ)=cost B p+(Fintype.card Label : ℝ)*(∑ t, μ t)^2 := by
  unfold Centered at hp
  have hcell (z : Layer × (Mode → Label)) :
      B z*(∑ t, shift p μ t (z.2 t))^2=
        B z*(∑ t, p t (z.2 t))^2+
          (2*(∑ t, μ t))*(B z*(∑ t, p t (z.2 t)))+(∑ t, μ t)^2*B z := by
    rw [edge_shift_sum]
    ring
  unfold cost
  simp only [hcell,Finset.sum_add_distrib,← Finset.mul_sum]
  rw [normalized_first_moment hB,normalized_total_mass hB]
  simp only [hp,Finset.sum_const_zero,mul_zero,add_zero]
  ring

omit [DecidableEq Mode] in
theorem centered_linear_shift {δ p : Population Mode Label}
    (hδ : Centered δ) (hp : Centered p) (H : ℝ) (μ : Mode → ℝ) :
    linear H δ (shift p μ)=linear H δ p-H*(Fintype.card Label : ℝ)*∑ t, (μ t)^2 := by
  unfold Centered at hδ hp
  have hcell (t : Mode) (i : Label) :
      2*δ t i*shift p μ t i-H*(shift p μ t i)^2=
        (2*δ t i*p t i-H*(p t i)^2)+2*μ t*δ t i-2*H*μ t*p t i-H*(μ t)^2 := by
    unfold shift
    ring
  unfold linear
  simp only [hcell,Finset.sum_sub_distrib,Finset.sum_add_distrib,← Finset.mul_sum,
    Finset.sum_const,Finset.card_univ,nsmul_eq_mul,hδ,hp,mul_zero,add_zero,sub_zero]
  ring

/-- Exact decomposition of the original objective under modewise constant
shifts. It is valid even for signed normalized arrays. -/
theorem centered_objective_shift [Nonempty Mode] {B : Layer × (Mode → Label) → ℝ}
    (hB : NormalizedMargins B) {δ p : Population Mode Label}
    (hδ : Centered δ) (hp : Centered p) (H : ℝ) (μ : Mode → ℝ) :
    labeledObjective H δ B (shift p μ)=labeledObjective H δ B p+
      (Fintype.card Label : ℝ)*((∑ t, μ t)^2-H*∑ t, (μ t)^2) := by
  change linear H δ (shift p μ)+cost B (shift p μ)=
    linear H δ p+cost B p+_
  rw [centered_linear_shift hδ hp H μ,centered_cost_shift hB hp μ]
  ring

omit [DecidableEq Mode] in
/-- Cauchy-Schwarz bounds the means using the exact number of modes. -/
theorem square_sum_means_le (μ : Mode → ℝ) :
    (∑ t, μ t)^2≤(Fintype.card Mode : ℝ)*∑ t, (μ t)^2 := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun _ : Mode => (1 : ℝ)) μ
  simpa only [one_mul,one_pow,Finset.sum_const,Finset.card_univ,nsmul_eq_mul,mul_one] using h

omit [DecidableEq Mode] in
theorem mean_correction_nonpositive {H : ℝ} (hH : (Fintype.card Mode : ℝ)≤H)
    (μ : Mode → ℝ) :
    (Fintype.card Label : ℝ)*((∑ t, μ t)^2-H*∑ t, (μ t)^2)≤0 := by
  have hs : 0≤∑ t, (μ t)^2 := Finset.sum_nonneg (fun t _ => sq_nonneg _)
  have hc := (square_sum_means_le μ).trans (mul_le_mul_of_nonneg_right hH hs)
  exact mul_nonpos_of_nonneg_of_nonpos (Nat.cast_nonneg _) (sub_nonpos.mpr hc)

/-- Every actual potential splits into its centered part and its true
modewise means. No centered identity is assumed. -/
theorem objective_center_decomposition [Nonempty Mode] [Nonempty Label]
    {B : Layer × (Mode → Label) → ℝ} (hB : NormalizedMargins B)
    {δ : Population Mode Label} (hδ : Centered δ) (H : ℝ) (p : Population Mode Label) :
    labeledObjective H δ B p=labeledObjective H δ B (center p)+
      (Fintype.card Label : ℝ)*((∑ t, mean p t)^2-H*∑ t, (mean p t)^2) := by
  have h := centered_objective_shift hB hδ (center_centered p) H (mean p)
  rwa [shift_center] at h

theorem objective_le_centered [Nonempty Mode] [Nonempty Label]
    {B : Layer × (Mode → Label) → ℝ} (hB : NormalizedMargins B)
    {δ : Population Mode Label} (hδ : Centered δ) {H : ℝ}
    (hH : (Fintype.card Mode : ℝ)≤H) (p : Population Mode Label) :
    labeledObjective H δ B p≤labeledObjective H δ B (center p) := by
  rw [objective_center_decomposition hB hδ H p]
  exact add_le_of_nonpos_right (mean_correction_nonpositive hH (mean p))

/-- Equality of the true centered and unrestricted extended suprema, with
no finiteness, nonsingularity or connected-support hypothesis. -/
theorem centered_energy_eq_labeled [Nonempty Mode] [Nonempty Label]
    {B : Layer × (Mode → Label) → ℝ} (hB : NormalizedMargins B)
    {δ : Population Mode Label} (hδ : Centered δ) {H : ℝ}
    (hH : (Fintype.card Mode : ℝ)≤H) :
    centeredEnergy H δ B=labeledEnergy H δ B := by
  apply le_antisymm
  · apply iSup_le
    intro p
    exact le_iSup_of_le p.val le_rfl
  · apply iSup_le
    intro p
    exact le_trans (EReal.coe_le_coe_iff.mpr (objective_le_centered hB hδ hH p))
      (le_iSup_of_le ⟨center p,center_centered p⟩ le_rfl)

theorem centered_energy_eq_labeled_card [Nonempty Mode] [Nonempty Label]
    {B : Layer × (Mode → Label) → ℝ} (hB : NormalizedMargins B)
    {δ : Population Mode Label} (hδ : Centered δ) :
    centeredEnergy (Fintype.card Mode : ℝ) δ B=
      labeledEnergy (Fintype.card Mode : ℝ) δ B :=
  centered_energy_eq_labeled hB hδ le_rfl

variable {Category : Type*} [Fintype Category] [DecidableEq Category] [DecidableEq Layer]
variable [DecidableEq Label]

omit [DecidableEq Label] [Fintype Category] [DecidableEq Category] [DecidableEq Layer] in
theorem feasible_normalized {u : Layer → Category → ℝ}
    {allowed : Layer × (Mode → Category) → Prop} {g : Mode → Label → Category}
    {B : Layer × (Mode → Label) → ℝ} (hB : LabeledFeasible u allowed g B)
    (hu : ∀ c, (∑ l, u l c)=1) : NormalizedMargins B := by
  intro t i
  simp only [hB.2.2,hu]

omit [DecidableEq Label] [Fintype Category] [DecidableEq Category] [DecidableEq Layer] in
/-- Actual nonnegative feasible couplings satisfy the centered/unrestricted
energy equality; their layer margins supply the unit normalization. -/
theorem feasible_centered_energy_eq [Nonempty Mode] [Nonempty Label]
    {u : Layer → Category → ℝ} {allowed : Layer × (Mode → Category) → Prop}
    {g : Mode → Label → Category} {B : Layer × (Mode → Label) → ℝ}
    (hB : LabeledFeasible u allowed g B) (hu : ∀ c, (∑ l, u l c)=1)
    {δ : Population Mode Label} (hδ : Centered δ) {H : ℝ}
    (hH : (Fintype.card Mode : ℝ)≤H) :
    centeredEnergy H δ B=labeledEnergy H δ B :=
  centered_energy_eq_labeled (feasible_normalized hB hu) hδ hH

omit [DecidableEq Label] [Fintype Category] [DecidableEq Category] [DecidableEq Layer] in
/-- At every threshold, physical centered certificates and unrestricted
certificates agree through the same actual feasible coupling. -/
theorem centered_certificate_iff [Nonempty Mode] [Nonempty Label]
    {u : Layer → Category → ℝ} {allowed : Layer × (Mode → Category) → Prop}
    {g : Mode → Label → Category} {δ : Population Mode Label} {H R : ℝ}
    (hu : ∀ c, (∑ l, u l c)=1) (hδ : Centered δ)
    (hH : (Fintype.card Mode : ℝ)≤H) :
    (∃ B : Layer × (Mode → Label) → ℝ, LabeledFeasible u allowed g B ∧
      ∀ p, Centered p → labeledObjective H δ B p≤R) ↔
    (∃ B : Layer × (Mode → Label) → ℝ, LabeledFeasible u allowed g B ∧
      ∀ p, labeledObjective H δ B p≤R) := by
  constructor
  · rintro ⟨B,hB,hR⟩
    refine ⟨B,hB,?_⟩
    intro p
    exact (objective_le_centered (feasible_normalized hB hu) hδ hH p).trans
      (hR (center p) (center_centered p))
  · rintro ⟨B,hB,hR⟩
    exact ⟨B,hB,fun p _ => hR p⟩

/-- The exact population correspondence now starts at the physical
centered PB dual, for arbitrary finite horizons and label sets. -/
theorem centered_population_certificate_iff [Nonempty Mode] [Nonempty Label]
    (g : Mode → Label → Category) (u : Layer → Category → ℝ)
    (allowed : Layer × (Mode → Category) → Prop)
    (hu : ∀ c, (∑ l, u l c)=1) (δ : Category → ℝ)
    (hδ : Centered (fun t i => δ (g t i))) {H : ℝ}
    (hH : (Fintype.card Mode : ℝ)≤H) (R : ℝ) :
    (∃ B : Layer × (Mode → Label) → ℝ, LabeledFeasible u allowed g B ∧
      ∀ p, Centered p → labeledObjective H (fun t i => δ (g t i)) B p≤R) ↔
    Certificate Prod.snd Prod.fst u allowed H δ (counts g) R := by
  have hcard : (1 : ℝ)≤(Fintype.card Mode : ℝ) := by exact_mod_cast Fintype.card_pos
  exact (centered_certificate_iff hu hδ hH).trans
    (Product.population_certificate_iff g u allowed hu (hcard.trans hH) δ R)

end DegreeSix.GeneralPopulation.Labeled.Centering

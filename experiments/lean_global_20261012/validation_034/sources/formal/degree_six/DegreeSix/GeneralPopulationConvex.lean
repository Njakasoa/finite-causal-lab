import DegreeSix.GeneralPopulationEnergy

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation
open scoped BigOperators

variable {Mode Category Cell Layer : Type*}
variable [Fintype Mode] [Fintype Category] [Fintype Cell]

def margin (incidence : Cell → Mode → Category) (layer : Cell → Layer)
    (β : Weights Cell) (l : Layer) (t : Mode) (c : Category) : ℝ := by
  classical
  exact ∑ e, if layer e = l ∧ incidence e t = c then β e else 0

/-- Every population and cell mass is nonnegative, forbidden cells vanish, and
    all layer-by-mode-by-category margins are imposed, including absent categories.
    The layer slopes depend on the category and layer, not the mode. -/
def Feasible (incidence : Cell → Mode → Category) (layer : Cell → Layer)
    (u : Layer → Category → ℝ) (allowed : Cell → Prop)
    (n : Population Mode Category) (β : Weights Cell) : Prop :=
  (∀ t c, 0 ≤ n t c) ∧ (∀ e, 0 ≤ β e) ∧
  (∀ e, ¬allowed e → β e=0) ∧
  (∀ l t c, margin incidence layer β l t c=n t c*u l c)

def Certificate (incidence : Cell → Mode → Category) (layer : Cell → Layer)
    (u : Layer → Category → ℝ) (allowed : Cell → Prop) (horizon : ℝ)
    (δ : Category → ℝ) (n : Population Mode Category) (R : ℝ) : Prop :=
  ∃ β, Feasible incidence layer u allowed n β ∧ Bound incidence horizon δ n β R

omit [Fintype Mode] [Fintype Category] in
theorem margin_mix (incidence : Cell → Mode → Category) (layer : Cell → Layer)
    (a : ℝ) (β γ : Weights Cell) (l : Layer) (t : Mode) (c : Category) :
    margin incidence layer (mixWeights a β γ) l t c =
      (1-a)*margin incidence layer β l t c+a*margin incidence layer γ l t c := by
  classical
  simp only [margin,mixWeights,Finset.mul_sum,← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro e _
  split_ifs <;> ring

omit [Fintype Mode] [Fintype Category] in
theorem margin_smul (incidence : Cell → Mode → Category) (layer : Cell → Layer)
    (s : ℝ) (β : Weights Cell) (l : Layer) (t : Mode) (c : Category) :
    margin incidence layer (s • β) l t c=s*margin incidence layer β l t c := by
  classical
  simp only [margin,Pi.smul_apply,smul_eq_mul,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro e _
  split_ifs <;> ring

omit [Fintype Mode] [Fintype Category] in
theorem feasible_mix {incidence : Cell → Mode → Category} {layer : Cell → Layer}
    {u : Layer → Category → ℝ} {allowed : Cell → Prop}
    {n m : Population Mode Category} {β γ : Weights Cell} {a : ℝ}
    (hβ : Feasible incidence layer u allowed n β)
    (hγ : Feasible incidence layer u allowed m γ) (ha : 0 ≤ a) (ha' : a ≤ 1) :
    Feasible incidence layer u allowed (mixPopulation a n m) (mixWeights a β γ) := by
  refine ⟨fun t c => add_nonneg (mul_nonneg (sub_nonneg.mpr ha') (hβ.1 t c))
    (mul_nonneg ha (hγ.1 t c)),fun e =>
    add_nonneg (mul_nonneg (sub_nonneg.mpr ha') (hβ.2.1 e))
      (mul_nonneg ha (hγ.2.1 e)),?_,?_⟩
  · intro e hn
    simp [mixWeights,hβ.2.2.1 e hn,hγ.2.2.1 e hn]
  · intro l t c
    rw [margin_mix,hβ.2.2.2,hγ.2.2.2]
    simp [mixPopulation,add_mul,mul_assoc]

omit [Fintype Mode] [Fintype Category] in
theorem feasible_smul {incidence : Cell → Mode → Category} {layer : Cell → Layer}
    {u : Layer → Category → ℝ} {allowed : Cell → Prop}
    {n : Population Mode Category} {β : Weights Cell} {s : ℝ}
    (hβ : Feasible incidence layer u allowed n β) (hs : 0 ≤ s) :
    Feasible incidence layer u allowed (s • n) (s • β) := by
  refine ⟨fun t c => mul_nonneg hs (hβ.1 t c),fun e => mul_nonneg hs (hβ.2.1 e),?_,?_⟩
  · intro e hn
    simp [Pi.smul_apply,smul_eq_mul,hβ.2.2.1 e hn]
  · intro l t c
    rw [margin_smul,hβ.2.2.2]
    simp [Pi.smul_apply,smul_eq_mul,mul_assoc]

/-- A genuine mixed coupling witness bounds every potential. No infimum or
    supremum is interchanged and no optimizer is assumed to exist. -/
theorem certificate_mix {incidence : Cell → Mode → Category} {layer : Cell → Layer}
    {u : Layer → Category → ℝ} {allowed : Cell → Prop} {horizon : ℝ}
    {δ : Category → ℝ} {n m : Population Mode Category} {R S a : ℝ}
    (hn : Certificate incidence layer u allowed horizon δ n R)
    (hm : Certificate incidence layer u allowed horizon δ m S) (ha : 0 ≤ a) (ha' : a ≤ 1) :
    Certificate incidence layer u allowed horizon δ (mixPopulation a n m) ((1-a)*R+a*S) := by
  obtain ⟨β,hβ,hR⟩ := hn
  obtain ⟨γ,hγ,hS⟩ := hm
  exact ⟨mixWeights a β γ,feasible_mix hβ hγ ha ha',bound_mix hR hS ha ha'⟩

theorem certificate_smul {incidence : Cell → Mode → Category} {layer : Cell → Layer}
    {u : Layer → Category → ℝ} {allowed : Cell → Prop} {horizon : ℝ}
    {δ : Category → ℝ} {n : Population Mode Category} {R s : ℝ}
    (hn : Certificate incidence layer u allowed horizon δ n R) (hs : 0 ≤ s) :
    Certificate incidence layer u allowed horizon δ (s • n) (s*R) := by
  obtain ⟨β,hβ,hR⟩ := hn
  exact ⟨s • β,feasible_smul hβ hs,bound_smul hR hs⟩

theorem certificate_nonneg {incidence : Cell → Mode → Category} {layer : Cell → Layer}
    {u : Layer → Category → ℝ} {allowed : Cell → Prop} {horizon : ℝ}
    {δ : Category → ℝ} {n : Population Mode Category} {R : ℝ}
    (h : Certificate incidence layer u allowed horizon δ n R) : 0 ≤ R := by
  obtain ⟨β,_,hR⟩ := h
  exact bound_nonneg hR

theorem certificate_mono {incidence : Cell → Mode → Category} {layer : Cell → Layer}
    {u : Layer → Category → ℝ} {allowed : Cell → Prop} {horizon : ℝ}
    {δ : Category → ℝ} {n : Population Mode Category} {R S : ℝ}
    (h : Certificate incidence layer u allowed horizon δ n R) (hRS : R ≤ S) :
    Certificate incidence layer u allowed horizon δ n S := by
  obtain ⟨β,hβ,hR⟩ := h
  exact ⟨β,hβ,bound_mono hR hRS⟩

/-- Exact return from a positive dilation, at the level of actual coupling witnesses. -/
theorem certificate_smul_iff {incidence : Cell → Mode → Category} {layer : Cell → Layer}
    {u : Layer → Category → ℝ} {allowed : Cell → Prop} {horizon : ℝ}
    {δ : Category → ℝ} {n : Population Mode Category} {R s : ℝ} (hs : 0 < s) :
    Certificate incidence layer u allowed horizon δ (s • n) (s*R) ↔
      Certificate incidence layer u allowed horizon δ n R := by
  constructor
  · intro h
    have hh := certificate_smul h (inv_nonneg.mpr hs.le)
    simpa only [smul_smul,inv_mul_cancel₀ (ne_of_gt hs),one_smul,
      ← mul_assoc,one_mul] using hh
  · intro h
    exact certificate_smul h hs.le

end DegreeSix.GeneralPopulation

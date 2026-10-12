import DegreeSix.ProfileComparison

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Populations
open scoped BigOperators

variable {C : Type*} [Fintype C] [DecidableEq C]

abbrev Population (C : Type*) := Fin 3 → C → ℝ
abbrev CategoryWeights (C : Type*) := Fin 2 → C → C → C → ℝ

def categoryMargin (β : CategoryWeights C) (l : Fin 2) (t : Fin 3) (c : C) : ℝ :=
  ![∑ j, ∑ k, β l c j k, ∑ i, ∑ k, β l i c k, ∑ i, ∑ j, β l i j c] t

/-- The complete population relaxation: all categories, including absent ones,
    both layer margins, nonnegative masses, and explicit allowed cells. -/
def Feasible (u : Fin 2 → C → ℝ) (allowed : Fin 2 → C → C → C → Prop)
    (n : Population C) (β : CategoryWeights C) : Prop :=
  (∀ l i j k, 0≤β l i j k) ∧
  (∀ l i j k, ¬allowed l i j k → β l i j k=0) ∧
  (∀ l t c, categoryMargin β l t c=n t c*u l c)

def objective (δ : C → ℝ) (n : Population C) (β : CategoryWeights C)
    (x : Population C) : ℝ :=
  (∑ t, ∑ c, n t c*(2*δ c*x t c-3*(x t c)^2))+
    ∑ l, ∑ i, ∑ j, ∑ k, β l i j k*(x 0 i+x 1 j+x 2 k)^2

def Bound (δ : C → ℝ) (n : Population C) (β : CategoryWeights C) (R : ℝ) : Prop :=
  ∀ x : Population C, objective δ n β x≤R

def Certificate (u : Fin 2 → C → ℝ) (allowed : Fin 2 → C → C → C → Prop)
    (δ : C → ℝ) (n : Population C) (R : ℝ) : Prop :=
  ∃ β, Feasible u allowed n β ∧ Bound δ n β R

def mixPopulation (a : ℝ) (n m : Population C) : Population C :=
  fun t c => (1-a)*n t c+a*m t c

def mixWeights (a : ℝ) (β γ : CategoryWeights C) : CategoryWeights C :=
  fun l i j k => (1-a)*β l i j k+a*γ l i j k

theorem margin_mix (a : ℝ) (β γ : CategoryWeights C) (l : Fin 2) (t : Fin 3) (c : C) :
    categoryMargin (mixWeights a β γ) l t c=
      (1-a)*categoryMargin β l t c+a*categoryMargin γ l t c := by
  fin_cases t <;> simp [categoryMargin,mixWeights,Finset.sum_add_distrib,← Finset.mul_sum]

theorem feasible_mix {u : Fin 2 → C → ℝ} {allowed : Fin 2 → C → C → C → Prop}
    {n m : Population C} {β γ : CategoryWeights C} {a : ℝ}
    (hβ : Feasible u allowed n β) (hγ : Feasible u allowed m γ)
    (ha : 0≤a) (ha' : a≤1) :
    Feasible u allowed (mixPopulation a n m) (mixWeights a β γ) := by
  refine ⟨fun l i j k => add_nonneg (mul_nonneg (sub_nonneg.mpr ha') (hβ.1 l i j k))
    (mul_nonneg ha (hγ.1 l i j k)),?_,?_⟩
  · intro l i j k hn
    simp [mixWeights,hβ.2.1 l i j k hn,hγ.2.1 l i j k hn]
  · intro l t c
    rw [margin_mix,hβ.2.2,hγ.2.2]
    simp [mixPopulation,add_mul,mul_assoc]

theorem objective_mix (δ : C → ℝ) (a : ℝ) (n m : Population C)
    (β γ : CategoryWeights C) (x : Population C) :
    objective δ (mixPopulation a n m) (mixWeights a β γ) x=
      (1-a)*objective δ n β x+a*objective δ m γ x := by
  simp only [objective,mixPopulation,mixWeights,add_mul,mul_assoc,
    Finset.sum_add_distrib,← Finset.mul_sum]
  ring

/-- Joint convexity after partial minimization, expressed by actual witnesses.
    This avoids an unjustified interchange of infimum and supremum. -/
theorem certificate_mix {u : Fin 2 → C → ℝ} {allowed : Fin 2 → C → C → C → Prop}
    {δ : C → ℝ} {n m : Population C} {R S a : ℝ}
    (hn : Certificate u allowed δ n R) (hm : Certificate u allowed δ m S)
    (ha : 0≤a) (ha' : a≤1) :
    Certificate u allowed δ (mixPopulation a n m) ((1-a)*R+a*S) := by
  obtain ⟨β,hβ,hβR⟩ := hn
  obtain ⟨γ,hγ,hγS⟩ := hm
  refine ⟨mixWeights a β γ,feasible_mix hβ hγ ha ha',?_⟩
  intro x
  rw [objective_mix]
  exact add_le_add (mul_le_mul_of_nonneg_left (hβR x) (sub_nonneg.mpr ha'))
    (mul_le_mul_of_nonneg_left (hγS x) ha)

theorem margin_smul (s : ℝ) (β : CategoryWeights C) (l : Fin 2) (t : Fin 3) (c : C) :
    categoryMargin (s • β) l t c=s*categoryMargin β l t c := by
  fin_cases t <;> simp [categoryMargin,Pi.smul_apply,smul_eq_mul,← Finset.mul_sum]

theorem objective_smul (δ : C → ℝ) (s : ℝ) (n : Population C)
    (β : CategoryWeights C) (x : Population C) :
    objective δ (s • n) (s • β) x=s*objective δ n β x := by
  simp [objective,Pi.smul_apply,smul_eq_mul,mul_assoc,← Finset.mul_sum,mul_add]

/-- Clearing rational population denominators scales the complete certificate,
    without changing category charges, layer slopes, or the allowed support. -/
theorem certificate_smul {u : Fin 2 → C → ℝ} {allowed : Fin 2 → C → C → C → Prop}
    {δ : C → ℝ} {n : Population C} {R s : ℝ}
    (hn : Certificate u allowed δ n R) (hs : 0≤s) :
    Certificate u allowed δ (s • n) (s*R) := by
  obtain ⟨β,hβ,hR⟩ := hn
  refine ⟨s • β,⟨fun l i j k => mul_nonneg hs (hβ.1 l i j k),?_,?_⟩,?_⟩
  · intro l i j k ha
    simp [Pi.smul_apply,smul_eq_mul,hβ.2.1 l i j k ha]
  · intro l t c
    rw [margin_smul,hβ.2.2]
    simp [Pi.smul_apply,smul_eq_mul,mul_assoc]
  · intro x
    rw [objective_smul]
    exact mul_le_mul_of_nonneg_left (hR x) hs

end DegreeSix.Populations

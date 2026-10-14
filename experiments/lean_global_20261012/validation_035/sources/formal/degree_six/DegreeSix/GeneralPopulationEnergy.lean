import Mathlib.Data.EReal.Inv
import Mathlib.Tactic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation
open scoped BigOperators

abbrev Population (Mode Category : Type*) := Mode → Category → ℝ
abbrev Weights (Cell : Type*) := Cell → ℝ

variable {Mode Category Cell : Type*}
variable [Fintype Mode] [Fintype Category] [Fintype Cell]

/-- The coefficient `horizon` is explicit. In PB it equals the number of modes.
    Incidence selects one category in each mode for each allowed or forbidden cell. -/
def objective (incidence : Cell → Mode → Category) (horizon : ℝ)
    (δ : Category → ℝ) (n : Population Mode Category) (β : Weights Cell)
    (x : Population Mode Category) : ℝ :=
  (∑ t, ∑ c, n t c * (2 * δ c * x t c - horizon * (x t c)^2)) +
    ∑ e, β e * (∑ t, x t (incidence e t))^2

def mixPopulation (a : ℝ) (n m : Population Mode Category) : Population Mode Category :=
  fun t c => (1-a)*n t c+a*m t c

def mixWeights (a : ℝ) (β γ : Weights Cell) : Weights Cell :=
  fun e => (1-a)*β e+a*γ e

def Bound (incidence : Cell → Mode → Category) (horizon : ℝ)
    (δ : Category → ℝ) (n : Population Mode Category) (β : Weights Cell) (R : ℝ) : Prop :=
  ∀ x : Population Mode Category, objective incidence horizon δ n β x ≤ R

/-- The actual extended supremum over every potential, including the zero potential.
    No finiteness or attainment is built into this definition. -/
def energy (incidence : Cell → Mode → Category) (horizon : ℝ)
    (δ : Category → ℝ) (n : Population Mode Category) (β : Weights Cell) : EReal :=
  ⨆ x : Population Mode Category, (objective incidence horizon δ n β x : EReal)

theorem objective_zero (incidence : Cell → Mode → Category) (horizon : ℝ)
    (δ : Category → ℝ) (n : Population Mode Category) (β : Weights Cell) :
    objective incidence horizon δ n β 0 = 0 := by
  simp [objective]

theorem objective_mix (incidence : Cell → Mode → Category) (horizon : ℝ)
    (δ : Category → ℝ) (a : ℝ) (n m : Population Mode Category)
    (β γ : Weights Cell) (x : Population Mode Category) :
    objective incidence horizon δ (mixPopulation a n m) (mixWeights a β γ) x =
      (1-a)*objective incidence horizon δ n β x+a*objective incidence horizon δ m γ x := by
  simp only [objective,mixPopulation,mixWeights,add_mul,mul_assoc,
    Finset.sum_add_distrib,← Finset.mul_sum]
  ring

theorem objective_smul (incidence : Cell → Mode → Category) (horizon : ℝ)
    (δ : Category → ℝ) (s : ℝ) (n : Population Mode Category)
    (β : Weights Cell) (x : Population Mode Category) :
    objective incidence horizon δ (s • n) (s • β) x =
      s*objective incidence horizon δ n β x := by
  simp [objective,Pi.smul_apply,smul_eq_mul,mul_assoc,← Finset.mul_sum,mul_add]

theorem bound_iff_energy_le (incidence : Cell → Mode → Category) (horizon : ℝ)
    (δ : Category → ℝ) (n : Population Mode Category) (β : Weights Cell) (R : ℝ) :
    Bound incidence horizon δ n β R ↔ energy incidence horizon δ n β ≤ (R : EReal) := by
  constructor
  · intro h
    exact iSup_le (fun x => EReal.coe_le_coe_iff.mpr (h x))
  · intro h x
    exact EReal.coe_le_coe_iff.mp ((le_iSup _ x).trans h)

theorem energy_nonneg (incidence : Cell → Mode → Category) (horizon : ℝ)
    (δ : Category → ℝ) (n : Population Mode Category) (β : Weights Cell) :
    0 ≤ energy incidence horizon δ n β := by
  have h := le_iSup (fun x : Population Mode Category =>
    (objective incidence horizon δ n β x : EReal)) 0
  simpa only [energy,objective_zero,EReal.coe_zero] using h

theorem objective_le_energy (incidence : Cell → Mode → Category) (horizon : ℝ)
    (δ : Category → ℝ) (n : Population Mode Category) (β : Weights Cell)
    (x : Population Mode Category) :
    (objective incidence horizon δ n β x : EReal) ≤ energy incidence horizon δ n β := by
  unfold energy
  exact le_iSup (fun y : Population Mode Category =>
    (objective incidence horizon δ n β y : EReal)) x

theorem energy_ne_bot (incidence : Cell → Mode → Category) (horizon : ℝ)
    (δ : Category → ℝ) (n : Population Mode Category) (β : Weights Cell) :
    energy incidence horizon δ n β ≠ ⊥ := by
  exact ne_of_gt (lt_of_lt_of_le (by exact EReal.bot_lt_coe 0)
    (energy_nonneg incidence horizon δ n β))

theorem bound_nonneg {incidence : Cell → Mode → Category} {horizon : ℝ}
    {δ : Category → ℝ} {n : Population Mode Category} {β : Weights Cell} {R : ℝ}
    (hR : Bound incidence horizon δ n β R) : 0 ≤ R := by
  simpa only [objective_zero] using hR 0

theorem bound_mono {incidence : Cell → Mode → Category} {horizon : ℝ}
    {δ : Category → ℝ} {n : Population Mode Category} {β : Weights Cell} {R S : ℝ}
    (hR : Bound incidence horizon δ n β R) (hRS : R ≤ S) :
    Bound incidence horizon δ n β S := fun x => (hR x).trans hRS

theorem bound_mix {incidence : Cell → Mode → Category} {horizon : ℝ}
    {δ : Category → ℝ} {n m : Population Mode Category} {β γ : Weights Cell} {R S a : ℝ}
    (hR : Bound incidence horizon δ n β R) (hS : Bound incidence horizon δ m γ S)
    (ha : 0 ≤ a) (ha' : a ≤ 1) :
    Bound incidence horizon δ (mixPopulation a n m) (mixWeights a β γ) ((1-a)*R+a*S) := by
  intro x
  rw [objective_mix]
  exact add_le_add (mul_le_mul_of_nonneg_left (hR x) (sub_nonneg.mpr ha'))
    (mul_le_mul_of_nonneg_left (hS x) ha)

theorem bound_smul {incidence : Cell → Mode → Category} {horizon : ℝ}
    {δ : Category → ℝ} {n : Population Mode Category} {β : Weights Cell} {R s : ℝ}
    (hR : Bound incidence horizon δ n β R) (hs : 0 ≤ s) :
    Bound incidence horizon δ (s • n) (s • β) (s*R) := by
  intro x
  rw [objective_smul]
  exact mul_le_mul_of_nonneg_left (hR x) hs

/-- Joint convexity in the populations and cell masses. The inequality is in EReal,
    so either input energy may be infinite and endpoints `a=0,1` are included. -/
theorem energy_mix_le {incidence : Cell → Mode → Category} {horizon : ℝ}
    {δ : Category → ℝ} (n m : Population Mode Category) (β γ : Weights Cell) {a : ℝ}
    (ha : 0 ≤ a) (ha' : a ≤ 1) :
    energy incidence horizon δ (mixPopulation a n m) (mixWeights a β γ) ≤
      ((1-a : ℝ) : EReal)*energy incidence horizon δ n β+
      (a : EReal)*energy incidence horizon δ m γ := by
  apply iSup_le
  intro x
  rw [objective_mix,EReal.coe_add,EReal.coe_mul,EReal.coe_mul]
  exact add_le_add
    (mul_le_mul_of_nonneg_left (objective_le_energy incidence horizon δ n β x)
      (EReal.coe_le_coe_iff.mpr (sub_nonneg.mpr ha')))
    (mul_le_mul_of_nonneg_left (objective_le_energy incidence horizon δ m γ x)
      (EReal.coe_le_coe_iff.mpr ha))

theorem energy_smul_le {incidence : Cell → Mode → Category} {horizon : ℝ}
    {δ : Category → ℝ} (n : Population Mode Category) (β : Weights Cell) {s : ℝ}
    (hs : 0 ≤ s) :
    energy incidence horizon δ (s • n) (s • β) ≤
      (s : EReal)*energy incidence horizon δ n β := by
  apply iSup_le
  intro x
  rw [objective_smul,EReal.coe_mul]
  exact mul_le_mul_of_nonneg_left (objective_le_energy incidence horizon δ n β x)
    (EReal.coe_le_coe_iff.mpr hs)

theorem energy_zero_data (incidence : Cell → Mode → Category) (horizon : ℝ)
    (δ : Category → ℝ) : energy incidence horizon δ 0 0 = 0 := by
  simp [energy,objective]

/-- Positive homogeneity, including `s=0` and energies equal to `+∞`.
    Multiplication in EReal uses its explicit convention `0*(+∞)=0`. -/
theorem energy_smul {incidence : Cell → Mode → Category} {horizon : ℝ}
    {δ : Category → ℝ} (n : Population Mode Category) (β : Weights Cell) {s : ℝ}
    (hs : 0 ≤ s) :
    energy incidence horizon δ (s • n) (s • β) =
      (s : EReal)*energy incidence horizon δ n β := by
  rcases hs.eq_or_lt with rfl | hs
  · simp [energy_zero_data]
  apply le_antisymm (energy_smul_le n β hs.le)
  have h := energy_smul_le (incidence := incidence) (horizon := horizon) (δ := δ)
    (s • n) (s • β) (inv_nonneg.mpr hs.le)
  have hn : s⁻¹ • (s • n) = n := by simp [smul_smul,ne_of_gt hs]
  have hβ : s⁻¹ • (s • β) = β := by simp [smul_smul,ne_of_gt hs]
  rw [hn,hβ] at h
  have hh := mul_le_mul_of_nonneg_left h (EReal.coe_le_coe_iff.mpr hs.le)
  simpa only [← mul_assoc,← EReal.coe_mul,mul_inv_cancel₀ (ne_of_gt hs),
    EReal.coe_one,one_mul] using hh

end DegreeSix.GeneralPopulation

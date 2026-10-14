import DegreeSix.GeneralPopulationMinimum
import DegreeSix.GeneralPBCanonicalEnergy

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.Labeled
open scoped BigOperators

variable {Mode Label Category Layer : Type*}
variable [Fintype Mode] [Fintype Label] [Fintype Category] [Fintype Layer]
variable [DecidableEq Mode] [DecidableEq Label] [DecidableEq Category] [DecidableEq Layer]

omit [Fintype Category] [DecidableEq Category] in
/-- A minimizing actual labeled coupling exists whenever the feasible set
    is nonempty. Arbitrary mode-dependent charges and infinite minima are allowed. -/
theorem exists_labeled_minimizing_coupling [Nonempty Mode]
    (g : Mode → Label → Category) (u : Layer → Category → ℝ)
    (allowed : Layer × (Mode → Category) → Prop) (hu : ∀ c, ∑ l, u l c = 1)
    {H : ℝ} (hH : 1 ≤ H) (δ : Population Mode Label)
    (hne : ∃ B, LabeledFeasible u allowed g B) :
    ∃ B, LabeledFeasible u allowed g B ∧
      labeledEnergy H δ B = labeledPartialEnergy g u allowed H δ := by
  let gA : Mode → Label → Mode × Label := fun t i => (t, i)
  let U : Layer → Mode × Label → ℝ := fun l z => u l (g z.1 z.2)
  let allowedC : Layer × (Mode → Mode × Label) → Prop :=
    fun z => allowed (z.1, fun t => g (z.2 t).1 (z.2 t).2)
  let charge : Mode × Label → ℝ := fun z => δ z.1 z.2
  have hU : ∀ c, ∑ l, U l c = 1 := fun c => hu (g c.1 c.2)
  obtain ⟨B0, hB0⟩ := hne
  have hB0C : LabeledFeasible U allowedC gA B0 := hB0
  obtain ⟨β, hβ, hmin⟩ := exists_minimizing_coupling Prod.snd Prod.fst U allowedC H
    charge (counts gA) ⟨aggregate gA B0, aggregate_feasible hB0C⟩
  have hB := Product.uniform_feasible gA hβ
  have henergy := Product.uniform_energy_eq gA hβ hU hH charge
  have hvalue := population_labeled_partial_energy_eq gA U allowedC hU hH charge
  refine ⟨Product.uniformLift gA β, hB, ?_⟩
  exact henergy.trans (hmin.trans hvalue)

namespace Centering

omit [Fintype Category] [DecidableEq Category] in
/-- The same genuine coupling attains the physical centered minimum under
    the explicit centering and cardinal horizon hypotheses. -/
theorem exists_centered_minimizing_coupling [Nonempty Mode] [Nonempty Label]
    (g : Mode → Label → Category) (u : Layer → Category → ℝ)
    (allowed : Layer × (Mode → Category) → Prop) (hu : ∀ c, ∑ l, u l c = 1)
    {H : ℝ} (hH : (Fintype.card Mode : ℝ) ≤ H)
    (δ : Population Mode Label) (hδ : Centered δ)
    (hne : ∃ B, LabeledFeasible u allowed g B) :
    ∃ B, LabeledFeasible u allowed g B ∧
      centeredEnergy H δ B = centeredPartialEnergy g u allowed H δ := by
  have hcard : (1 : ℝ) ≤ (Fintype.card Mode : ℝ) := by exact_mod_cast Fintype.card_pos
  obtain ⟨B, hB, hmin⟩ :=
    exists_labeled_minimizing_coupling g u allowed hu (hcard.trans hH) δ hne
  refine ⟨B, hB, ?_⟩
  rw [feasible_centered_energy_eq hB hu hδ hH,
    centered_partial_energy_eq_labeled g u allowed hu δ hδ hH]
  exact hmin

end Centering
end DegreeSix.GeneralPopulation.Labeled

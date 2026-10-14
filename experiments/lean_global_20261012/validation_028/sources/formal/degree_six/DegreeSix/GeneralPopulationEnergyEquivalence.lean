import DegreeSix.GeneralPopulationUniformEnergy
import DegreeSix.GeneralPopulationPartialInfimum

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.Labeled
open scoped BigOperators

variable {Mode Label Category Layer : Type*}
variable [Fintype Mode] [Fintype Label] [Fintype Category] [Fintype Layer]
variable [DecidableEq Mode] [DecidableEq Label] [DecidableEq Category] [DecidableEq Layer]

/-- The actual infimum over all labeled feasible cell masses. The labeled
    charges remain arbitrary and mode dependent. An empty feasible set gives
    `+∞`, and feasible couplings of infinite energy remain in the infimum. -/
def labeledPartialEnergy (g : Mode → Label → Category) (u : Layer → Category → ℝ)
    (allowed : Layer × (Mode → Category) → Prop) (horizon : ℝ)
    (δ : Population Mode Label) : EReal :=
  ⨅ B : {B : Layer × (Mode → Label) → ℝ // LabeledFeasible u allowed g B},
    labeledEnergy horizon δ B.val

omit [Fintype Category] [DecidableEq Label] [DecidableEq Category] [DecidableEq Layer] in
theorem labeled_partial_energy_le_of_feasible
    {g : Mode → Label → Category} {u : Layer → Category → ℝ}
    {allowed : Layer × (Mode → Category) → Prop} {horizon : ℝ}
    {δ : Population Mode Label} {B : Layer × (Mode → Label) → ℝ}
    (hB : LabeledFeasible u allowed g B) :
    labeledPartialEnergy g u allowed horizon δ ≤ labeledEnergy horizon δ B := by
  unfold labeledPartialEnergy
  exact iInf_le (fun C : {B : Layer × (Mode → Label) → ℝ // LabeledFeasible u allowed g B} =>
    labeledEnergy horizon δ C.val) ⟨B,hB⟩

omit [Fintype Category] [DecidableEq Label] [DecidableEq Category] [DecidableEq Layer] in
theorem labeled_partial_energy_nonneg (g : Mode → Label → Category)
    (u : Layer → Category → ℝ) (allowed : Layer × (Mode → Category) → Prop)
    (horizon : ℝ) (δ : Population Mode Label) :
    0 ≤ labeledPartialEnergy g u allowed horizon δ := by
  apply le_iInf
  intro B
  exact labeled_energy_nonneg horizon δ B.val

omit [Fintype Category] [DecidableEq Label] [DecidableEq Category] [DecidableEq Layer] in
theorem labeled_partial_energy_ne_bot (g : Mode → Label → Category)
    (u : Layer → Category → ℝ) (allowed : Layer × (Mode → Category) → Prop)
    (horizon : ℝ) (δ : Population Mode Label) :
    labeledPartialEnergy g u allowed horizon δ ≠ ⊥ := by
  exact ne_of_gt (lt_of_lt_of_le (EReal.bot_lt_coe 0)
    (labeled_partial_energy_nonneg g u allowed horizon δ))

omit [DecidableEq Label] in
/-- Aggregating a labeled competitor and restricting its potentials orders
    the actual infima. No slope normalization, horizon bound, finiteness or
    attained minimizer is required for this direction. -/
theorem population_partial_energy_le_labeled (g : Mode → Label → Category)
    (u : Layer → Category → ℝ) (allowed : Layer × (Mode → Category) → Prop)
    (horizon : ℝ) (δ : Category → ℝ) :
    partialEnergy Prod.snd Prod.fst u allowed horizon δ (counts g) ≤
      labeledPartialEnergy g u allowed horizon (fun t i => δ (g t i)) := by
  apply le_iInf
  intro B
  exact (partial_energy_le_of_feasible (aggregate_feasible B.property)).trans
    (aggregate_energy_le g B.val horizon δ)

/-- Uniform disaggregation supplies a labeled competitor for every feasible
    population coupling. The energy equality includes `+∞` and absent categories. -/
theorem labeled_partial_energy_le_population (g : Mode → Label → Category)
    (u : Layer → Category → ℝ) (allowed : Layer × (Mode → Category) → Prop)
    (hu : ∀ c, ∑ l, u l c=1) {horizon : ℝ} (hh : 1 ≤ horizon) (δ : Category → ℝ) :
    labeledPartialEnergy g u allowed horizon (fun t i => δ (g t i)) ≤
      partialEnergy Prod.snd Prod.fst u allowed horizon δ (counts g) := by
  apply le_iInf
  intro β
  have h := labeled_partial_energy_le_of_feasible (horizon := horizon)
    (δ := fun t i => δ (g t i)) (Product.uniform_feasible g β.property)
  rw [Product.uniform_energy_eq g β.property hu hh δ] at h
  exact h

/-- Exact equality of the two extended partial infima. This theorem does not
    assume nonempty feasible sets, energy finiteness, occupied categories,
    connected supports or attainment of either infimum. -/
theorem population_labeled_partial_energy_eq (g : Mode → Label → Category)
    (u : Layer → Category → ℝ) (allowed : Layer × (Mode → Category) → Prop)
    (hu : ∀ c, ∑ l, u l c=1) {horizon : ℝ} (hh : 1 ≤ horizon) (δ : Category → ℝ) :
    partialEnergy Prod.snd Prod.fst u allowed horizon δ (counts g) =
      labeledPartialEnergy g u allowed horizon (fun t i => δ (g t i)) := by
  exact le_antisymm (population_partial_energy_le_labeled g u allowed horizon δ)
    (labeled_partial_energy_le_population g u allowed hu hh δ)

end DegreeSix.GeneralPopulation.Labeled

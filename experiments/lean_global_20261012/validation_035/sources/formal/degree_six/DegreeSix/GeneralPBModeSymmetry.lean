import DegreeSix.GeneralPopulationExchange
import DegreeSix.GeneralPopulationCertificateOrder
import DegreeSix.GeneralPopulationEnergyEquivalence

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation
open scoped BigOperators

variable {Mode Category Layer : Type*}
variable [Fintype Mode] [DecidableEq Mode] [Fintype Category] [Fintype Layer]

/-- Permuting modes preserves the actual extended infimum when the allowed
    cells are invariant. This does not assume feasibility or finite energy. -/
theorem partial_energy_mode_permutation (π : Mode ≃ Mode)
    (u : Layer → Category → ℝ) (allowed : Layer × (Mode → Category) → Prop)
    (horizon : ℝ) (δ : Category → ℝ) (n : Population Mode Category)
    (ha : ∀ (σ : Mode ≃ Mode) e, allowed (cellPermutation σ e) ↔ allowed e) :
    partialEnergy Prod.snd Prod.fst u allowed horizon δ (permPopulation π n) =
      partialEnergy Prod.snd Prod.fst u allowed horizon δ n := by
  apply partial_energy_eq_of_certificate_transports
  · intro R hc
    exact certificate_permutation π hc (ha π.symm)
  · intro R hc
    have h := certificate_permutation π.symm hc (ha π)
    have he : permPopulation π.symm (permPopulation π n) = n := by
      funext t c
      dsimp [permPopulation]
      rw [π.apply_symm_apply]
    rwa [he] at h

namespace Labeled

variable {Label : Type*} [Fintype Label]
variable [DecidableEq Label] [DecidableEq Category] [DecidableEq Layer]

omit [Fintype Mode] [DecidableEq Mode] [Fintype Category] [DecidableEq Label] in
/-- The counts of a relabeled mode family are the permuted population. -/
theorem counts_mode_permutation (π : Mode ≃ Mode) (g : Mode → Label → Category) :
    counts (fun t i => g (π t) i) = permPopulation π (counts g) := rfl

/-- The true labeled partial infimum is invariant under mode permutations.
    Charges depend on the category and are transported with the labels. -/
theorem labeled_partial_energy_mode_permutation (π : Mode ≃ Mode)
    (g : Mode → Label → Category) (u : Layer → Category → ℝ)
    (allowed : Layer × (Mode → Category) → Prop)
    (hu : ∀ c, ∑ l, u l c = 1) {horizon : ℝ} (hh : 1 ≤ horizon)
    (δ : Category → ℝ)
    (ha : ∀ (σ : Mode ≃ Mode) e, allowed (cellPermutation σ e) ↔ allowed e) :
    labeledPartialEnergy (fun t i => g (π t) i) u allowed horizon
        (fun t i => δ (g (π t) i)) =
      labeledPartialEnergy g u allowed horizon (fun t i => δ (g t i)) := by
  rw [← population_labeled_partial_energy_eq (fun t i => g (π t) i) u allowed hu hh δ,
    ← population_labeled_partial_energy_eq g u allowed hu hh δ,
    counts_mode_permutation]
  exact partial_energy_mode_permutation π u allowed horizon δ (counts g) ha

end Labeled
end DegreeSix.GeneralPopulation

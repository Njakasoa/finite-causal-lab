import DegreeSix.GeneralPBModeSymmetry
import DegreeSix.GeneralPBReturnBlocks
import DegreeSix.GeneralPBCanonicalProfile
import DegreeSix.GeneralLabeledCentering

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.PBCanonical
open scoped BigOperators
open Labeled

variable {Mode A B Category Side Layer : Type*}
variable [Fintype Mode] [Fintype A] [Fintype B] [Fintype Category]
variable [Fintype Side] [Fintype Layer]
variable [DecidableEq Mode] [DecidableEq A] [DecidableEq B]
variable [DecidableEq Category] [DecidableEq Side] [DecidableEq Layer]

/-- A genuine identification by a mode permutation and label bijections
    preserves the actual energy, including empty fibers and infinite values. -/
theorem profile_identification_energy (g : Mode → A → Category)
    (gcan : Mode → B → Category) (π : Mode ≃ Mode) (e : Mode → A ≃ B)
    (hcat : ∀ t i, gcan (π t) (e t i) = g t i)
    (side : Category → Side) (charge : Category → ℝ)
    (u : Layer → Side → ℝ) (allowed : Layer × (Mode → Side) → Prop)
    (hu : ∀ c, ∑ l, u l c = 1) {H : ℝ} (hH : 1 ≤ H)
    (ha : ∀ (σ : Mode ≃ Mode) z, allowed (cellPermutation σ z) ↔ allowed z) :
    labeledPartialEnergy (fun t i => side (gcan t i)) u allowed H
        (fun t i => charge (gcan t i)) =
      labeledPartialEnergy (fun t i => side (g t i)) u allowed H
        (fun t i => charge (g t i)) := by
  let U : Layer → Category → ℝ := fun l c => u l (side c)
  let allowedC : Layer × (Mode → Category) → Prop :=
    fun z => allowed (z.1, fun t => side (z.2 t))
  have hU : ∀ c, ∑ l, U l c = 1 := fun c => hu (side c)
  have haC : ∀ (σ : Mode ≃ Mode) z,
      allowedC (cellPermutation σ z) ↔ allowedC z := by
    intro σ z
    exact ha σ (z.1, fun t => side (z.2 t))
  have hre := PBReturn.labeled_partial_energy_reindex
    (fun t i => gcan (π t) i) (fun t i => charge (gcan (π t) i)) e U allowedC hU hH
  have hmode := labeled_partial_energy_mode_permutation π gcan U allowedC hU hH charge haC
  have hg : (fun t i => gcan (π t) (e t i)) = g := by
    funext t i
    exact hcat t i
  have hδ : (fun t i => charge (gcan (π t) (e t i))) =
      (fun t i => charge (g t i)) := by
    funext t i
    rw [hcat]
  rw [hg, hδ] at hre
  exact (hre.trans hmode).symm

end DegreeSix.GeneralPopulation.PBCanonical

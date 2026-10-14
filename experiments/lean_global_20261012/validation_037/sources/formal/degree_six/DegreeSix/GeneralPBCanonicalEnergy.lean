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

omit [Fintype Side] [DecidableEq Side] in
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

omit [Fintype Mode] [Fintype A] [Fintype B] [Fintype Category]
  [Fintype Side] [Fintype Layer] [DecidableEq Mode] [DecidableEq A]
  [DecidableEq B] [DecidableEq Category] [DecidableEq Side] [DecidableEq Layer] in
/-- The concrete quotient/canonical identification transports exactly the
    charges obtained by subtracting the relaxed degrees. -/
theorem quotient_identification_energy {T l r K a : ℕ} (fL fH : ℝ)
    (offset : Fin 2 → ℝ) (H j : Fin T → ℕ)
    (π : Equiv.Perm (Fin T)) (gcan : Fin T → Fin (l + r) → Fin 4)
    (e : Fin T → (Fin l ⊕ Fin r) ≃ Fin (l + r))
    (hcat : ∀ t i, gcan (π t) (e t i) = quotientCategory l r K (j t) i)
    (hcharge : ∀ t i,
      (quotientProfileDegree l r a (H t) i : ℝ) - offset (labelSide i) =
        Canonical.categoryCharge fL fH (gcan (π t) (e t i)))
    (u : Fin 2 → Fin 2 → ℝ) (allowed : Fin 2 × (Fin T → Fin 2) → Prop)
    (hu : ∀ c, ∑ b, u b c = 1) {horizon : ℝ} (hh : 1 ≤ horizon)
    (ha : ∀ (σ : Equiv.Perm (Fin T)) z,
      allowed (cellPermutation σ z) ↔ allowed z) :
    labeledPartialEnergy (fun t i => categorySide (gcan t i)) u allowed horizon
        (fun t i => Canonical.categoryCharge fL fH (gcan t i)) =
      labeledPartialEnergy (fun (_ : Fin T) (i : Fin l ⊕ Fin r) => labelSide i)
        u allowed horizon
        (fun t i => (quotientProfileDegree l r a (H t) i : ℝ) - offset (labelSide i)) := by
  have h := profile_identification_energy
    (fun t i => quotientCategory l r K (j t) i) gcan π e hcat
    categorySide (Canonical.categoryCharge fL fH) u allowed hu hh ha
  have hs : (fun t i => categorySide (quotientCategory l r K (j t) i)) =
      (fun (_ : Fin T) (i : Fin l ⊕ Fin r) => labelSide i) := by
    funext t i
    exact category_side_quotient l r K (j t) i
  have hc : (fun t i => Canonical.categoryCharge fL fH (quotientCategory l r K (j t) i)) =
      (fun t i => (quotientProfileDegree l r a (H t) i : ℝ) - offset (labelSide i)) := by
    funext t i
    rw [← hcat t i]
    exact (hcharge t i).symm
  rwa [hs, hc] at h

end DegreeSix.GeneralPopulation.PBCanonical

namespace DegreeSix.GeneralPopulation.Labeled.Centering
open scoped BigOperators

variable {Mode Label Category Layer : Type*}
variable [Fintype Mode] [Fintype Label] [Fintype Category] [Fintype Layer]
variable [DecidableEq Mode] [DecidableEq Label] [DecidableEq Category] [DecidableEq Layer]

/-- The physical partial infimum restricts potentials to the separately
    centered subspace while retaining every genuine feasible coupling. -/
def centeredPartialEnergy (g : Mode → Label → Category) (u : Layer → Category → ℝ)
    (allowed : Layer × (Mode → Category) → Prop) (H : ℝ)
    (δ : Population Mode Label) : EReal :=
  ⨅ B : {B : Layer × (Mode → Label) → ℝ // LabeledFeasible u allowed g B},
    centeredEnergy H δ B.val

omit [Fintype Category] [DecidableEq Label] [DecidableEq Category] [DecidableEq Layer] in
/-- Equality of the true centered and unrestricted partial infima follows
    on the same feasible arrays, including an empty feasible set and infinity. -/
theorem centered_partial_energy_eq_labeled [Nonempty Mode] [Nonempty Label]
    (g : Mode → Label → Category) (u : Layer → Category → ℝ)
    (allowed : Layer × (Mode → Category) → Prop)
    (hu : ∀ c, ∑ b, u b c = 1) (δ : Population Mode Label)
    (hδ : Centered δ) {H : ℝ} (hH : (Fintype.card Mode : ℝ) ≤ H) :
    centeredPartialEnergy g u allowed H δ = labeledPartialEnergy g u allowed H δ := by
  unfold centeredPartialEnergy labeledPartialEnergy
  apply iInf_congr
  intro B
  exact feasible_centered_energy_eq B.property hu hδ hH

end DegreeSix.GeneralPopulation.Labeled.Centering

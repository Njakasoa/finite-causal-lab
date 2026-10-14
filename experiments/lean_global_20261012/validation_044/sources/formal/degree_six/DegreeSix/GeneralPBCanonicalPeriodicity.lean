import DegreeSix.GeneralPBCanonicalEnergy
import DegreeSix.GeneralIGFractionalPeriodicity

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.PBCanonical
open scoped BigOperators
open Labeled

def igTotalMark (m T r q a : ℕ) : ℕ :=
  totalMark (IG.lowSize m r) r a (degreeFloor (IG.relaxedLowDegree m T r q))
    (degreeFloor (IG.relaxedHighDegree m T r q))

def igHighTotalMark (m T r q a : ℕ) : ℕ :=
  highTotalMark T r (IG.layerIndex m T r * a) (degreeFloor (IG.relaxedHighDegree m T r q))

/-- The canonical integer data, as well as the genuine fractional degrees,
    are independent of the sufficiently large seed in a slope-period class. -/
theorem ig_canonical_parameters_residue {m T r P q q' a a' : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (hq : 2 * m * T ≤ q) (hq' : 2 * m * T ≤ q')
    (ha : (a : ℝ) = IG.finiteLowerMass m T r q)
    (ha' : (a' : ℝ) = IG.finiteLowerMass m T r q')
    (hPL : CP.IntegerValued (IG.lowSlope0 m T r * (P : ℝ)))
    (hPH : CP.IntegerValued (IG.highSlope0 m T r * (P : ℝ))) (hmod : q % P = q' % P) :
    degreeFraction (IG.relaxedLowDegree m T r q) =
        degreeFraction (IG.relaxedLowDegree m T r q') ∧
      degreeFraction (IG.relaxedHighDegree m T r q) =
        degreeFraction (IG.relaxedHighDegree m T r q') ∧
      igTotalMark m T r q a = igTotalMark m T r q' a' ∧
      igHighTotalMark m T r q a = igHighTotalMark m T r q' a' := by
  obtain ⟨hfL, hfH⟩ := IG.relaxed_degree_fractions_residue hm hT hr hrm hq hq' hPL hPH hmod
  have hd := ig_fractional_mark_data hm hT hr hrm hq ha
  have hd' := ig_fractional_mark_data hm hT hr hrm hq' ha'
  refine ⟨hfL, hfH, ?_, ?_⟩
  · have he : (igTotalMark m T r q a : ℝ) = (igTotalMark m T r q' a' : ℝ) := by
      change (totalMark _ _ _ _ _ : ℝ) = (totalMark _ _ _ _ _ : ℝ)
      rw [hd.2.2.1, hd'.2.2.1, hfL, hfH]
    exact_mod_cast he
  · have he : (igHighTotalMark m T r q a : ℝ) = (igHighTotalMark m T r q' a' : ℝ) := by
      change (highTotalMark _ _ _ _ : ℝ) = (highTotalMark _ _ _ _ : ℝ)
      rw [hd.2.2.2, hd'.2.2.2, hfH]
    exact_mod_cast he

/-- Two actual labeled canonical tables with the same counts have the same
    true extended energy. No representatives of empty categories are needed. -/
theorem canonical_energy_of_counts {T n : ℕ} (fL fH : ℝ)
    (g h : Fin T → Fin n → Fin 4)
    (hcount : ∀ t c, Partitions.count (g t) c = Partitions.count (h t) c)
    (u : Fin 2 → Fin 2 → ℝ) (allowed : Fin 2 × (Fin T → Fin 2) → Prop)
    (hu : ∀ c, ∑ b, u b c = 1) {H : ℝ} (hH : 1 ≤ H)
    (ha : ∀ (σ : Equiv.Perm (Fin T)) z,
      allowed (cellPermutation σ z) ↔ allowed z) :
    labeledPartialEnergy (fun t i => categorySide (g t i)) u allowed H
        (fun t i => Canonical.categoryCharge fL fH (g t i)) =
      labeledPartialEnergy (fun t i => categorySide (h t i)) u allowed H
        (fun t i => Canonical.categoryCharge fL fH (h t i)) := by
  classical
  have he : ∀ t, ∃ e : Fin n ≃ Fin n, ∀ i, h t (e i) = g t i := by
    intro t
    exact category_equiv_of_counts (g t) (h t) (hcount t)
  choose e he using he
  exact (profile_identification_energy g h (Equiv.refl (Fin T)) e he
    categorySide (Canonical.categoryCharge fL fH) u allowed hu hH ha).symm

/-- The actual canonical value is independent of which large CP seed is
    used to construct it in the same admissible residue class. -/
theorem canonical_energy_residue {m T r P q q' a a' : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (hq : 2 * m * T ≤ q) (hq' : 2 * m * T ≤ q')
    (ha : (a : ℝ) = IG.finiteLowerMass m T r q)
    (ha' : (a' : ℝ) = IG.finiteLowerMass m T r q')
    (hPL : CP.IntegerValued (IG.lowSlope0 m T r * (P : ℝ)))
    (hPH : CP.IntegerValued (IG.highSlope0 m T r * (P : ℝ))) (hmod : q % P = q' % P)
    (g h : Fin T → Fin m → Fin 4)
    (hg : ∀ t c, Partitions.count (g t) c =
      (Canonical.categoryCount T (IG.lowSize m r) r (igTotalMark m T r q a)
        (igHighTotalMark m T r q a) t c : ℝ))
    (hh : ∀ t c, Partitions.count (h t) c =
      (Canonical.categoryCount T (IG.lowSize m r) r (igTotalMark m T r q' a')
        (igHighTotalMark m T r q' a') t c : ℝ))
    (u : Fin 2 → Fin 2 → ℝ) (allowed : Fin 2 × (Fin T → Fin 2) → Prop)
    (hu : ∀ c, ∑ b, u b c = 1) {H : ℝ} (hH : 1 ≤ H)
    (hallowed : ∀ (σ : Equiv.Perm (Fin T)) z,
      allowed (cellPermutation σ z) ↔ allowed z) :
    labeledPartialEnergy (fun t i => categorySide (g t i)) u allowed H
        (fun t i => Canonical.categoryCharge
          (degreeFraction (IG.relaxedLowDegree m T r q))
          (degreeFraction (IG.relaxedHighDegree m T r q)) (g t i)) =
      labeledPartialEnergy (fun t i => categorySide (h t i)) u allowed H
        (fun t i => Canonical.categoryCharge
          (degreeFraction (IG.relaxedLowDegree m T r q'))
          (degreeFraction (IG.relaxedHighDegree m T r q')) (h t i)) := by
  obtain ⟨hfL, hfH, hK, hJ⟩ :=
    ig_canonical_parameters_residue hm hT hr hrm hq hq' ha ha' hPL hPH hmod
  rw [hfL, hfH]
  apply canonical_energy_of_counts _ _ g h _ u allowed hu hH hallowed
  intro t c
  rw [hg, hh, hK, hJ]

end DegreeSix.GeneralPopulation.PBCanonical

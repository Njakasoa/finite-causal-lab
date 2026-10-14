import DegreeSix.GeneralTensorIGCanonicalOrientation
import DegreeSix.GeneralTensorIGRationalRecovery

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators
open DegreeSix.GeneralPopulation.IG

/-- A single canonical high set fixes the period.  The independent modewise
permutation and its inverse transport the real reference and natural
increment to arbitrary high sets of the same cardinality. -/
theorem ig_oriented_canonical_increment_exists {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (high : Fin T → Fin m → Bool) (hcanon : Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r) (hc : highSize hcanon = r) :
    ∃ (σ : Fin T → Equiv.Perm (Fin m))
      (B₀ : RealTensor m T) (H : IntegerTensor m T),
      σ = canonicalOrientationPermutation high hcanon
        (fun t => (hh t).trans hc.symm) ∧
      relabelHigh σ high = (fun _ => hcanon) ∧
      B₀ = permuteTensor (fun t => (σ t).symm)
        (igCanonicalReference (T := T) r hcanon) ∧
      H = permuteIntegerTensor (fun t => (σ t).symm)
        (igCanonicalIncrement (T := T) r hcanon) ∧
      0 < igCanonicalPeriod (T := T) r hcanon ∧
      ghIGLimitFeasible m T r high B₀ ∧
      igRationalTensor B₀ ∧
      (∀ e, (H e : ℝ) =
        (igCanonicalPeriod (T := T) r hcanon : ℝ) * B₀ e) ∧
      (∑ e, H e) = m * igCanonicalPeriod (T := T) r hcanon ∧
      (∀ t i, naturalMargin H t i = igCanonicalPeriod (T := T) r hcanon) ∧
      (∀ e, rowHighCount high e ≠ layerIndex m T r →
        rowHighCount high e ≠ layerIndex m T r + 1 → H e = 0) ∧
      (∀ t i, (naturalRowLayerMargin H high (layerIndex m T r) t i : ℝ) =
        (igCanonicalPeriod (T := T) r hcanon : ℝ) *
          igLowerDegreeSlope m T r high t i) := by
  let σ : Fin T → Equiv.Perm (Fin m) :=
    canonicalOrientationPermutation high hcanon (fun t => (hh t).trans hc.symm)
  let σinv : Fin T → Equiv.Perm (Fin m) := fun t => (σ t).symm
  let C : RealTensor m T := igCanonicalReference (T := T) r hcanon
  let K : IntegerTensor m T := igCanonicalIncrement (T := T) r hcanon
  let B₀ : RealTensor m T := permuteTensor σinv C
  let H : IntegerTensor m T := permuteIntegerTensor σinv K
  let P : ℕ := igCanonicalPeriod (T := T) r hcanon
  have hσ : relabelHigh σ high = (fun _ => hcanon) :=
    relabel_high_canonical high hcanon (fun t => (hh t).trans hc.symm)
  have hinv : relabelHigh σinv (fun _ => hcanon) = high := by
    dsimp [σinv]
    rw [← hσ, relabel_high_inverse]
  obtain ⟨hnonneg, hsupport, hmass, hmargin, hdegree⟩ :=
    ig_canonical_reference_data hm hT hr hrm hcanon hc
  have hcanonical : ghIGLimitFeasible m T r (fun _ => hcanon) C := by
    exact ⟨hnonneg, hmass, hmargin, hsupport, hdegree⟩
  have hB₀ : ghIGLimitFeasible m T r high B₀ := by
    have ht := gh_ig_limit_feasible_permute σinv hcanonical
    simpa only [hinv] using ht
  have hrat : igRationalTensor B₀ := by
    intro e
    simpa only [B₀, C, permuteTensor] using
      ig_canonical_reference_rational (T := T) r hcanon (cellRelabel σinv e)
  have hscale : ∀ e, (H e : ℝ) = (P : ℝ) * B₀ e := by
    intro e
    exact ig_canonical_increment_cast hm hT hr hrm hcanon hc (cellRelabel σinv e)
  obtain ⟨hHmass, hHmargin, hHsupport, hHdegree⟩ :=
    ig_scaled_natural_increment_data H B₀ high hscale
      hB₀.2.1 hB₀.2.2.1 hB₀.2.2.2.1 hB₀.2.2.2.2
  exact ⟨σ, B₀, H, rfl, hσ, rfl, rfl,
    ig_canonical_period_pos hm hT hr hrm hcanon hc, hB₀,
    hrat, hscale, hHmass, hHmargin, hHsupport, hHdegree⟩

end DegreeSix.GeneralTensor

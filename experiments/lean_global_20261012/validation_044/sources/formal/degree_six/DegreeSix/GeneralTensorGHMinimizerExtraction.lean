import DegreeSix.GeneralTensorGHMinimizerOrientation
import DegreeSix.GeneralTensorGHMinimizerCompactness

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- Every divergent sequence of genuine integer minimizers has a strict
subsequence with fixed high labels, an exactly constant centered degree
profile, a limiting normalized tensor, and a finite cluster of the true
inverse-cube norm gap. No such limit or cluster is assumed as input. -/
theorem gh_integer_minimizer_joint_cluster {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (A : ℕ → IntegerTensor m T)
    (hA : ∀ᶠ n in atTop, A n ∈ integerDomain m T (q n) r)
    (hmin : ∀ᶠ n in atTop,
      norm (integerToReal (A n)) = integerMinimum m T (q n) r) :
    ∃ (C D : ℝ) (high : Fin T → Fin m → Bool)
      (δ : Potential m T) (B : RealTensor m T) (L : ℝ)
      (φ : ℕ → ℕ),
      0 ≤ C ∧ 0 ≤ D ∧ StrictMono φ ∧
      δ ∈ centeredLayerProfileFamily m T r D ∧
      Tendsto (fun n => q (φ n)) atTop atTop ∧
      (∀ n, A (φ n) ∈ integerDomain m T (q (φ n)) r ∧
        norm (integerToReal (A (φ n))) = integerMinimum m T (q (φ n)) r ∧
        ghMinimizerStructure m T r (q (φ n)) (A (φ n)) high ∧
        (fun t i => centeredLayerDeviation r (q (φ n))
          (A (φ n)) high t i) = δ) ∧
      (∀ e, Tendsto (fun n =>
        ghNormalizedIntegerTensor (q (φ n)) (A (φ n)) e)
        atTop (𝓝 (B e))) ∧
      Tendsto (fun n => (q (φ n) : ℝ)^3 *
        (norm (integerToReal (A (φ n))) -
          relaxedMinimum m T (q (φ n)) r)) atTop (𝓝 L) ∧
      0 ≤ L ∧ L ≤ C := by
  obtain ⟨D, high, δ, φ₀, hD, hφ₀, hδ, hq₀, hfixed⟩ :=
    gh_minimizer_fixed_orientation_profile hm hT hr hrm q hq A hA hmin
  let q₀ : ℕ → ℕ := fun n => q (φ₀ n)
  let A₀ : ℕ → IntegerTensor m T := fun n => A (φ₀ n)
  have hA₀ : ∀ᶠ n in atTop, A₀ n ∈ integerDomain m T (q₀ n) r :=
    Filter.Eventually.of_forall (fun n => (hfixed n).1)
  obtain ⟨C, B, L, φ₁, hC, hφ₁, hB, hgap, hL0, hLC⟩ :=
    gh_integer_minimizer_compact_subsequence hm hT hr hrm q₀ hq₀ A₀ hA₀
  let φ : ℕ → ℕ := φ₀ ∘ φ₁
  have hφ : StrictMono φ := hφ₀.comp hφ₁
  have hqφ : Tendsto (fun n => q (φ n)) atTop atTop :=
    hq.comp hφ.tendsto_atTop
  have hfixedφ : ∀ n, A (φ n) ∈ integerDomain m T (q (φ n)) r ∧
      norm (integerToReal (A (φ n))) = integerMinimum m T (q (φ n)) r ∧
      ghMinimizerStructure m T r (q (φ n)) (A (φ n)) high ∧
      (fun t i => centeredLayerDeviation r (q (φ n))
        (A (φ n)) high t i) = δ := by
    intro n
    exact hfixed (φ₁ n)
  have hgapTrue : Tendsto (fun n => (q (φ n) : ℝ)^3 *
      (norm (integerToReal (A (φ n))) -
        relaxedMinimum m T (q (φ n)) r)) atTop (𝓝 L) := by
    have heq : (fun n => (q (φ n) : ℝ)^3 *
        (norm (integerToReal (A (φ n))) -
          relaxedMinimum m T (q (φ n)) r)) =
        (fun n => ghScaledIntegerGap m T r (q₀ (φ₁ n))) := by
      funext n
      unfold ghScaledIntegerGap
      rw [(hfixedφ n).2.1]
      rfl
    rw [heq]
    exact hgap
  refine ⟨C, D, high, δ, B, L, φ, hC, hD, hφ, hδ, hqφ,
    hfixedφ, ?_, hgapTrue, hL0, hLC⟩
  intro e
  exact hB e

end DegreeSix.GeneralTensor

import DegreeSix.GeneralTensorGHMinimizerExtraction
import Mathlib.Order.Filter.Finite
import Mathlib.Order.Filter.AtTopBot.Basic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- Joint extraction with one externally fixed profile family. The uniform
eventual family hypothesis is stated for every genuine integer minimizer at
every sufficiently large q; neither the orientation nor either cluster is
postulated. No sign condition on D is needed for finite-family extraction. -/
theorem gh_integer_minimizer_joint_cluster_of_family {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (D : ℝ)
    (hfamily : ∃ Q : ℕ, 1 ≤ Q ∧
      ∀ q : ℕ, Q ≤ q →
        ∀ A : IntegerTensor m T, A ∈ integerDomain m T q r →
          norm (integerToReal A) = integerMinimum m T q r →
          ∃ high : Fin T → Fin m → Bool,
            ghMinimizerStructure m T r q A high ∧
            (fun t i => centeredLayerDeviation r q A high t i) ∈
              centeredLayerProfileFamily m T r D)
    (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (A : ℕ → IntegerTensor m T)
    (hA : ∀ᶠ n in atTop, A n ∈ integerDomain m T (q n) r)
    (hmin : ∀ᶠ n in atTop,
      norm (integerToReal (A n)) = integerMinimum m T (q n) r) :
    ∃ (C : ℝ) (high : Fin T → Fin m → Bool)
      (δ : Potential m T) (B : RealTensor m T) (L : ℝ)
      (φ : ℕ → ℕ),
      0 ≤ C ∧ StrictMono φ ∧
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
  obtain ⟨Q, _hQ, hnear⟩ := hfamily
  let S : Set ((Fin T → Fin m → Bool) × Potential m T) :=
    (Set.univ : Set (Fin T → Fin m → Bool)) ×ˢ
      centeredLayerProfileFamily m T r D
  have hS : S.Finite :=
    Set.finite_univ.prod (centered_layer_profile_family_finite m T r D)
  let P : ℕ → (Fin T → Fin m → Bool) × Potential m T → Prop :=
    fun n p =>
      A n ∈ integerDomain m T (q n) r ∧
      norm (integerToReal (A n)) = integerMinimum m T (q n) r ∧
      ghMinimizerStructure m T r (q n) (A n) p.1 ∧
      (fun t i => centeredLayerDeviation r (q n) (A n) p.1 t i) = p.2
  have hevent : ∀ᶠ n in atTop, ∃ p ∈ S, P n p := by
    filter_upwards [hA, hmin,
      hq.eventually (eventually_ge_atTop Q)] with n hAn hminn hqn
    obtain ⟨high, hs, hp⟩ := hnear (q n) hqn (A n) hAn hminn
    refine ⟨(high, fun t i => centeredLayerDeviation r (q n) (A n) high t i),
      ⟨Set.mem_univ _, hp⟩, hAn, hminn, hs, rfl⟩
  obtain ⟨p, hp, hfreq⟩ := hS.frequently_exists.mp hevent.frequently
  obtain ⟨φ₀, hφ₀, hφ₀P⟩ := extraction_of_frequently_atTop hfreq
  let high : Fin T → Fin m → Bool := p.1
  let δ : Potential m T := p.2
  have hδ : δ ∈ centeredLayerProfileFamily m T r D := hp.2
  have hq₀ : Tendsto (fun n => q (φ₀ n)) atTop atTop :=
    hq.comp hφ₀.tendsto_atTop
  have hfixed : ∀ n, A (φ₀ n) ∈ integerDomain m T (q (φ₀ n)) r ∧
      norm (integerToReal (A (φ₀ n))) = integerMinimum m T (q (φ₀ n)) r ∧
      ghMinimizerStructure m T r (q (φ₀ n)) (A (φ₀ n)) high ∧
      (fun t i => centeredLayerDeviation r (q (φ₀ n))
        (A (φ₀ n)) high t i) = δ := by
    intro n
    exact hφ₀P n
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
  refine ⟨C, high, δ, B, L, φ, hC, hφ, hδ, hqφ,
    hfixedφ, ?_, hgapTrue, hL0, hLC⟩
  intro e
  exact hB e

end DegreeSix.GeneralTensor

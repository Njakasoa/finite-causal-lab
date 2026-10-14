import DegreeSix.GeneralTensorMinimizerExtractionData
import DegreeSix.GeneralTensorLayerDegreeBound
import Mathlib.Order.Filter.Finite
import Mathlib.Order.Filter.AtTopBot.Basic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- Every genuine integer minimizer eventually has an oriented layer profile
in one fixed finite family. The natural margin statement is recovered from
the real margin API of G034, without choosing a canonical orientation. -/
theorem gh_minimizer_eventual_orientation_profile {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    ∃ D : ℝ, 0 ≤ D ∧
      (centeredLayerProfileFamily m T r D).Finite ∧
      ∃ Q : ℕ, 1 ≤ Q ∧
        ∀ q : ℕ, Q ≤ q →
          ∀ A : IntegerTensor m T, A ∈ integerDomain m T q r →
            norm (integerToReal A) = integerMinimum m T q r →
            ∃ high : Fin T → Fin m → Bool,
              ghMinimizerStructure m T r q A high ∧
              (fun t i => centeredLayerDeviation r q A high t i) ∈
                centeredLayerProfileFamily m T r D := by
  obtain ⟨D, hD, hfinite, Q, hQ, hnear⟩ :=
    finite_gh_eventual_integer_minimizer_layer_profiles hm hT hr hrm
  refine ⟨D, hD, hfinite, Q, hQ, ?_⟩
  intro q hq A hA hmin
  obtain ⟨high, hh, hmargin, hsupport, _, _, _, hprofile⟩ :=
    hnear q hq A hA hmin
  refine ⟨high, ⟨hh, ?_, hsupport⟩, hprofile⟩
  intro t i
  have h := hmargin t i
  rw [integer_to_real_margin] at h
  by_cases hi : high t i = true
  · simp only [hi, ite_true] at h ⊢
    exact_mod_cast h
  · simp only [hi, ite_false] at h ⊢
    exact_mod_cast h

/-- From any divergent sequence of actual minimizers, a genuine strictly
increasing subsequence has one fixed orientation and one exactly constant
centered GH degree table. The high labels remain independent across modes. -/
theorem gh_minimizer_fixed_orientation_profile {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (A : ℕ → IntegerTensor m T)
    (hA : ∀ᶠ n in atTop, A n ∈ integerDomain m T (q n) r)
    (hmin : ∀ᶠ n in atTop,
      norm (integerToReal (A n)) = integerMinimum m T (q n) r) :
    ∃ (D : ℝ) (high : Fin T → Fin m → Bool)
      (δ : Potential m T) (φ : ℕ → ℕ),
      0 ≤ D ∧ StrictMono φ ∧
      δ ∈ centeredLayerProfileFamily m T r D ∧
      Tendsto (fun n => q (φ n)) atTop atTop ∧
      ∀ n, A (φ n) ∈ integerDomain m T (q (φ n)) r ∧
        norm (integerToReal (A (φ n))) = integerMinimum m T (q (φ n)) r ∧
        ghMinimizerStructure m T r (q (φ n)) (A (φ n)) high ∧
        (fun t i => centeredLayerDeviation r (q (φ n))
          (A (φ n)) high t i) = δ := by
  obtain ⟨D, hD, hfinite, Q, _, hnear⟩ :=
    gh_minimizer_eventual_orientation_profile hm hT hr hrm
  let S : Set ((Fin T → Fin m → Bool) × Potential m T) :=
    (Set.univ : Set (Fin T → Fin m → Bool)) ×ˢ
      centeredLayerProfileFamily m T r D
  have hS : S.Finite := Set.finite_univ.prod hfinite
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
  obtain ⟨φ, hφ, hφP⟩ := extraction_of_frequently_atTop hfreq
  refine ⟨D, p.1, p.2, φ, hD, hφ, hp.2, hq.comp hφ.tendsto_atTop, ?_⟩
  intro n
  exact hφP n

end DegreeSix.GeneralTensor

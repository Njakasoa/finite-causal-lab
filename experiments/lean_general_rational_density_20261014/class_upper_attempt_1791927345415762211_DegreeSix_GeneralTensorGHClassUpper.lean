import DegreeSix.GeneralTensorIGOrientedRecovery
import DegreeSix.GeneralTensorGHClassVariationalLower

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology Classical
open Filter

/-- Every recovered natural tensor bounds the genuine integer minimum from
above at the same size. This comparison uses no GH structure. -/
theorem gh_scaled_integer_gap_le_recovered {m T r q : ℕ}
    (hm : 0 < m) (A : IntegerTensor m T)
    (hA : A ∈ integerDomain m T q r) :
    ghScaledIntegerGap m T r q ≤ (q : ℝ)^3 *
      (norm (integerToReal A) - relaxedMinimum m T q r) := by
  unfold ghScaledIntegerGap
  exact mul_le_mul_of_nonneg_left
    (sub_le_sub_right (integer_minimum_le hm hA) _)
    (by positivity : 0 ≤ (q : ℝ)^3)

/-- A single period, chosen before every residue, seed, and rational target,
supports an actual natural recovery sequence along every divergent size
sequence eventually in that residue class. The seed is a witness from the
class definition and is not assumed to minimize the integer norm. -/
theorem gh_uniform_class_seed_rational_recovery {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    ∃ P : ℕ, 0 < P ∧
      ∀ (s : ℕ), s < P → ∀ (D : ℝ)
        (high : Fin T → Fin m → Bool) (δ : Potential m T)
        (B : RealTensor m T),
        ghClassSeedProfile m T r P s D high δ →
        ghIGLimitFeasible m T r high B → igRationalTensor B →
        ∀ (q : ℕ → ℕ), Tendsto q atTop atTop →
          (∀ᶠ n in atTop, q n % P = s) →
          ∃ (R : ℕ → IntegerTensor m T) (C : ℝ), 0 ≤ C ∧
            ∀ᶠ n in atTop,
              R n ∈ integerDomain m T (q n) r ∧
              ghMinimizerStructure m T r (q n) (R n) high ∧
              (fun t i => centeredLayerDeviation r (q n) (R n) high t i) = δ ∧
              (∀ e, |(R n e : ℝ)-(q n : ℝ)*B e| ≤ C) := by
  obtain ⟨P, hP, hrecover⟩ :=
    ig_uniform_oriented_rational_recovery hm hT hr hrm
  refine ⟨P, hP, ?_⟩
  intro s _hs D high δ B hseed hB hrat q hq hclass
  obtain ⟨_hfamily, q₀, A₀, hq₀, hmod₀, hA₀, hstructure₀, hδ₀⟩ := hseed
  obtain ⟨_Rray, C, hC, _hR, _hlim, _hoffset, hcover⟩ :=
    hrecover q₀ high A₀ B hq₀ hA₀ hstructure₀ hB hrat
  have hex (p : ℕ) : ∃ A : IntegerTensor m T,
      q₀ ≤ p ∧ p % P = s →
        A ∈ integerDomain m T p r ∧
        ghMinimizerStructure m T r p A high ∧
        (fun t i => centeredLayerDeviation r p A high t i) = δ ∧
        (∀ e, |(A e : ℝ)-(p : ℝ)*B e| ≤ C) := by
    by_cases hp : q₀ ≤ p ∧ p % P = s
    · obtain ⟨A, hA, hstructure, hprofile, hbound⟩ :=
        hcover p hp.1 (by rw [hmod₀]; exact hp.2)
      refine ⟨A, fun _ => ⟨hA, hstructure, ?_, hbound⟩⟩
      funext t i
      exact (hprofile t i).trans (congrFun (congrFun hδ₀ t) i)
    · exact ⟨fun _ => 0, fun h => False.elim (hp h)⟩
  choose S hS using hex
  let R : ℕ → IntegerTensor m T := fun n => S (q n)
  refine ⟨R, C, hC, ?_⟩
  filter_upwards [hq.eventually (eventually_ge_atTop q₀), hclass]
    with n hqn hmodn
  exact hS (q n) ⟨hqn, hmodn⟩

end DegreeSix.GeneralTensor

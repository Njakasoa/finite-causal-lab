import DegreeSix.GeneralTensorIGOrientedRecovery
import DegreeSix.GeneralTensorGHClassVariationalLower
import DegreeSix.GeneralTensorGHNormLimsup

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

/-- One period works for every class. If each class has an actually seeded,
rational, positive-dominant target with energy arbitrarily close to a real
threshold, then the genuine integer minimum has the corresponding eventual
upper bound. The target premise will be discharged by positive approximation
of the attained class variational minimizer. -/
theorem gh_uniform_class_integer_upper_of_positive_rational_targets
    {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hregular : T = 2 →
      0 < DegreeSix.GeneralPopulation.IG.layerRemainder m T r) :
    ∃ P : ℕ, 0 < P ∧
      ∀ (s : ℕ), s < P → ∀ (D : ℝ), 0 ≤ D → ∀ (L : ℝ),
        (∀ τ : ℝ, 0 < τ →
          ∃ (high : Fin T → Fin m → Bool) (δ : Potential m T)
            (B : RealTensor m T) (b : ℝ),
            ghClassSeedProfile m T r P s D high δ ∧
            ghIGLimitFeasible m T r high B ∧ igRationalTensor B ∧
            0 < b ∧ (∀ e ∈ rowDominantLayerCells high r, b ≤ B e) ∧
            igProfileEnergyGeneral B δ (scalarRootSlope m T r) ≤
              ((L+τ : ℝ) : EReal)) →
        ∀ (q : ℕ → ℕ), Tendsto q atTop atTop →
          (∀ᶠ n in atTop, q n % P = s) →
          ∀ ε : ℝ, 0 < ε →
            ∀ᶠ n in atTop, ghScaledIntegerGap m T r (q n) < L+ε := by
  obtain ⟨P, hP, hrecover⟩ :=
    gh_uniform_class_seed_rational_recovery hm hT hr hrm
  refine ⟨P, hP, ?_⟩
  intro s hs D hD L htarget q hq hclass ε hε
  have hτ : 0 < ε/2 := by linarith
  obtain ⟨high, δ, B, b, hseed, _hB, hrat, hb, hBdom, henergy⟩ :=
    htarget (ε/2) hτ
  obtain ⟨R, C, hC, hR⟩ :=
    hrecover s hs D high δ B hseed _hB hrat q hq hclass
  have hh : ∀ t, highSize (high t) = r :=
    gh_class_seed_high_sizes hseed
  have hδbound : ∀ t i, |δ t i| ≤ D := by
    intro t i
    exact centered_profile_family_coordinate_bound
      (by omega : 0 < T) hr hrm D δ hseed.1 t i
  have hstructure : ∀ᶠ n in atTop,
      R n ∈ integerDomain m T (q n) r ∧
      (∀ t i, naturalMargin (R n) t i =
        if high t i = true then q n+1 else q n) ∧
      (∀ e, rowHighCount high e ≠ finiteGHK m T r (q n) →
        rowHighCount high e ≠ finiteGHK m T r (q n)+1 → R n e=0) := by
    filter_upwards [hR] with n hn
    exact ⟨hn.1, hn.2.1.2.1, hn.2.1.2.2⟩
  have hprofile : ∀ᶠ n in atTop, ∀ t i,
      centeredLayerDeviation r (q n) (R n) high t i = δ t i := by
    filter_upwards [hR] with n hn t i
    exact congrFun (congrFun hn.2.2.1 t) i
  have hoffset : ∀ᶠ n in atTop, ∀ e,
      |integerToReal (R n) e-(q n : ℝ)*B e| ≤ C := by
    filter_upwards [hR] with n hn
    exact hn.2.2.2
  have hnorm := gh_norm_eventual_upper_from_positive_limit hm hT hr hrm
    hregular high hh q hq R B δ D b C (L+ε/2)
    hD hb hC hδbound hBdom hstructure hprofile hoffset henergy
    (ε/2) hτ
  filter_upwards [hR, hnorm] with n hn hnormn
  have hgap := gh_scaled_integer_gap_le_recovered
    (by omega : 0 < m) (R n) hn.1
  have heq : L+ε/2+ε/2 = L+ε := by ring
  rw [heq] at hnormn
  exact lt_of_le_of_lt hgap hnormn

end DegreeSix.GeneralTensor

import DegreeSix.StochasticLevelLoss
import DegreeSix.CubicNormGapExclusion
import DegreeSix.SmoothingScalarTest

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def NoCrossLevelMixing (P : ProfileMatrices) (σ : HighTypes) : Prop :=
  ∀ r i j k, σ r j=0 → σ r k=1 → P r i j=0 ∨ P r i k=0

/-- The contradiction is quantified over every feasible relaxed tensor and
    every bistochastic tested matrix with the explicit positive entry floor. -/
theorem no_cross_level_mixing_of_floor (q : ℕ) (hq : 40 ≤ q)
    (K η : ℝ) (hK : 0 ≤ K) (hη : 0 < η) (hKq : K ≤ (q : ℝ))
    (hthreshold : 19*K < crossLevelLossConstant η*(q : ℝ)^2)
    (A : RealTensor) (hA : A ∈ relaxedDomain q)
    (hnear : norm A-relaxedMinimum q ≤ K/(q : ℝ)^3)
    (σ : HighTypes) (hσ : ∀ r i, σ r i ≤ 1) (hs : ∀ r, (∑ i, σ r i)=10)
    (P : ProfileMatrices) (hP : DoublyStochastic P)
    (hfloor : ∀ r i j, 0 < P r i j → η ≤ P r i j)
    (htest : relaxedMinimum q ≤ evaluate A (matrixProfile P (twoLevelProfile σ (scalarParameter q)))) :
    NoCrossLevelMixing P σ := by
  have hqr : (40 : ℝ) ≤ q := by exact_mod_cast hq
  have hq6 : 6 ≤ q := by omega
  have hx : (q : ℝ) ≤ relaxedMinimum q := by linarith [relaxed_minimum_lower q]
  have hx' : relaxedMinimum q ≤ 2*(q : ℝ) := by linarith [relaxed_minimum_upper q hq6]
  have hz := relaxed_minimum_le q hA
  have ht := scalar_parameter_small_bounds q hq6
  have hunit := two_level_profile_mem σ hσ hs (by linarith : 0 ≤ scalarParameter q)
  intro r i j k hj hk
  by_cases hij : P r i j=0
  · exact Or.inl hij
  · right
    by_contra hik
    have hpj : 0 < P r i j := lt_of_le_of_ne (hP.1 r i j) (Ne.symm hij)
    have hpk : 0 < P r i k := lt_of_le_of_ne (hP.1 r i k) (Ne.symm hik)
    have hloss := stochastic_two_level_loss q hq σ hσ hs P hP hη.le r i j k hj hk
      (hfloor r i j hpj) (hfloor r i k hpk)
    have hcube := matrix_test_norm_cube_loss A hA.1 P hP hunit
      (show 0 ≤ relaxedMinimum q by linarith) htest r hloss
    exact cubic_gap_loss_incompatible (by linarith : (1 : ℝ) ≤ q) hK hKq
      (cross_level_loss_constant_positive hη) hx hx' hz hnear hthreshold hcube

/-- Finiteness constructs one threshold for all matrices, types and tensors.
    Neither a particular maximizing profile nor a chosen sequence is assumed. -/
theorem finite_family_no_cross_level_mixing (K : ℝ) (hK : 0 ≤ K) (N : ℕ) :
    ∃ Q : ℕ, 40 ≤ Q ∧ ∀ q : ℕ, Q ≤ q →
      ∀ (A : RealTensor), A ∈ relaxedDomain q →
      norm A-relaxedMinimum q ≤ K/(q : ℝ)^3 →
      ∀ (σ : HighTypes), (∀ r i, σ r i ≤ 1) → (∀ r, (∑ i, σ r i)=10) →
      ∀ (P : ProfileMatrices), P ∈ finiteSmoothingMatrices N → DoublyStochastic P →
      relaxedMinimum q ≤ evaluate A (matrixProfile P (twoLevelProfile σ (scalarParameter q))) →
      NoCrossLevelMixing P σ := by
  obtain ⟨η,hη,hfloor⟩ := finite_smoothing_matrix_positive_floor N
  obtain ⟨Q,hQ,hthreshold⟩ := uniform_cubic_loss_threshold K (crossLevelLossConstant η) hK
    (cross_level_loss_constant_positive hη)
  refine ⟨Q,hQ,?_⟩
  intro q hq A hA hnear σ hσ hs P hPN hP htest
  have hth := hthreshold q hq
  exact no_cross_level_mixing_of_floor q (by omega) K η hK hη hth.1 hth.2 A hA hnear
    σ hσ hs P hP (hfloor P hPN) htest

/-- Every bounded actual balancing history ending at balanced degrees has
    no cross-level mixing, uniformly for all sufficiently large q. -/
theorem smoothing_history_no_cross_level_mixing (K : ℝ) (hK : 0 ≤ K) (N : ℕ) :
    ∃ Q : ℕ, 40 ≤ Q ∧ ∀ q : ℕ, Q ≤ q →
      ∀ (A : RealTensor) (D E : DegreeTable) (L : List SmoothingStep),
      A ∈ relaxedDomain q → HasMargins D A → SmoothingHistory D L E →
      L ∈ boundedSmoothingWords N → BalancedDegrees E →
      norm A-relaxedMinimum q ≤ K/(q : ℝ)^3 →
      NoCrossLevelMixing (smoothingMatrices L) (degreeHigh q E) := by
  obtain ⟨Q,hQ,hno⟩ := finite_family_no_cross_level_mixing K hK N
  refine ⟨Q,hQ,?_⟩
  intro q hq A D E L hA hD hL hLN hb hnear
  have hr := smoothing_history_realizes hL q hA hD
  have hs := has_margins_sum hr.1 hr.2.1
  have hP := smoothing_matrices_bistochastic L (fun s hs => (hLN.2 s hs).1)
  apply hno q hq A hA hnear (degreeHigh q E) (degree_high_binary q E)
    (balanced_degree_high_sum q E hs hb) (smoothingMatrices L) ⟨L,hLN,rfl⟩ hP
  rw [matrix_profile_smoothing]
  exact smoothing_scalar_test q (by omega) hL hA hD hb

end DegreeSix.Tensor

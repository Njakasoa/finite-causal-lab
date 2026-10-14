import DegreeSix.StochasticCubicDefect
import DegreeSix.TensorProfileNormalization
import DegreeSix.ScalarLevelGap

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def crossLevelLossConstant (η : ℝ) : ℝ := (3/8)*η^2*levelGapConstant^2

theorem cross_level_loss_constant_positive {η : ℝ} (hη : 0 < η) :
    0 < crossLevelLossConstant η := by unfold crossLevelLossConstant levelGapConstant; positivity

theorem matrix_profile_lower (P : ProfileMatrices) (hP : DoublyStochastic P)
    (p : Potential) {b : ℝ} (hp : ∀ r i, b ≤ p r i) : ∀ r i, b ≤ matrixProfile P p r i := by
  intro r i
  exact weighted_mean_lower (P r i) (p r) (hP.2.1 r i) (hP.1 r i) (hp r)

theorem matrix_profile_cube_contraction (P : ProfileMatrices) (hP : DoublyStochastic P)
    (p : Potential) (hp : ∀ r i, 0 ≤ p r i) (r : Fin 3) :
    vectorCubeMass (matrixProfile P p r) ≤ vectorCubeMass (p r) := by
  have h := stochastic_cubic_pair_defect_lower P hP p (b := 0) (by norm_num) hp r 0 0 0
  simp only [mul_zero,zero_div,zero_mul] at h
  exact sub_nonneg.mp h

theorem matrix_unit_profile_subunit (P : ProfileMatrices) (hP : DoublyStochastic P)
    {p : Potential} (hp : p ∈ unitDomain) :
    (∀ r i, 0 ≤ matrixProfile P p r i) ∧
      ∀ r, vectorCubeMass (matrixProfile P p r) ≤ 1 := by
  exact ⟨matrix_profile_lower P hP p hp.1,fun r =>
    (matrix_profile_cube_contraction P hP p hp.1 r).trans_eq (hp.2 r)⟩

/-- A mixed row has a uniform cube loss of order q^-2. The two type values
    and positive coefficient lower bounds are explicit. -/
theorem stochastic_two_level_loss (q : ℕ) (hq : 40 ≤ q) (σ : HighTypes)
    (hσ : ∀ r i, σ r i ≤ 1) (hs : ∀ r, (∑ i, σ r i)=10)
    (P : ProfileMatrices) (hP : DoublyStochastic P) {η : ℝ} (hη : 0 ≤ η)
    (r : Fin 3) (i j k : Labels) (hj : σ r j=0) (hk : σ r k=1)
    (hij : η ≤ P r i j) (hik : η ≤ P r i k) :
    vectorCubeMass (matrixProfile P (twoLevelProfile σ (scalarParameter q)) r) ≤
      1-crossLevelLossConstant η/(q : ℝ)^2 := by
  have ht := scalar_parameter_small_bounds q (by omega)
  have hunit := two_level_profile_mem σ hσ hs (by linarith : 0 ≤ scalarParameter q)
  have hlower := two_level_profile_quarter_lower σ ht.1 ht.2
  have hdef := stochastic_cubic_positive_floor_defect P hP
    (twoLevelProfile σ (scalarParameter q)) (b := 1/4) (by norm_num) hη hlower r i j k hij hik
  rw [hunit.2 r] at hdef
  have hgap := scalar_two_level_pair_gap_square q hq σ r j k hj hk
  have hm := mul_le_mul_of_nonneg_left hgap (show 0 ≤ (3/8 : ℝ)*η^2 by positivity)
  have he : (3/8 : ℝ)*η^2*(levelGapConstant/(q : ℝ))^2=
      crossLevelLossConstant η/(q : ℝ)^2 := by
    unfold crossLevelLossConstant
    field_simp
  rw [he] at hm
  change _ ≤ 1-vectorCubeMass (matrixProfile P (twoLevelProfile σ (scalarParameter q)) r) at hdef
  norm_num only [show (3 : ℝ)*(1/4)/2=3/8 by norm_num] at hdef
  linarith

/-- Normalizing all three independent modes converts any modewise cube
    loss into a loss for the actual tensor norm. No positivity of the tested
    coordinates is assumed; zero-mode cases are covered by normalization. -/
theorem matrix_test_norm_cube_loss (A : RealTensor) (hA : ∀ e, 0 ≤ A e)
    (P : ProfileMatrices) (hP : DoublyStochastic P) {p : Potential} (hp : p ∈ unitDomain)
    {value d : ℝ} (hvalue : 0 ≤ value) (hgood : value ≤ evaluate A (matrixProfile P p))
    (r : Fin 3) (hloss : vectorCubeMass (matrixProfile P p r) ≤ 1-d) :
    value^3 ≤ (norm A)^3*(1-d) := by
  have hsub := matrix_unit_profile_subunit P hP hp
  have hc := evaluate_cube_le_norm_product A hA (matrixProfile P p) hsub.1
  have he := pow_le_pow_left₀ hvalue hgood 3
  have hprod := (profile_cube_product_le_mode (matrixProfile P p) hsub.1 hsub.2 r).trans hloss
  have hm := mul_le_mul_of_nonneg_left hprod (pow_nonneg (norm_nonnegative hA) 3)
  exact he.trans (hc.trans hm)

end DegreeSix.Tensor

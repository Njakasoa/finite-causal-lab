import DegreeSix.WeightedPerturbationAlgebra
import DegreeSix.TensorWeightedNorm

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def perturbMode (y : Potential) (r : Fin 3) (u : Labels → ℝ) : Potential :=
  fun t i => y t i*(if t=r then u i else 1)

def modeResidual (A : RealTensor) (y : Potential) (value : ℝ) (r : Fin 3) : Labels → ℝ :=
  fun i => margin (weightedTensor A y) r i/(y r i)^3-value

theorem perturb_mode_cell (y : Potential) (r : Fin 3) (u : Labels → ℝ) (e : Cell) :
    perturbMode y r u 0 e.1*perturbMode y r u 1 e.2.1*perturbMode y r u 2 e.2.2=
      (y 0 e.1*y 1 e.2.1*y 2 e.2.2)*u (coordinate e r) := by
  fin_cases r <;> simp [perturbMode,coordinate] <;> ring

theorem evaluate_perturb_mode (A : RealTensor) (y : Potential) (r : Fin 3) (u : Labels → ℝ) :
    evaluate A (perturbMode y r u)=∑ i, margin (weightedTensor A y) r i*u i := by
  rw [margin_test]
  unfold evaluate
  apply Finset.sum_congr rfl
  intro e _
  rw [perturb_mode_cell]
  unfold weightedTensor
  ring

theorem perturb_mode_cube_mass (y : Potential) (hy : y ∈ unitDomain)
    (r t : Fin 3) (u : Labels → ℝ) :
    vectorCubeMass (perturbMode y r u t)=if t=r then ∑ i, (y r i)^3*(u i)^3 else 1 := by
  by_cases h : t=r
  · subst t
    simp only [vectorCubeMass,perturbMode,ite_true,mul_pow]
  · simp only [vectorCubeMass,perturbMode,h,ite_false,mul_one]
    exact hy.2 t

theorem perturb_mode_cube_product (y : Potential) (hy : y ∈ unitDomain)
    (r : Fin 3) (u : Labels → ℝ) :
    profileCubeProduct (perturbMode y r u)=∑ i, (y r i)^3*(u i)^3 := by
  fin_cases r <;> simp [profileCubeProduct,perturb_mode_cube_mass y hy]

theorem mode_residual_identity (A : RealTensor) (y : Potential) (value : ℝ)
    (hy : ∀ r i, 0 < y r i) (r : Fin 3) (i : Labels) :
    (y r i)^3*modeResidual A y value r i=margin (weightedTensor A y) r i-value*(y r i)^3 := by
  unfold modeResidual
  field_simp [ne_of_gt (hy r i)]

theorem mode_residual_mean_zero (A : RealTensor) (y : Potential)
    (hy : y ∈ unitDomain) (hyp : ∀ r i, 0 < y r i) (value : ℝ)
    (heval : evaluate A y=value) (r : Fin 3) :
    (∑ i, (y r i)^3*modeResidual A y value r i)=0 := by
  simp only [mode_residual_identity A y value hyp,Finset.sum_sub_distrib,← Finset.mul_sum,
    hy.2,mul_one,sum_margins]
  change evaluate A y-value=0
  rw [heval,sub_self]

theorem evaluate_residual_perturbation (A : RealTensor) (y : Potential)
    (hy : y ∈ unitDomain) (hyp : ∀ r i, 0 < y r i) (value : ℝ)
    (heval : evaluate A y=value) (r : Fin 3) (s : ℝ) :
    evaluate A (perturbMode y r (fun i => 1+s*modeResidual A y value r i))=
      value+s*weightedSquare (fun i => (y r i)^3) (modeResidual A y value r) := by
  have hmean := mode_residual_mean_zero A y hy hyp value heval r
  have hcell (i : Labels) : margin (weightedTensor A y) r i*(1+s*modeResidual A y value r i)=
      margin (weightedTensor A y) r i+s*((y r i)^3*(modeResidual A y value r i)^2)+
        s*value*((y r i)^3*modeResidual A y value r i) := by
    have h := mode_residual_identity A y value hyp r i
    nlinarith only [mul_eq_mul_right (s*modeResidual A y value r i) h]
  rw [evaluate_perturb_mode]
  simp only [hcell,Finset.sum_add_distrib,← Finset.mul_sum,hmean,mul_zero,add_zero,
    sum_margins,weightedSquare]
  change evaluate A y+s*(∑ i, (y r i)^3*(modeResidual A y value r i)^2)=_
  rw [heval]

/-- A one-mode test against the actual tensor norm. No positivity of cell
    entries or balance of degrees is assumed; y itself is positive and unit. -/
theorem norm_mode_residual_gain (A : RealTensor) (hA : ∀ e, 0 ≤ A e)
    (y : Potential) (hy : y ∈ unitDomain) (hyp : ∀ r i, 0 < y r i)
    (value : ℝ) (hvalue : 0 ≤ value) (heval : evaluate A y=value)
    (r : Fin 3) (s : ℝ) (hs : 0 ≤ s) (hsmall : value*s ≤ 1/8)
    (hsize : ∀ i, |s*modeResidual A y value r i| ≤ 1/2) :
    value+s*weightedSquare (fun i => (y r i)^3) (modeResidual A y value r)/2 ≤ norm A := by
  let β : Labels → ℝ := fun i => (y r i)^3
  let ρ := modeResidual A y value r
  let V := weightedSquare β ρ
  let p := perturbMode y r (fun i => 1+s*ρ i)
  have hβ : ∀ i, 0 ≤ β i := fun i => pow_nonneg (hy.1 r i) _
  have hsum : (∑ i, β i)=1 := hy.2 r
  have hmean : (∑ i, β i*ρ i)=0 := mode_residual_mean_zero A y hy hyp value heval r
  have hV : 0 ≤ V := weighted_square_nonnegative β ρ hβ
  have hquad := scaled_weighted_square_quarter β ρ s hβ hsum hsize
  have hupper := weighted_cube_upper β ρ s hβ hsum hmean hsize
  have hp : ∀ t i, 0 ≤ p t i := by
    intro t i
    apply mul_nonneg (hy.1 t i)
    by_cases ht : t=r
    · simp only [ht,ite_true]
      have h := (abs_le.mp (hsize i)).1
      dsimp [ρ] at *
      linarith
    · simp only [ht,ite_false]
      norm_num
  have hcube := evaluate_cube_le_norm_product A hA p hp
  have he : evaluate A p=value+s*V := evaluate_residual_perturbation A y hy hyp value heval r s
  have hprod : profileCubeProduct p=∑ i, β i*(1+s*ρ i)^3 := perturb_mode_cube_product y hy r _
  rw [he,hprod] at hcube
  have hn := norm_nonnegative hA
  have hD : 0 < 1+2*s^2*V := by positivity
  have hg : 0 ≤ value+s*V/2 := by positivity
  have hgain := polynomial_half_gain value s V hs hV hsmall hquad
  have hgain3 := pow_le_pow_left₀ (mul_nonneg hg hD.le) hgain 3
  rw [mul_pow] at hgain3
  have hmul := mul_le_mul_of_nonneg_left hupper (pow_nonneg hn 3)
  have hc : (value+s*V/2)^3*(1+2*s^2*V)^3 ≤ (norm A)^3*(1+2*s^2*V)^3 :=
    hgain3.trans (hcube.trans hmul)
  have hcc := (mul_le_mul_iff_left₀ (pow_pos hD 3)).mp (show
    (1+2*s^2*V)^3*(value+s*V/2)^3 ≤ (1+2*s^2*V)^3*(norm A)^3 by nlinarith only [hc])
  exact (pow_le_pow_iff_left₀ hg hn (by decide : (3 : ℕ) ≠ 0)).mp hcc

end DegreeSix.Tensor

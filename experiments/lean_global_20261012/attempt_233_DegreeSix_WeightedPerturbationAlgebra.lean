import DegreeSix.TensorProfileNormalization

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def weightedSquare (β ρ : Labels → ℝ) : ℝ := ∑ i, β i*(ρ i)^2

def weightedThird (β ρ : Labels → ℝ) : ℝ := ∑ i, β i*(ρ i)^3

theorem weighted_square_nonnegative (β ρ : Labels → ℝ) (hβ : ∀ i, 0 ≤ β i) :
    0 ≤ weightedSquare β ρ := Finset.sum_nonneg (fun i _ => mul_nonneg (hβ i) (sq_nonneg _))

theorem weighted_square_scaled (β ρ : Labels → ℝ) (s : ℝ) :
    (∑ i, β i*(s*ρ i)^2)=s^2*weightedSquare β ρ := by
  unfold weightedSquare
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem weighted_cube_expansion (β ρ : Labels → ℝ) (s : ℝ)
    (hβ : (∑ i, β i)=1) (hmean : (∑ i, β i*ρ i)=0) :
    (∑ i, β i*(1+s*ρ i)^3)=1+3*s^2*weightedSquare β ρ+s^3*weightedThird β ρ := by
  have hi (i : Labels) : β i*(1+s*ρ i)^3=
      β i+3*s*(β i*ρ i)+3*s^2*(β i*(ρ i)^2)+s^3*(β i*(ρ i)^3) := by ring
  simp only [hi,Finset.sum_add_distrib,← Finset.mul_sum,hβ,hmean,mul_zero,add_zero,
    weightedSquare,weightedThird]

theorem scaled_weighted_square_quarter (β ρ : Labels → ℝ) (s : ℝ)
    (hβ : ∀ i, 0 ≤ β i) (hsum : (∑ i, β i)=1)
    (hsize : ∀ i, |s*ρ i| ≤ 1/2) : s^2*weightedSquare β ρ ≤ 1/4 := by
  have hi (i : Labels) : (s*ρ i)^2 ≤ 1/4 := by
    have h := abs_le.mp (hsize i)
    nlinarith only [h.1,h.2]
  calc
    _ = ∑ i, β i*(s*ρ i)^2 := (weighted_square_scaled β ρ s).symm
    _ ≤ ∑ i, β i*(1/4) := Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (hi i) (hβ i))
    _ = 1/4 := by rw [← Finset.sum_mul,hsum]; ring

/-- The bound uses all nonnegative weights, including zero weights. -/
theorem weighted_cube_upper (β ρ : Labels → ℝ) (s : ℝ)
    (hβ : ∀ i, 0 ≤ β i) (hsum : (∑ i, β i)=1)
    (hmean : (∑ i, β i*ρ i)=0) (hsize : ∀ i, |s*ρ i| ≤ 1/2) :
    (∑ i, β i*(1+s*ρ i)^3) ≤ (1+2*s^2*weightedSquare β ρ)^3 := by
  have hV := weighted_square_nonnegative β ρ hβ
  have hx : 0 ≤ s^2*weightedSquare β ρ := mul_nonneg (sq_nonneg s) hV
  have hi (i : Labels) : (1+s*ρ i)^3 ≤ 1+3*s*ρ i+(7/2)*(s*ρ i)^2 := by
    have h := (abs_le.mp (hsize i)).2
    nlinarith only [mul_nonneg (sub_nonneg.mpr h) (sq_nonneg (s*ρ i))]
  calc
    _ ≤ ∑ i, β i+3*s*(β i*ρ i)+(7/2)*s^2*(β i*(ρ i)^2) := by
      apply Finset.sum_le_sum
      intro i _
      have h := mul_le_mul_of_nonneg_left (hi i) (hβ i)
      nlinarith only [h]
    _ = 1+(7/2)*s^2*weightedSquare β ρ := by
      simp only [Finset.sum_add_distrib,← Finset.mul_sum,hsum,hmean,mul_zero,add_zero,weightedSquare]
    _ ≤ _ := by nlinarith only [hx,sq_nonneg (s^2*weightedSquare β ρ),pow_nonneg hx 3]

/-- Pure polynomial comparison yielding half the unnormalized linear gain. -/
theorem polynomial_half_gain (value s V : ℝ) (hvalue : 0 ≤ value)
    (hs : 0 ≤ s) (hV : 0 ≤ V) (hsmall : value*s ≤ 1/8) (hquad : s^2*V ≤ 1/4) :
    (value+s*V/2)*(1+2*s^2*V) ≤ value+s*V := by
  have h := mul_nonneg (mul_nonneg hs hV) (show 0 ≤ 1/2-2*value*s-s^2*V by linarith)
  nlinarith only [h]

end DegreeSix.Tensor

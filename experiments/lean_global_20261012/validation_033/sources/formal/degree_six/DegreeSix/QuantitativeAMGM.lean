import DegreeSix.TensorReferenceWeighted

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor

/-- Polynomial control valid on the closed interval, including zero. -/
theorem cube_difference_control {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (ha4 : a ≤ 4) (hb4 : b ≤ 4) :
    (a^3-b^3)^2 ≤ 384*(a+b)*(a-b)^2 := by
  let S := a^2+a*b+b^2
  have hS : 0 ≤ S := by dsimp [S]; positivity
  have ha2 : a^2 ≤ 4*a := by nlinarith
  have hb2 : b^2 ≤ 4*b := by nlinarith
  have hab : a*b ≤ 4*a := by nlinarith
  have hSl : S ≤ 8*(a+b) := by dsimp [S]; nlinarith
  have ha16 : a^2 ≤ 16 := by nlinarith
  have hb16 : b^2 ≤ 16 := by nlinarith
  have hab16 : a*b ≤ 16 := by nlinarith
  have hSu : S ≤ 48 := by dsimp [S]; linarith
  have hSq : S^2 ≤ 384*(a+b) := by nlinarith
  have hmul := mul_le_mul_of_nonneg_right hSq (sq_nonneg (a-b))
  have he : (a^3-b^3)^2=S^2*(a-b)^2 := by dsimp [S]; ring
  rw [he]
  nlinarith

/-- Quantitative AM-GM on the entire closed cube [0,4]^3.
    No differentiability or strict positivity of the competitor is assumed. -/
theorem quantitative_three_product {a b c : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (ha4 : a ≤ 4) (hb4 : b ≤ 4) (hc4 : c ≤ 4) :
    ((a^3-b^3)^2+(b^3-c^3)^2+(c^3-a^3)^2)/2304 ≤
      (a^3+b^3+c^3)/3-a*b*c := by
  have h1 := cube_difference_control ha hb ha4 hb4
  have h2 := cube_difference_control hb hc hb4 hc4
  have h3 := cube_difference_control hc ha hc4 ha4
  have hn1 := mul_nonneg hc (sq_nonneg (a-b))
  have hn2 := mul_nonneg ha (sq_nonneg (b-c))
  have hn3 := mul_nonneg hb (sq_nonneg (c-a))
  have he : 2304*((a^3+b^3+c^3)/3-a*b*c)=
      384*(a+b+c)*((a-b)^2+(b-c)^2+(c-a)^2) := by ring
  have hs : (a^3-b^3)^2+(b^3-c^3)^2+(c^3-a^3)^2 ≤
      384*(a+b+c)*((a-b)^2+(b-c)^2+(c-a)^2) := by
    nlinarith only [h1,h2,h3,hn1,hn2,hn3]
  rw [← he] at hs
  linarith

end DegreeSix.Tensor

import DegreeSix.CubicMixing

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators

variable {J : Type*} [Fintype J]

def weightedMean (w x : J → ℝ) : ℝ := ∑ i, w i*x i

def weightedVariance (w x : J → ℝ) : ℝ := ∑ i, w i*(x i-weightedMean w x)^2

theorem weighted_mean_lower (w x : J → ℝ) (hw : ∑ i, w i=1)
    (hw0 : ∀ i, 0 ≤ w i) {b : ℝ} (hx : ∀ i, b ≤ x i) : b ≤ weightedMean w x := by
  have h := Finset.sum_le_sum (fun i (_ : i ∈ Finset.univ) =>
    mul_le_mul_of_nonneg_left (hx i) (hw0 i))
  rw [← Finset.sum_mul,hw,one_mul] at h
  exact h

theorem weighted_variance_identity (w x : J → ℝ) (hw : ∑ i, w i=1) :
    weightedVariance w x=(∑ i, w i*(x i)^2)-(weightedMean w x)^2 := by
  unfold weightedVariance
  calc
    _ = ∑ i, (w i*(x i)^2-2*weightedMean w x*(w i*x i)+(weightedMean w x)^2*w i) := by
      apply Finset.sum_congr rfl
      intro i _
      ring
    _ = _ := by
      rw [Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.mul_sum,← Finset.mul_sum,hw]
      unfold weightedMean
      ring

/-- Exact Jensen defect, with no sign assumptions on the weights or values. -/
theorem weighted_cubic_defect (w x : J → ℝ) (hw : ∑ i, w i=1) :
    (∑ i, w i*(x i)^3)-(weightedMean w x)^3=
      ∑ i, w i*(x i-weightedMean w x)^2*(x i+2*weightedMean w x) := by
  symm
  calc
    _ = ∑ i, (w i*(x i)^3-3*(weightedMean w x)^2*(w i*x i)+2*(weightedMean w x)^3*w i) := by
      apply Finset.sum_congr rfl
      intro i _
      ring
    _ = _ := by
      rw [Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.mul_sum,← Finset.mul_sum,hw]
      unfold weightedMean
      ring

theorem weighted_cubic_defect_lower (w x : J → ℝ) (hw : ∑ i, w i=1)
    (hw0 : ∀ i, 0 ≤ w i) {b : ℝ} (hx : ∀ i, b ≤ x i) :
    3*b*weightedVariance w x ≤ (∑ i, w i*(x i)^3)-(weightedMean w x)^3 := by
  have hm := weighted_mean_lower w x hw hw0 hx
  rw [weighted_cubic_defect w x hw]
  unfold weightedVariance
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  have h := mul_le_mul_of_nonneg_left (show 3*b ≤ x i+2*weightedMean w x by linarith [hx i])
    (mul_nonneg (hw0 i) (sq_nonneg (x i-weightedMean w x)))
  nlinarith only [h]

theorem pairwise_variance_identity (w x : J → ℝ) (hw : ∑ i, w i=1) :
    (∑ i, ∑ j, w i*w j*(x i-x j)^2)=2*weightedVariance w x := by
  have hi (i : J) : (∑ j, w i*w j*(x i-x j)^2)=
      w i*(x i)^2-2*w i*x i*weightedMean w x+w i*(∑ j, w j*(x j)^2) := by
    calc
      _ = ∑ j, ((w i*(x i)^2)*w j-(2*w i*x i)*(w j*x j)+w i*(w j*(x j)^2)) := by
        apply Finset.sum_congr rfl
        intro j _
        ring
      _ = _ := by
        rw [Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.mul_sum,← Finset.mul_sum,
          ← Finset.mul_sum,hw]
        unfold weightedMean
        ring
  rw [weighted_variance_identity w x hw]
  calc
    _ = ∑ i, (w i*(x i)^2-2*weightedMean w x*(w i*x i)+(∑ j, w j*(x j)^2)*w i) := by
      apply Finset.sum_congr rfl
      intro i _
      rw [hi]
      ring
    _ = _ := by
      rw [Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.mul_sum,← Finset.mul_sum,hw]
      unfold weightedMean
      ring

/-- Any pair of positive-weight, separated inputs forces a quantitative
    defect. Repeated indices and zero weights are included. -/
theorem weighted_cubic_pair_defect_lower (w x : J → ℝ) (hw : ∑ i, w i=1)
    (hw0 : ∀ i, 0 ≤ w i) {b : ℝ} (hb : 0 ≤ b) (hx : ∀ i, b ≤ x i) (i j : J) :
    (3*b/2)*w i*w j*(x i-x j)^2 ≤ (∑ i, w i*(x i)^3)-(weightedMean w x)^3 := by
  classical
  have hterm : w i*w j*(x i-x j)^2 ≤ ∑ r, ∑ s, w r*w s*(x r-x s)^2 := by
    calc
      _ ≤ ∑ s, w i*w s*(x i-x s)^2 :=
        Finset.single_le_sum (s := Finset.univ) (f := fun s : J => w i*w s*(x i-x s)^2)
          (fun s _ => mul_nonneg (mul_nonneg (hw0 i) (hw0 s)) (sq_nonneg _))
          (Finset.mem_univ j)
      _ ≤ ∑ r, ∑ s, w r*w s*(x r-x s)^2 :=
        Finset.single_le_sum (s := Finset.univ) (f := fun r : J => ∑ s : J, w r*w s*(x r-x s)^2)
          (fun r _ => Finset.sum_nonneg
          (fun s _ => mul_nonneg (mul_nonneg (hw0 r) (hw0 s)) (sq_nonneg _))) (Finset.mem_univ i)
  rw [pairwise_variance_identity w x hw] at hterm
  have hm := mul_le_mul_of_nonneg_left hterm (show 0 ≤ 3*b/2 by positivity)
  have hl := weighted_cubic_defect_lower w x hw hw0 hx
  nlinarith only [hm,hl]

end DegreeSix.Tensor

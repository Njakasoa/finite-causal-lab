import DegreeSix.TensorReference

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def weightedTensor (A : RealTensor) (v : Potential) : RealTensor :=
  fun e => A e*(v 0 e.1*v 1 e.2.1*v 2 e.2.2)

def divideProfile (p v : Potential) : Potential := fun r i => p r i/v r i

theorem weighted_tensor_nonnegative {A : RealTensor} (hA : ∀ e, 0≤A e)
    {v : Potential} (hv : ∀ r i, 0≤v r i) : ∀ e, 0≤weightedTensor A v e := by
  intro e
  exact mul_nonneg (hA e) (mul_nonneg (mul_nonneg (hv 0 _) (hv 1 _)) (hv 2 _))

theorem weighted_evaluate (A : RealTensor) (v p : Potential)
    (hv : ∀ r i, 0<v r i) : evaluate (weightedTensor A v) (divideProfile p v)=evaluate A p := by
  unfold evaluate weightedTensor divideProfile
  apply Finset.sum_congr rfl
  intro e _
  have h0 := ne_of_gt (hv 0 e.1)
  have h1 := ne_of_gt (hv 1 e.2.1)
  have h2 := ne_of_gt (hv 2 e.2.2)
  field_simp

/-- A weighted AM-GM certificate bounds the actual multilinear maximum
    against all three independent unit vectors, including boundary vectors. -/
theorem weighted_norm_le {A : RealTensor} (hA : ∀ e, 0≤A e)
    (v : Potential) (hv : ∀ r i, 0<v r i) (R : ℝ)
    (hR : ∀ r i, margin (weightedTensor A v) r i≤R*(v r i)^3) : norm A≤R := by
  obtain ⟨p,hp,_,he⟩ := norm_maximizer A
  let C := weightedTensor A v
  let w := divideProfile p v
  have hC : ∀ e, 0≤C e := weighted_tensor_nonnegative hA (fun r i => (hv r i).le)
  have hw : ∀ r i, 0≤w r i := fun r i => div_nonneg (hp.1 r i) (hv r i).le
  have h1 : 3*evaluate C w≤∑ e, C e*((w 0 e.1)^3+(w 1 e.2.1)^3+(w 2 e.2.2)^3) := by
    unfold evaluate
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro e _
    have h := mul_le_mul_of_nonneg_left
      (three_product_le_cubes (hw 0 e.1) (hw 1 e.2.1) (hw 2 e.2.2)) (hC e)
    nlinarith
  rw [← all_margin_cube_test] at h1
  have h2 : (∑ r, ∑ i, margin C r i*(w r i)^3)≤3*R := by
    calc
      _ ≤ ∑ r, ∑ i, (R*(v r i)^3)*(w r i)^3 :=
        Finset.sum_le_sum (fun r _ => Finset.sum_le_sum (fun i _ =>
          mul_le_mul_of_nonneg_right (hR r i) (pow_nonneg (hw r i) 3)))
      _ = ∑ r, ∑ i, R*(p r i)^3 := by
        apply Finset.sum_congr rfl
        intro r _
        apply Finset.sum_congr rfl
        intro i _
        dsimp [w,divideProfile]
        have hvi := ne_of_gt (hv r i)
        field_simp
      _ = 3*R := by simp only [← Finset.mul_sum,hp.2,Fin.sum_univ_three]; ring
  have hE : evaluate C w=evaluate A p := weighted_evaluate A v p hv
  rw [hE] at h1
  rw [he]
  linarith

end DegreeSix.Tensor

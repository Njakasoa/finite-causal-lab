import DegreeSix.TensorPlanBridge

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

theorem margin_test (A : RealTensor) (t : Fin 3) (f : Labels → ℝ) :
    (∑ i, margin A t i*f i)=∑ e, A e*f (coordinate e t) := by
  unfold margin
  simp only [Finset.sum_mul,ite_mul,zero_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro e _
  simp

theorem all_margin_cube_test (A : RealTensor) (p : Potential) :
    (∑ t, ∑ i, margin A t i*(p t i)^3)=
      ∑ e, A e*((p 0 e.1)^3+(p 1 e.2.1)^3+(p 2 e.2.2)^3) := by
  simp only [margin_test]
  rw [Fin.sum_univ_three]
  simp only [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro e _
  simp [coordinate]
  ring

theorem three_product_le_cubes {x y z : ℝ} (hx : 0≤x) (hy : 0≤y) (hz : 0≤z) :
    3*(x*y*z)≤x^3+y^3+z^3 := by
  have h : 0≤(x+y+z)*((x-y)^2+(x-z)^2+(y-z)^2) :=
    mul_nonneg (by linarith) (by positivity)
  nlinarith

/-- The actual multilinear maximum is bounded by any common upper bound
    on all one-index margins, without an interior-maximizer assumption. -/
theorem norm_le_margin_bound {A : RealTensor} (hA : ∀ e, 0≤A e) (d : ℝ)
    (hd : ∀ t i, margin A t i≤d) : norm A≤d := by
  obtain ⟨p,hp,_,he⟩ := norm_maximizer A
  have h1 : 3*evaluate A p≤∑ e, A e*((p 0 e.1)^3+(p 1 e.2.1)^3+(p 2 e.2.2)^3) := by
    unfold evaluate
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro e _
    have h := mul_le_mul_of_nonneg_left
      (three_product_le_cubes (hp.1 0 e.1) (hp.1 1 e.2.1) (hp.1 2 e.2.2)) (hA e)
    nlinarith
  rw [← all_margin_cube_test] at h1
  have h2 : (∑ t, ∑ i, margin A t i*(p t i)^3)≤3*d := by
    calc
      _ ≤ ∑ t, ∑ i, d*(p t i)^3 := Finset.sum_le_sum (fun t _ =>
        Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_right (hd t i)
          (pow_nonneg (hp.1 t i) 3)))
      _ = _ := by simp only [← Finset.mul_sum,hp.2,Fin.sum_univ_three]; ring
  rw [he]
  linarith

theorem norm_le_mass {A : RealTensor} (hA : ∀ e, 0≤A e) : norm A≤mass A :=
  norm_le_margin_bound hA (mass A) (fun t i => (margin_bounds hA t i).2)

theorem integer_minimum_le_total_mass (q : ℕ) : integerMinimum q≤((16*q+10 : ℕ) : ℝ) := by
  have h := integer_minimum_le q (spike_tensor_mem q)
  have hb := norm_le_mass (A := castTensor (spikeTensor q)) (fun e => Nat.cast_nonneg _)
  rw [cast_tensor_mass,spike_tensor_mem q] at hb
  exact h.trans hb

end DegreeSix.Tensor

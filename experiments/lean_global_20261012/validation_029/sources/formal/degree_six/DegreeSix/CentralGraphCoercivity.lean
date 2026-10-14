import DegreeSix.CentralGraphEnergy

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

/-- Exact variance identity, with zero weights allowed. -/
theorem weighted_variance_three {I : Type*} [Fintype I] (w a : I → ℝ) (c : ℝ)
    (hm : (∑ i, w i)=3) (hz : (∑ i, w i*a i)=0) :
    (∑ i, w i*(c-a i)^2)=3*c^2+∑ i, w i*(a i)^2 := by
  calc
    _ = ∑ i, (c^2*w i-2*c*(w i*a i)+w i*(a i)^2) := by
      apply Finset.sum_congr rfl
      intro i _
      ring
    _ = _ := by
      simp only [Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.mul_sum,hm,hz]
      ring

/-- The complete central support controls every coordinate of a weighted
    centered displacement. No strict positivity of the weights is required. -/
theorem centered_vertex_graph_bound (w a : Potential) (hw : ∀ r i, 0 ≤ w r i)
    (hm : (∑ r, ∑ i, w r i)=3) (hz : (∑ r, ∑ i, w r i*a r i)=0)
    (r : Fin 3) (i : Labels) : (a r i)^2 ≤ 4*centralGraphEnergy a := by
  have hv := weighted_variance_three (fun v : Fin 3 × Labels => w v.1 v.2)
    (fun v => a v.1 v.2) (a r i)
    (by simpa only [Fintype.sum_prod_type] using hm)
    (by simpa only [Fintype.sum_prod_type] using hz)
  simp only [Fintype.sum_prod_type] at hv
  have htop : (∑ s, ∑ j, w s j*(a r i-a s j)^2) ≤ 12*centralGraphEnergy a := by
    calc
      _ ≤ ∑ s, ∑ j, w s j*(4*centralGraphEnergy a) := by
        apply Finset.sum_le_sum
        intro s _
        apply Finset.sum_le_sum
        intro j _
        exact mul_le_mul_of_nonneg_left (any_pair_le_graph a r s i j) (hw s j)
      _ = 12*centralGraphEnergy a := by
        simp only [← Finset.sum_mul,hm]
        ring
  have hn : 0 ≤ ∑ s, ∑ j, w s j*(a s j)^2 := by
    apply Finset.sum_nonneg
    intro s _
    exact Finset.sum_nonneg (fun j _ => mul_nonneg (hw s j) (sq_nonneg _))
  linarith

/-- Global graph coercivity on all 48 coordinates. -/
theorem centered_graph_coercivity (w a : Potential) (hw : ∀ r i, 0 ≤ w r i)
    (hu : ∀ r i, w r i ≤ 1) (hm : (∑ r, ∑ i, w r i)=3)
    (hz : (∑ r, ∑ i, w r i*a r i)=0) :
    (∑ r, ∑ i, (w r i*a r i)^2) ≤ 192*centralGraphEnergy a := by
  calc
    _ ≤ ∑ r, ∑ i, (a r i)^2 := by
      apply Finset.sum_le_sum
      intro r _
      apply Finset.sum_le_sum
      intro i _
      have hw2 : (w r i)^2 ≤ 1 := by nlinarith [hw r i,hu r i]
      rw [mul_pow]
      simpa only [one_mul] using
        mul_le_mul_of_nonneg_right hw2 (sq_nonneg (a r i))
    _ ≤ ∑ _r : Fin 3, ∑ _i : Labels, (4*centralGraphEnergy a) := by
      exact Finset.sum_le_sum (fun r _ => Finset.sum_le_sum
        (fun i _ => centered_vertex_graph_bound w a hw hm hz r i))
    _ = 192*centralGraphEnergy a := by
      simp only [Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul]
      ring

end DegreeSix.Tensor

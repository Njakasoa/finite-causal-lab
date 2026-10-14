import DegreeSix.TensorNorm

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling Filter

theorem unit_cell_bounds {p : Potential} (hp : p∈unitDomain) (e : Cell) :
    0≤p 0 e.1*p 1 e.2.1*p 2 e.2.2 ∧ p 0 e.1*p 1 e.2.1*p 2 e.2.2≤1 := by
  have h0 := unit_coordinate_bounds hp 0 e.1
  have h1 := unit_coordinate_bounds hp 1 e.2.1
  have h2 := unit_coordinate_bounds hp 2 e.2.2
  refine ⟨mul_nonneg (mul_nonneg h0.1 h1.1) h2.1,?_⟩
  have h01 : p 0 e.1*p 1 e.2.1≤1 := by
    simpa using mul_le_mul h0.2 h1.2 h1.1 (by norm_num : (0 : ℝ)≤1)
  simpa using mul_le_mul h01 h2.2 h2.1 (by norm_num : (0 : ℝ)≤1)

def coefficientDistance (A B : RealTensor) : ℝ := ∑ e, |A e-B e|

theorem evaluate_difference_bound (A B : RealTensor) {p : Potential} (hp : p∈unitDomain) :
    evaluate A p≤evaluate B p+coefficientDistance A B := by
  unfold evaluate coefficientDistance
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro e _
  have hw := unit_cell_bounds hp e
  have h1 := mul_le_mul_of_nonneg_right (le_abs_self (A e-B e)) hw.1
  have h2 := mul_le_mul_of_nonneg_left hw.2 (abs_nonneg (A e-B e))
  nlinarith

theorem norm_difference_le (A B : RealTensor) :
    norm A-norm B≤coefficientDistance A B := by
  obtain ⟨p,hp,_,he⟩ := norm_maximizer A
  have h := evaluate_difference_bound A B hp
  have hB := evaluate_le_norm B hp
  rw [he]
  linarith

theorem coefficient_distance_comm (A B : RealTensor) :
    coefficientDistance A B=coefficientDistance B A := by
  unfold coefficientDistance
  apply Finset.sum_congr rfl
  intro e _
  exact abs_sub_comm _ _

/-- A uniform estimate on the actual tensor maximum. No uniqueness or
    interiority of a maximizing vector is required. -/
theorem norm_difference_abs (A B : RealTensor) :
    |norm A-norm B|≤coefficientDistance A B := by
  have h1 := norm_difference_le A B
  have h2 := norm_difference_le B A
  rw [← coefficient_distance_comm A B] at h2
  exact abs_le.mpr ⟨by linarith,h1⟩

theorem coefficient_distance_continuous (A : RealTensor) :
    Continuous (fun B => coefficientDistance B A) := by
  unfold coefficientDistance
  fun_prop

theorem coefficient_distance_self (A : RealTensor) : coefficientDistance A A=0 := by
  simp [coefficientDistance]

theorem norm_continuous : Continuous norm := by
  apply continuous_iff_continuousAt.mpr
  intro A
  have hdist : Tendsto (fun B => coefficientDistance B A) (nhds A) (nhds 0) := by
    simpa only [coefficient_distance_self] using (coefficient_distance_continuous A).tendsto A
  have hz : Tendsto (fun B => |norm B-norm A|) (nhds A) (nhds 0) :=
    squeeze_zero (fun B => abs_nonneg _) (fun B => norm_difference_abs B A) hdist
  apply tendsto_iff_dist_tendsto_zero.mpr
  simpa only [Real.dist_eq] using hz

end DegreeSix.Tensor

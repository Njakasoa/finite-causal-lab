import DegreeSix.TensorMinimumFirstOrder

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped Topology
open Filter

/-- Exact factorization for the relative inverse-cube discrepancy. The
    second minimum need not be nonzero for this algebraic identity. -/
theorem relative_inverse_cube_factorization {q M L : ℝ} (hq : q ≠ 0) (hM : M ≠ 0) :
    q^4*(1-(M⁻¹)^3/(L⁻¹)^3)=q^3*(M-L)*
      ((M/q)^2+(M/q)*(L/q)+(L/q)^2)/(M/q)^3 := by
  field_simp [hq,hM]
  ring

/-- Exact factorization for the absolute inverse-cube discrepancy. -/
theorem absolute_inverse_cube_factorization {q M L : ℝ}
    (hq : q ≠ 0) (hM : M ≠ 0) (hL : L ≠ 0) :
    q^7*((L⁻¹)^3-(M⁻¹)^3)=q^3*(M-L)*
      ((M/q)^2+(M/q)*(L/q)+(L/q)^2)/((M/q)^3*(L/q)^3) := by
  field_simp [hq,hM,hL]
  ring

/-- The normalized cubic difference tends to three. -/
theorem normalized_cubic_sum_limit {ι : Type*} {l : Filter ι} {u v : ι → ℝ}
    (hu : Tendsto u l (𝓝 (1 : ℝ))) (hv : Tendsto v l (𝓝 (1 : ℝ))) :
    Tendsto (fun n => (u n)^2+u n*v n+(v n)^2) l (𝓝 (3 : ℝ)) := by
  convert ((hu.pow 2).add (hu.mul hv)).add (hv.pow 2) using 1
  norm_num

theorem relative_inverse_cube_coefficient_limit {ι : Type*} {l : Filter ι} {u v : ι → ℝ}
    (hu : Tendsto u l (𝓝 (1 : ℝ))) (hv : Tendsto v l (𝓝 (1 : ℝ))) :
    Tendsto (fun n => ((u n)^2+u n*v n+(v n)^2)/(u n)^3) l (𝓝 (3 : ℝ)) := by
  convert (normalized_cubic_sum_limit hu hv).div (hu.pow 3) (by norm_num : (1 : ℝ)^3 ≠ 0) using 1
  all_goals norm_num

theorem absolute_inverse_cube_coefficient_limit {ι : Type*} {l : Filter ι} {u v : ι → ℝ}
    (hu : Tendsto u l (𝓝 (1 : ℝ))) (hv : Tendsto v l (𝓝 (1 : ℝ))) :
    Tendsto (fun n => ((u n)^2+u n*v n+(v n)^2)/((u n)^3*(v n)^3)) l (𝓝 (3 : ℝ)) := by
  convert (normalized_cubic_sum_limit hu hv).div ((hu.pow 3).mul (hv.pow 3))
    (by norm_num : (1 : ℝ)^3*1^3 ≠ 0) using 1
  all_goals norm_num

end DegreeSix.Tensor

import DegreeSix.TensorProfileNormalization
import Mathlib.Analysis.SpecialFunctions.Pow.Continuity

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open DegreeSix.Coupling Filter
open scoped Topology

/-- The inverse cube root is evaluated at the actual cube mass. -/
theorem inverse_cube_mass_limit {ι : Type*} {l : Filter ι} {U : ι → ℝ}
    (hU : Tendsto U l (𝓝 (1 : ℝ))) :
    Tendsto (fun n => (1/U n)^((3 : ℝ)⁻¹)) l (𝓝 (1 : ℝ)) := by
  have hi := (tendsto_const_nhds.div hU (by norm_num : (1 : ℝ) ≠ 0) :
    Tendsto (fun n => (1 : ℝ)/U n) l (𝓝 ((1 : ℝ)/1)))
  simpa only [Pi.div_apply,one_div_one,Real.one_rpow] using
    hi.rpow_const (Or.inl (by norm_num : (1 : ℝ)/1 ≠ 0))

/-- The first correction follows from a cubic factorization. No derivative
    or scaled-normalizer limit is assumed. The filter may be a subsequence. -/
theorem inverse_cube_mass_scaled_limit {ι : Type*} {l : Filter ι}
    {U k : ι → ℝ} {D : ℝ} (hU : Tendsto U l (𝓝 (1 : ℝ)))
    (hD : Tendsto (fun n => k n*(U n-1)) l (𝓝 D)) :
    Tendsto (fun n => k n*((1/U n)^((3 : ℝ)⁻¹)-1)) l (𝓝 (-D/3)) := by
  let N : ι → ℝ := fun n => (1/U n)^((3 : ℝ)⁻¹)
  have hN : Tendsto N l (𝓝 (1 : ℝ)) := inverse_cube_mass_limit hU
  have hden : Tendsto (fun n => (N n)^2+N n+1) l (𝓝 (3 : ℝ)) := by
    convert ((hN.pow 2).add hN).add tendsto_const_nhds using 1 <;> norm_num
  have hnum : Tendsto (fun n => -(N n)^3*(k n*(U n-1))) l (𝓝 (-D)) := by
    simpa only [one_pow,neg_one_mul] using (hN.pow 3).neg.mul hD
  have he : (fun n => k n*(N n-1)) =ᶠ[l]
      (fun n => (-(N n)^3*(k n*(U n-1)))/((N n)^2+N n+1)) := by
    filter_upwards [(tendsto_order.mp hU).1 0 (by norm_num)] with n hn
    have hc : (N n)^3*U n=1 := by
      dsimp [N]
      have hr : ((1/U n)^((3 : ℝ)⁻¹))^3=1/U n := by
        simpa only [Nat.cast_ofNat] using
          Real.rpow_inv_natCast_pow (one_div_pos.mpr hn).le (by decide : (3 : ℕ) ≠ 0)
      rw [hr]
      exact one_div_mul_cancel (ne_of_gt hn)
    have hd : (N n)^2+N n+1 ≠ 0 := by
      have hp : 0 < (N n)^2+N n+1 := by nlinarith [sq_nonneg (N n+1/2)]
      exact ne_of_gt hp
    apply (eq_div_iff hd).mpr
    have hf : (N n-1)*((N n)^2+N n+1)=-(N n)^3*(U n-1) := by
      nlinarith only [hc]
    calc
      _ = k n*((N n-1)*((N n)^2+N n+1)) := by ring
      _ = _ := by rw [hf]; ring
  exact (tendsto_congr' he).mpr (hnum.div hden (by norm_num))

theorem vector_cube_normalizer_limit {ι : Type*} {l : Filter ι}
    (v : ι → Labels → ℝ) (hU : Tendsto (fun n => vectorCubeMass (v n)) l (𝓝 (1 : ℝ))) :
    Tendsto (fun n => vectorCubeNormalizer (v n)) l (𝓝 (1 : ℝ)) :=
  inverse_cube_mass_limit hU

theorem vector_cube_normalizer_scaled_limit {ι : Type*} {l : Filter ι}
    (v : ι → Labels → ℝ) {k : ι → ℝ} {D : ℝ}
    (hU : Tendsto (fun n => vectorCubeMass (v n)) l (𝓝 (1 : ℝ)))
    (hD : Tendsto (fun n => k n*(vectorCubeMass (v n)-1)) l (𝓝 D)) :
    Tendsto (fun n => k n*(vectorCubeNormalizer (v n)-1)) l (𝓝 (-D/3)) :=
  inverse_cube_mass_scaled_limit hU hD

/-- Three independent normalization factors, with their exact product
    correction. No common-vector or symmetric-profile restriction. -/
theorem three_normalizers_scaled_limit {ι : Type*} {l : Filter ι}
    (N : Fin 3 → ι → ℝ) (k : ι → ℝ) (d : Fin 3 → ℝ)
    (hN : ∀ r, Tendsto (N r) l (𝓝 (1 : ℝ)))
    (hd : ∀ r, Tendsto (fun n => k n*(N r n-1)) l (𝓝 (d r))) :
    Tendsto (fun n => k n*(N 0 n*N 1 n*N 2 n-1)) l (𝓝 (d 0+d 1+d 2)) := by
  have hh := (((hd 0).mul (hN 1)).mul (hN 2)).add
    (((hd 1).mul (hN 2)).add (hd 2))
  convert hh using 1
  · funext n
    ring
  · ring

end DegreeSix.Tensor

import DegreeSix.GeneralTensorIGVariationalCompactness
import DegreeSix.GeneralTensorMarginBalancing

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

theorem ig_row_layer_margin_mix {m T : ℕ} (a : ℝ) (A B : RealTensor m T)
    (high : Fin T → Fin m → Bool) (j : ℕ) (t : Fin T) (i : Fin m) :
    rowLayerMargin (mixTensor a A B) high j t i =
      (1-a)*rowLayerMargin A high j t i + a*rowLayerMargin B high j t i := by
  unfold rowLayerMargin mixTensor
  calc
    _ = ∑ e, ((1-a)*(if rowHighCount high e = j then
          (if e t = i then A e else 0) else 0) +
        a*(if rowHighCount high e = j then
          (if e t = i then B e else 0) else 0)) := by
      apply Finset.sum_congr rfl
      intro e _
      split_ifs <;> ring
    _ = _ := by
      rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum]

/-- The full closed IG fiber is stable under a convex mixture, including
zero cells, zero layer remainder and disconnected supports. -/
theorem gh_ig_limit_feasible_mix {m T r : ℕ}
    (high : Fin T → Fin m → Bool) (A B : RealTensor m T)
    (hA : ghIGLimitFeasible m T r high A)
    (hB : ghIGLimitFeasible m T r high B)
    (a : ℝ) (ha : 0 ≤ a) (ha1 : a ≤ 1) :
    ghIGLimitFeasible m T r high (mixTensor a A B) := by
  refine ⟨mix_tensor_nonnegative ha ha1 hA.1 hB.1, ?_, ?_, ?_, ?_⟩
  · rw [mass_mix, hA.2.1, hB.2.1]
    ring
  · intro t i
    rw [margin_mix, hA.2.2.1, hB.2.2.1]
    ring
  · intro e he0 he1
    simp [mixTensor, hA.2.2.2.1 e he0 he1, hB.2.2.2.1 e he0 he1]
  · intro t i
    rw [ig_row_layer_margin_mix, hA.2.2.2.2, hB.2.2.2.2]
    ring

/-- Any active cell of the regularizing reference stays positive. This is
only a cellwise claim; no connectivity of the reference is inferred. -/
theorem ig_mix_tensor_pos_of_right {m T : ℕ} (A B : RealTensor m T)
    (hA : ∀ e, 0 ≤ A e) (a : ℝ) (ha : 0 < a) (ha1 : a ≤ 1)
    (e : Cell m T) (hBe : 0 < B e) : 0 < mixTensor a A B e := by
  exact add_pos_of_nonneg_of_pos
    (mul_nonneg (sub_nonneg.mpr ha1) (hA e)) (mul_pos ha hBe)

/-- Arbitrary-filter convergence of the actual tensor mixture. -/
theorem ig_mix_tensor_tendsto {α : Type*} {l : Filter α} {m T : ℕ}
    (A B : RealTensor m T) (a : α → ℝ) (ha : Tendsto a l (𝓝 0)) :
    Tendsto (fun n => mixTensor (a n) A B) l (𝓝 A) := by
  apply tendsto_pi_nhds.mpr
  intro e
  have h : Tendsto (fun n => (1-a n)*A e+a n*B e) l
      (𝓝 ((1-(0:ℝ))*A e+(0:ℝ)*B e)) :=
    ((tendsto_const_nhds.sub ha).mul tendsto_const_nhds).add
      (ha.mul tendsto_const_nhds)
  simpa only [mixTensor, sub_zero, one_mul, zero_mul, add_zero] using h

end DegreeSix.GeneralTensor

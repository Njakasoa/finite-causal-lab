import DegreeSix.GeneralTensorAmplitudeTestData

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

theorem amplitude_center_bound {m T : ℕ} (y u : Potential m T)
    (hy : y ∈ unitDomain m T) (U : ℝ) (hU : 0 ≤ U)
    (hu : ∀ t i, |u t i| ≤ U) (t : Fin T) (i : Fin m) :
    |amplitudeCenterGeneral y u t i| ≤ 2*U := by
  have havg : |∑ j, (y t j)^T*u t j| ≤ U := by
    calc
      _ ≤ ∑ j, |(y t j)^T*u t j| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ j, (y t j)^T*U := by
        apply Finset.sum_le_sum
        intro j _
        rw [abs_mul, abs_of_nonneg (pow_nonneg (hy.1 t j) T)]
        exact mul_le_mul_of_nonneg_left (hu t j) (pow_nonneg (hy.1 t j) T)
      _ = U := by rw [← Finset.sum_mul, hy.2, one_mul]
  unfold amplitudeCenterGeneral
  have ha : |u t i - ∑ j, (y t j)^T*u t j| ≤
      |u t i| + |∑ j, (y t j)^T*u t j| := by
    simpa using abs_sub_le (u t i) 0 (∑ j, (y t j)^T*u t j)
  exact ha.trans (by linarith [hu t i, havg, hU])

theorem amplitude_center_limit {ι : Type*} {l : Filter ι} {m T : ℕ}
    (y : ι → Potential m T) (u : Potential m T)
    (hu : amplitudeCenteredGeneral u)
    (hβ : ∀ t i, Tendsto (fun n => (y n t i)^T) l (𝓝 (1/(m : ℝ)))) :
    ∀ t i, Tendsto (fun n => amplitudeCenterGeneral (y n) u t i) l (𝓝 (u t i)) := by
  intro t i
  have hs := tendsto_finsetSum (Finset.univ : Finset (Fin m))
    (fun j _ => (hβ t j).mul_const (u t j))
  have hz : (∑ j : Fin m, (1/(m : ℝ))*u t j) = 0 := by
    rw [← Finset.mul_sum, hu t, mul_zero]
  rw [hz] at hs
  simpa only [amplitudeCenterGeneral, sub_zero] using
    (tendsto_const_nhds.sub hs : Tendsto
      (fun n => u t i - ∑ j, (y n t j)^T*u t j) l (𝓝 (u t i-0)))

theorem amplitude_dot_general_limit {ι : Type*} {l : Filter ι} {m T : ℕ}
    (u v : ι → Potential m T) (a b : Potential m T)
    (hu : ∀ t i, Tendsto (fun n => u n t i) l (𝓝 (a t i)))
    (hv : ∀ t i, Tendsto (fun n => v n t i) l (𝓝 (b t i))) :
    Tendsto (fun n => amplitudeDotGeneral (u n) (v n)) l
      (𝓝 (amplitudeDotGeneral a b)) := by
  exact tendsto_finsetSum _ (fun t _ =>
    tendsto_finsetSum _ (fun i _ => (hu t i).mul (hv t i)))

theorem amplitude_pair_general_limit {ι : Type*} {l : Filter ι} {m T : ℕ}
    (C : ι → RealTensor m T) (u : ι → Potential m T)
    (D : RealTensor m T) (v : Potential m T)
    (hC : ∀ e, Tendsto (fun n => C n e) l (𝓝 (D e)))
    (hu : ∀ t i, Tendsto (fun n => u n t i) l (𝓝 (v t i))) :
    Tendsto (fun n => amplitudePairGeneral (C n) (u n)) l
      (𝓝 (amplitudePairGeneral D v)) := by
  apply tendsto_finsetSum
  intro e _
  apply (hC e).mul
  apply Tendsto.div_const
  apply Tendsto.sub
  · exact (tendsto_finsetSum _ (fun t _ => hu t (e t))).pow 2
  · exact tendsto_finsetSum _ (fun t _ => (hu t (e t)).pow 2)

end DegreeSix.GeneralTensor

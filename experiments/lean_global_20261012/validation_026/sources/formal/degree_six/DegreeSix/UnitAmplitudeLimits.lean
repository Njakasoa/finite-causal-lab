import DegreeSix.UnitAmplitudeRescaling

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling Filter

theorem amplitude_square_limit {ι : Type*} {l : Filter ι}
    (y x : ι → Potential) (β w : Potential)
    (hβ : ∀ r i, Tendsto (fun n => (y n r i)^3) l (𝓝 (β r i)))
    (hx : ∀ r i, Tendsto (fun n => x n r i) l (𝓝 (w r i))) :
    Tendsto (fun n => amplitudeSquare (y n) (x n)) l
      (𝓝 (∑ r, weightedSquare (β r) (w r))) := by
  exact tendsto_finsetSum Finset.univ (fun r _ =>
    weighted_square_limit _ _ _ _ (hβ r) (hx r))

theorem amplitude_cube_limit {ι : Type*} {l : Filter ι}
    (y x : ι → Potential) (β w : Potential)
    (hβ : ∀ r i, Tendsto (fun n => (y n r i)^3) l (𝓝 (β r i)))
    (hx : ∀ r i, Tendsto (fun n => x n r i) l (𝓝 (w r i))) :
    Tendsto (fun n => amplitudeCube (y n) (x n)) l
      (𝓝 (∑ r, weightedThird (β r) (w r))) := by
  exact tendsto_finsetSum Finset.univ (fun r _ =>
    weighted_third_limit _ _ _ _ (hβ r) (hx r))

/-- Normalization of the actual varying amplitudes forces their weighted
    limiting mean to vanish. No centering hypothesis is imported. -/
theorem unit_amplitude_limit_mean_zero {ι : Type*} {l : Filter ι} [NeBot l]
    (q : ι → ℕ) (hq : Tendsto q l atTop) (y x : ι → Potential) (β w : Potential)
    (hy : ∀ᶠ n in l, y n∈unitDomain)
    (hp : ∀ᶠ n in l, amplitudeTest (q n) (y n) (x n)∈unitDomain)
    (hβ : ∀ r i, Tendsto (fun n => (y n r i)^3) l (𝓝 (β r i)))
    (hx : ∀ r i, Tendsto (fun n => x n r i) l (𝓝 (w r i))) (r : Fin 3) :
    (∑ i, β r i*w r i)=0 := by
  have hi : Tendsto (fun n => 1/(q n : ℝ)^2) l (𝓝 (0 : ℝ)) := by
    simpa only [one_div,inv_pow,zero_pow (by decide : (2 : ℕ)≠0)] using
      (inverse_natural_sequence_limit q hq).pow 2
  have hV := weighted_square_limit _ _ _ _ (hβ r) (hx r)
  have hT := weighted_third_limit _ _ _ _ (hβ r) (hx r)
  have he : (fun n => ∑ i, (y n r i)^3*x n r i) =ᶠ[l]
      (fun n => -(1/(q n : ℝ)^2)*weightedSquare (fun i => (y n r i)^3) (x n r)-
        (1/(q n : ℝ)^2)^2*weightedThird (fun i => (y n r i)^3) (x n r)/3) := by
    filter_upwards [hy,hp,hq.eventually (eventually_ge_atTop (1 : ℕ))] with n hyn hpn hqn
    have hqn0 : (q n : ℝ)≠0 := by exact_mod_cast (show q n≠0 by omega)
    exact unit_scaled_amplitude_mean (y n) (x n) hyn (by positivity) hpn r
  have hz : Tendsto (fun n => ∑ i, (y n r i)^3*x n r i) l (𝓝 (0 : ℝ)) := by
    apply (tendsto_congr' he).mpr
    simpa only [neg_zero,zero_mul,zero_pow (by decide : (2 : ℕ)≠0),zero_div,sub_zero] using
      (hi.neg.mul hV).sub (((hi.pow 2).mul hT).div_const 3)
  have hw := tendsto_finsetSum Finset.univ (fun i _ => (hβ r i).mul (hx r i))
  exact tendsto_nhds_unique hw hz

theorem unit_uniform_amplitude_limit_centered {ι : Type*} {l : Filter ι} [NeBot l]
    (q : ι → ℕ) (hq : Tendsto q l atTop) (y x : ι → Potential) (w : Potential)
    (hy : ∀ᶠ n in l, y n∈unitDomain)
    (hp : ∀ᶠ n in l, amplitudeTest (q n) (y n) (x n)∈unitDomain)
    (hβ : ∀ r i, Tendsto (fun n => (y n r i)^3) l (𝓝 (1/16 : ℝ)))
    (hx : ∀ r i, Tendsto (fun n => x n r i) l (𝓝 (w r i))) : centered w := by
  intro r
  have h := unit_amplitude_limit_mean_zero q hq y x (fun _ _ => (1/16 : ℝ)) w hy hp hβ hx r
  rw [← Finset.mul_sum] at h
  linarith

/-- The actual value limit follows from cell, residual and amplitude limits
    and the exact unit constraint. The cubic remainder tends to zero. -/
theorem unit_amplitude_value_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (A : ι → RealTensor) (y x : ι → Potential)
    (D : RealTensor) (g β w : Potential) (value : ℝ)
    (hy : ∀ᶠ n in l, y n∈unitDomain)
    (hp : ∀ᶠ n in l, amplitudeTest (q n) (y n) (x n)∈unitDomain)
    (hβ : ∀ r i, Tendsto (fun n => (y n r i)^3) l (𝓝 (β r i)))
    (hD : ∀ e, Tendsto (fun n => weightedTensor (A n) (y n) e/(q n : ℝ)) l (𝓝 (D e)))
    (hg : ∀ r i, Tendsto (fun n => (q n : ℝ)*amplitudeResidual (A n) (y n)
      (evaluate (A n) (y n)) r i) l (𝓝 (g r i)))
    (hv : Tendsto (fun n => evaluate (A n) (y n)/(q n : ℝ)) l (𝓝 value))
    (hx : ∀ r i, Tendsto (fun n => x n r i) l (𝓝 (w r i))) :
    Tendsto (fun n => (q n : ℝ)^3*(evaluate (A n) (amplitudeTest (q n) (y n) (x n))-
      evaluate (A n) (y n))) l
      (𝓝 (dot g w+amplitudePair D w-value*(∑ r, weightedSquare (β r) (w r)))) := by
  have he : (fun n => (q n : ℝ)^3*(evaluate (A n) (amplitudeTest (q n) (y n) (x n))-
      evaluate (A n) (y n))) =ᶠ[l]
      (fun n => dot (fun r i => (q n : ℝ)*amplitudeResidual (A n) (y n)
          (evaluate (A n) (y n)) r i) (x n)+
        amplitudePair (fun e => weightedTensor (A n) (y n) e/(q n : ℝ)) (x n)-
        (evaluate (A n) (y n)/(q n : ℝ))*amplitudeSquare (y n) (x n)+
        ((q n : ℝ)⁻¹)^2*(evaluate (fun e => weightedTensor (A n) (y n) e/(q n : ℝ)) (x n)-
          (evaluate (A n) (y n)/(q n : ℝ))/3*amplitudeCube (y n) (x n))) := by
    filter_upwards [hy,hp,hq.eventually (eventually_ge_atTop (1 : ℕ))] with n hyn hpn hqn
    exact scaled_unit_amplitude_value (q n) (by omega) (A n) (y n) (x n) hyn hpn
  have hL := potential_dot_limit _ x g w hg hx
  have hP := amplitude_pair_limit _ x D w hD hx
  have hS := amplitude_square_limit y x β w hβ hx
  have hT := amplitude_cube_limit y x β w hβ hx
  have hE := amplitude_cubic_evaluation_limit _ x D w hD hx
  have hi := inverse_natural_sequence_limit q hq
  apply (tendsto_congr' he).mpr
  simpa only [zero_pow (by decide : (2 : ℕ)≠0),zero_mul,add_zero] using
    ((hL.add hP).sub (hv.mul hS)).add ((hi.pow 2).mul (hE.sub ((hv.div_const 3).mul hT)))

end DegreeSix.Tensor

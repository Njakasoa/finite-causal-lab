import DegreeSix.GeneralTensorMaximizerAmplitudeRepresentation
import DegreeSix.GeneralTensorAmplitudeCentering

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- Taking an integer power cannot decrease distance to one on the
nonnegative half-line. This also includes a zero amplitude. -/
theorem abs_sub_one_le_abs_power_sub_one {T : ℕ} (hT : 0 < T)
    (a : ℝ) (ha : 0 ≤ a) : |a - 1| ≤ |a^T - 1| := by
  cases T with
  | zero => omega
  | succ n =>
    by_cases ha1 : 1 ≤ a
    · have hp : ∀ k : ℕ, a ≤ a^(k+1) := by
        intro k
        induction k with
        | zero => simp
        | succ k ih =>
          rw [pow_succ]
          have hmul := mul_nonneg (sub_nonneg.mpr ha1) (pow_nonneg ha (k+1))
          nlinarith
      rw [abs_of_nonneg (by linarith : 0 ≤ a-1),
        abs_of_nonneg (by linarith [hp n] : 0 ≤ a^(n+1)-1)]
      linarith [hp n]
    · have ha1' : a ≤ 1 := le_of_not_ge ha1
      have hp : ∀ k : ℕ, a^(k+1) ≤ a := by
        intro k
        induction k with
        | zero => simp
        | succ k ih =>
          rw [pow_succ]
          have hmul := mul_nonneg (sub_nonneg.mpr ha1') (pow_nonneg ha (k+1))
          nlinarith
      rw [abs_of_nonpos (by linarith : a-1 ≤ 0),
        abs_of_nonpos (by linarith [hp n] : a^(n+1)-1 ≤ 0)]
      linarith [hp n]

theorem amplitude_ratio_scaled_bound {T : ℕ} (hT : 0 < T)
    (x y q b K : ℝ) (hx : 0 ≤ x) (hy : 0 < y)
    (hb : 0 < b) (hfloor : b ≤ y^T)
    (hbound : q^2 * |x^T-y^T| ≤ K) :
    q^2 * |x/y-1| ≤ K/b := by
  have hpow : 0 < y^T := pow_pos hy T
  have hd := abs_sub_one_le_abs_power_sub_one hT (x/y) (div_nonneg hx hy.le)
  have he : (x/y)^T - 1 = (x^T-y^T)/y^T := by
    rw [div_pow]
    field_simp [ne_of_gt hpow]
  rw [he, abs_div, abs_of_pos hpow] at hd
  have hm := (le_div_iff₀ hpow).mp hd
  have hm' : y^T * |x/y-1| ≤ |x^T-y^T| := by simpa only [mul_comm] using hm
  have hfloor' := mul_le_mul_of_nonneg_right hfloor (abs_nonneg (x/y-1))
  have hscaled := mul_le_mul_of_nonneg_left (hfloor'.trans hm') (sq_nonneg q)
  apply (le_div_iff₀ hb).2
  nlinarith [hscaled]

theorem amplitude_mode_average_abs_bound {m T : ℕ}
    (x y : Potential m T) (hyunit : y ∈ unitDomain m T)
    (d : ℝ) (hclose : ∀ t i, |x t i/y t i-1| ≤ d) (t : Fin T) :
    |amplitudeModeAverage x y t - 1| ≤ d := by
  have he : amplitudeModeAverage x y t - 1 =
      ∑ i, (y t i)^T * (x t i/y t i-1) := by
    simp only [mul_sub, mul_one, Finset.sum_sub_distrib, hyunit.2]
    rfl
  rw [he]
  calc
    _ ≤ ∑ i, |(y t i)^T * (x t i/y t i-1)| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i, (y t i)^T * d := by
      apply Finset.sum_le_sum
      intro i _
      rw [abs_mul, abs_of_nonneg (pow_nonneg (hyunit.1 t i) T)]
      exact mul_le_mul_of_nonneg_left (hclose t i) (pow_nonneg (hyunit.1 t i) T)
    _ = d := by rw [← Finset.sum_mul, hyunit.2 t, one_mul]

/-- The exact inverse coordinates are uniformly bounded once the power
localization has controlled the amplitude ratios. The stronger fourth-order
estimate on the mode mean is not required. -/
theorem inverse_amplitude_bound_of_scaled_ratio {m T : ℕ}
    (q : ℕ) (hq : 0 < q) (x y : Potential m T)
    (hyunit : y ∈ unitDomain m T) (D : ℝ) (hD : 0 ≤ D)
    (hsmall : 2*D ≤ (q : ℝ)^2)
    (hclose : ∀ t i, (q : ℝ)^2 * |x t i/y t i-1| ≤ D) :
    (∀ t, 1/2 ≤ amplitudeModeAverage x y t) ∧
      (∀ t i, |inverseAmplitudePotential q x y t i| ≤ 4*D) := by
  have hq0 : (0 : ℝ) < (q : ℝ) := by exact_mod_cast hq
  have hq2 : (0 : ℝ) < (q : ℝ)^2 := pow_pos hq0 _
  have hr : ∀ t i, |x t i/y t i-1| ≤ D/(q : ℝ)^2 := by
    intro t i
    apply (le_div_iff₀ hq2).2
    nlinarith [hclose t i]
  have havg (t : Fin T) := amplitude_mode_average_abs_bound x y hyunit
    (D/(q : ℝ)^2) hr t
  have hhalf : D/(q : ℝ)^2 ≤ 1/2 := by
    apply (div_le_iff₀ hq2).2
    linarith
  have hs : ∀ t, 1/2 ≤ amplitudeModeAverage x y t := by
    intro t
    have hb := (abs_le.mp (havg t)).1
    linarith
  refine ⟨hs, ?_⟩
  intro t i
  have hspos : 0 < amplitudeModeAverage x y t := by linarith [hs t]
  have hdiff : |x t i/y t i-amplitudeModeAverage x y t| ≤
      2*D/(q : ℝ)^2 := by
    have ht := abs_sub_le (x t i/y t i) 1 (amplitudeModeAverage x y t)
    rw [abs_sub_comm (1 : ℝ) (amplitudeModeAverage x y t)] at ht
    calc
      _ ≤ |x t i/y t i-1| + |amplitudeModeAverage x y t-1| := ht
      _ ≤ D/(q : ℝ)^2 + D/(q : ℝ)^2 := add_le_add (hr t i) (havg t)
      _ = 2*D/(q : ℝ)^2 := by ring
  have hdiff' := (le_div_iff₀ hq2).mp hdiff
  have he : x t i/y t i/amplitudeModeAverage x y t - 1 =
      (x t i/y t i-amplitudeModeAverage x y t) / amplitudeModeAverage x y t := by
    field_simp [ne_of_gt hspos]
  unfold inverseAmplitudePotential
  rw [abs_mul, abs_of_nonneg hq2.le, he, abs_div, abs_of_pos hspos]
  rw [← mul_div_assoc]
  apply (div_le_iff₀ hspos).2
  nlinarith [mul_nonneg hD (sub_nonneg.mpr (hs t))]

theorem weighted_center_limit_centered {ι : Type*} {l : Filter ι} [NeBot l]
    {m T : ℕ} (hm : 0 < m) (y w : ι → Potential m T) (u : Potential m T)
    (hcenter : ∀ᶠ n in l, ∀ t, (∑ i, (y n t i)^T*w n t i) = 0)
    (hβ : ∀ t i, Tendsto (fun n => (y n t i)^T) l (𝓝 (1/(m : ℝ))))
    (hw : ∀ t i, Tendsto (fun n => w n t i) l (𝓝 (u t i))) :
    amplitudeCenteredGeneral u := by
  intro t
  have hs := tendsto_finsetSum Finset.univ (fun i _ => (hβ t i).mul (hw t i))
  have hz : Tendsto (fun n => ∑ i, (y n t i)^T*w n t i) l (𝓝 (0 : ℝ)) := by
    apply tendsto_const_nhds.congr'
    filter_upwards [hcenter] with n hn
    exact (hn t).symm
  have he := tendsto_nhds_unique hs hz
  rw [← Finset.mul_sum] at he
  have hmne : (m : ℝ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hm)
  exact (mul_eq_zero.mp he).resolve_left (one_div_ne_zero hmne)

end DegreeSix.GeneralTensor

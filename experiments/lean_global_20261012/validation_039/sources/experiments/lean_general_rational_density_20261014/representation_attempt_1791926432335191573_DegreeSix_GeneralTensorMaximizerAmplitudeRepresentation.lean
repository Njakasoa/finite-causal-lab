import DegreeSix.GeneralTensorAmplitudeNormalization

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology

/-- The modewise mean of the actual amplitude ratio, weighted by the
reference probability coordinates. No maximizer is postulated here. -/
def amplitudeModeAverage {m T : ℕ} (x y : Potential m T) (t : Fin T) : ℝ :=
  ∑ i, (y t i)^T * (x t i / y t i)

/-- Inverse coordinates for the actual normalized amplitude test. -/
def inverseAmplitudePotential {m T : ℕ} (q : ℕ)
    (x y : Potential m T) : Potential m T :=
  fun t i => (q : ℝ)^2 *
    ((x t i / y t i) / amplitudeModeAverage x y t - 1)

theorem amplitude_mode_average_pos {m T : ℕ} (hT : 0 < T)
    (x y : Potential m T) (hx : x ∈ unitDomain m T)
    (hy : ∀ t i, 0 < y t i) (t : Fin T) :
    0 < amplitudeModeAverage x y t := by
  classical
  obtain ⟨i, hi⟩ : ∃ i, 0 < x t i := by
    by_contra h
    push Not at h
    have hz : ∀ i, x t i = 0 := fun i => le_antisymm (h i) (hx.1 t i)
    have hs := hx.2 t
    simp only [hz, zero_pow (Nat.ne_of_gt hT), Finset.sum_const_zero] at hs
    norm_num at hs
  apply lt_of_lt_of_le (b := (y t i)^T * (x t i / y t i))
  · exact mul_pos (pow_pos (hy t i) T) (div_pos hi (hy t i))
  · exact Finset.single_le_sum
      (fun j _ => mul_nonneg (pow_nonneg (hy t j).le T)
        (div_nonneg (hx.1 t j) (hy t j).le)) (Finset.mem_univ i)

theorem inverse_amplitude_weighted_center {m T : ℕ} (q : ℕ)
    (x y : Potential m T) (hyunit : y ∈ unitDomain m T)
    (hs : ∀ t, amplitudeModeAverage x y t ≠ 0) (t : Fin T) :
    (∑ i, (y t i)^T * inverseAmplitudePotential q x y t i) = 0 := by
  unfold inverseAmplitudePotential
  calc
    _ = (q : ℝ)^2 * ((∑ i, (y t i)^T * (x t i / y t i)) /
        amplitudeModeAverage x y t - ∑ i, (y t i)^T) := by
      rw [mul_sub, Finset.sum_div, Finset.mul_sum, Finset.mul_sum,
        ← Finset.sum_sub_distrib]
      apply Finset.sum_congr rfl
      intro i _
      ring
    _ = 0 := by
      rw [hyunit.2 t]
      change (q : ℝ)^2 * (amplitudeModeAverage x y t /
        amplitudeModeAverage x y t - 1) = 0
      rw [div_self (hs t)]
      ring

theorem raw_inverse_amplitude {m T : ℕ} (q : ℕ) (hq : 0 < q)
    (x y : Potential m T) (hy : ∀ t i, 0 < y t i)
    (hs : ∀ t, amplitudeModeAverage x y t ≠ 0) (t : Fin T) (i : Fin m) :
    rawAmplitudeTestGeneral q y (inverseAmplitudePotential q x y) t i =
      x t i / amplitudeModeAverage x y t := by
  have hq0 : (q : ℝ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hq)
  simp only [rawAmplitudeTestGeneral, amplitudeProfileGeneral,
    amplitudeTestStep, inverseAmplitudePotential]
  (field_simp [hq0, ne_of_gt (hy t i), hs t]; ring)

theorem inverse_amplitude_mode_mass {m T : ℕ} (q : ℕ) (hq : 0 < q)
    (x y : Potential m T) (hx : x ∈ unitDomain m T)
    (hy : ∀ t i, 0 < y t i)
    (hs : ∀ t, amplitudeModeAverage x y t ≠ 0) (t : Fin T) :
    amplitudeModeMassGeneral q y (inverseAmplitudePotential q x y) t =
      (1 / amplitudeModeAverage x y t)^T := by
  rw [amplitude_mode_mass_eq_raw]
  simp_rw [raw_inverse_amplitude q hq x y hy hs, div_pow]
  rw [← Finset.sum_div, hx.2 t]
  norm_num

theorem inverse_amplitude_mode_root {m T : ℕ} (hT : 0 < T)
    (q : ℕ) (hq : 0 < q) (x y : Potential m T)
    (hx : x ∈ unitDomain m T) (hy : ∀ t i, 0 < y t i) (t : Fin T) :
    amplitudeModeRootGeneral q y (inverseAmplitudePotential q x y) t =
      1 / amplitudeModeAverage x y t := by
  have hs := amplitude_mode_average_pos hT x y hx hy
  unfold amplitudeModeRootGeneral
  rw [inverse_amplitude_mode_mass q hq x y hx hy (fun t => ne_of_gt (hs t)) t]
  exact root_power hT (div_nonneg (by norm_num) (hs t).le)

/-- Every admissible competitor, including boundary points, is exactly one
of the normalized tests. No stationarity or convergence is assumed. -/
theorem normalized_inverse_amplitude {m T : ℕ} (hT : 0 < T)
    (q : ℕ) (hq : 0 < q) (x y : Potential m T)
    (hx : x ∈ unitDomain m T) (hy : ∀ t i, 0 < y t i) :
    normalizedAmplitudeTestGeneral q y (inverseAmplitudePotential q x y) = x := by
  have hs := amplitude_mode_average_pos hT x y hx hy
  funext t i
  unfold normalizedAmplitudeTestGeneral
  rw [raw_inverse_amplitude q hq x y hy (fun t => ne_of_gt (hs t)),
    inverse_amplitude_mode_root hT q hq x y hx hy]
  field_simp [ne_of_gt (hs t)]

theorem admissible_normalized_amplitude_representation {m T : ℕ} (hT : 0 < T)
    (q : ℕ) (hq : 0 < q) (x y : Potential m T)
    (hx : x ∈ unitDomain m T) (hyunit : y ∈ unitDomain m T)
    (hy : ∀ t i, 0 < y t i) :
    ∃ w : Potential m T, (∀ t, (∑ i, (y t i)^T * w t i) = 0) ∧
      normalizedAmplitudeTestGeneral q y w = x := by
  refine ⟨inverseAmplitudePotential q x y, ?_,
    normalized_inverse_amplitude hT q hq x y hx hy⟩
  exact inverse_amplitude_weighted_center q x y hyunit
    (fun t => ne_of_gt (amplitude_mode_average_pos hT x y hx hy t))

end DegreeSix.GeneralTensor

import DegreeSix.GeneralTensorAmplitudeCentering
import Mathlib.Data.EReal.Basic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- The quadratic objective at the amplitude scale. No invertibility is assumed. -/
def amplitudeEnergyObjectiveGeneral {m T : ℕ} (B : RealTensor m T)
    (δ : Potential m T) (c : ℝ) (u : Potential m T) : ℝ :=
  -(c / (m : ℝ)) * amplitudeDotGeneral δ u -
    amplitudeGraphGeneral B u / (2 * (m : ℝ))

/-- The same objective in the physical IG coordinate x = (T/m) u. -/
def igProfileObjectiveGeneral {m T : ℕ} (B : RealTensor m T)
    (δ : Potential m T) (c : ℝ) (x : Potential m T) : ℝ :=
  -(c / (T : ℝ)) * amplitudeDotGeneral δ x -
    (m : ℝ) / (2 * (T : ℝ)^2) * amplitudeGraphGeneral B x

/-- An extended supremum is necessary when a singular support has a forced
kernel direction. No maximizer or finite value is postulated. -/
def amplitudeEnergyGeneral {m T : ℕ} (B : RealTensor m T)
    (δ : Potential m T) (c : ℝ) : EReal :=
  ⨆ u : {u : Potential m T // amplitudeCenteredGeneral u},
    (amplitudeEnergyObjectiveGeneral B δ c u.1 : EReal)

theorem amplitude_graph_nonneg {m T : ℕ} (B : RealTensor m T)
    (hB : ∀ e, 0 ≤ B e) (u : Potential m T) :
    0 ≤ amplitudeGraphGeneral B u := by
  apply div_nonneg _ (by norm_num)
  apply Finset.sum_nonneg
  intro e _
  apply mul_nonneg (hB e)
  exact Finset.sum_nonneg (fun i _ => Finset.sum_nonneg (fun j _ => sq_nonneg _))

theorem amplitude_graph_pair_identity {m T : ℕ} (B : RealTensor m T)
    (hmargin : ∀ t i, margin B t i = 1) (u : Potential m T) :
    amplitudeGraphGeneral B u =
      ((T : ℝ)-1)*(∑ t, ∑ i, (u t i)^2) - 2*amplitudePairGeneral B u := by
  have hs := amplitude_margin_linear_test B (fun t i => (u t i)^2)
  simp only [amplitudeDotGeneral, hmargin, one_mul] at hs
  calc
    amplitudeGraphGeneral B u =
        ∑ e, B e * (((T : ℝ)-1)*(∑ t, (u t (e t))^2) -
          2*amplitudeModePair (fun t => u t (e t))) := by
      unfold amplitudeGraphGeneral
      rw [Finset.sum_div]
      apply Finset.sum_congr rfl
      intro e _
      rw [ordered_pair_variance_identity]
      unfold amplitudeModePair
      ring
    _ = ((T : ℝ)-1)*(∑ e, B e*(∑ t, (u t (e t))^2)) -
        2*amplitudePairGeneral B u := by
      unfold amplitudePairGeneral
      simp only [mul_sub, Finset.sum_sub_distrib, Finset.mul_sum]
      apply congrArg₂ (fun a b : ℝ => a-b)
      · apply Finset.sum_congr rfl
        intro e _
        ring
      · apply Finset.sum_congr rfl
        intro e _
        ring
    _ = _ := by rw [← hs]

theorem amplitude_dot_scale_right {m T : ℕ} (δ u : Potential m T) (a : ℝ) :
    amplitudeDotGeneral δ (fun t i => a*u t i) =
      a*amplitudeDotGeneral δ u := by
  unfold amplitudeDotGeneral
  simp only [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro t _
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem amplitude_graph_scale {m T : ℕ} (B : RealTensor m T)
    (u : Potential m T) (a : ℝ) :
    amplitudeGraphGeneral B (fun t i => a*u t i) = a^2*amplitudeGraphGeneral B u := by
  have he (e : Cell m T) :
      B e * orderedPairEnergy (fun t => a*u t (e t)) =
      a^2 * (B e * orderedPairEnergy (fun t => u t (e t))) := by
    unfold orderedPairEnergy
    simp only [← mul_sub, mul_pow, ← Finset.mul_sum]
    ring
  unfold amplitudeGraphGeneral
  simp_rw [he]
  rw [← Finset.mul_sum]
  ring

theorem amplitude_energy_objective_physical {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (B : RealTensor m T)
    (δ x : Potential m T) (c : ℝ) :
    amplitudeEnergyObjectiveGeneral B δ c (fun t i => ((m : ℝ)/(T : ℝ))*x t i) =
      igProfileObjectiveGeneral B δ c x := by
  unfold amplitudeEnergyObjectiveGeneral igProfileObjectiveGeneral
  rw [amplitude_dot_scale_right, amplitude_graph_scale]
  have hm0 : (m : ℝ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hm)
  have hT0 : (T : ℝ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hT)
  field_simp only [hm0, hT0]
  ring

theorem amplitude_centered_zero {m T : ℕ} :
    amplitudeCenteredGeneral (fun (_ : Fin T) (_ : Fin m) => (0 : ℝ)) := by
  intro t
  simp

theorem amplitude_centered_scale {m T : ℕ} (u : Potential m T)
    (hu : amplitudeCenteredGeneral u) (a : ℝ) :
    amplitudeCenteredGeneral (fun t i => a*u t i) := by
  intro t
  rw [← Finset.mul_sum, hu t, mul_zero]

theorem amplitude_energy_objective_zero {m T : ℕ} (B : RealTensor m T)
    (δ : Potential m T) (c : ℝ) :
    amplitudeEnergyObjectiveGeneral B δ c (fun _ _ => 0) = 0 := by
  simp [amplitudeEnergyObjectiveGeneral, amplitudeDotGeneral,
    amplitudeGraphGeneral, orderedPairEnergy]

theorem amplitude_energy_test_le {m T : ℕ} (B : RealTensor m T)
    (δ : Potential m T) (c : ℝ) (u : Potential m T)
    (hu : amplitudeCenteredGeneral u) :
    (amplitudeEnergyObjectiveGeneral B δ c u : EReal) ≤ amplitudeEnergyGeneral B δ c := by
  exact le_iSup (fun v : {v : Potential m T // amplitudeCenteredGeneral v} =>
    (amplitudeEnergyObjectiveGeneral B δ c v.1 : EReal)) ⟨u, hu⟩

theorem amplitude_energy_nonneg {m T : ℕ} (B : RealTensor m T)
    (δ : Potential m T) (c : ℝ) : 0 ≤ amplitudeEnergyGeneral B δ c := by
  have h := amplitude_energy_test_le B δ c (fun _ _ => 0) amplitude_centered_zero
  simpa only [amplitude_energy_objective_zero, EReal.coe_zero] using h

/-- Every finite cluster upper bound for all tests bounds their extended
supremum, even when the interaction graph is disconnected. -/
theorem amplitude_energy_le_of_all_tests {m T : ℕ} (B : RealTensor m T)
    (δ : Potential m T) (c L : ℝ)
    (h : ∀ u : Potential m T, amplitudeCenteredGeneral u →
      amplitudeEnergyObjectiveGeneral B δ c u ≤ L) :
    amplitudeEnergyGeneral B δ c ≤ (L : EReal) := by
  apply iSup_le
  intro u
  exact EReal.coe_le_coe_iff.mpr (h u.1 u.2)

end DegreeSix.GeneralTensor

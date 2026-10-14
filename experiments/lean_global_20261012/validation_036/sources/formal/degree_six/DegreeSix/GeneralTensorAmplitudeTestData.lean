import DegreeSix.GeneralTensorGlobalCurvature
import DegreeSix.GeneralTensorScalarRootLimit

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- The unordered quadratic coefficient, expressed without choosing an order. -/
def amplitudeModePair {T : ℕ} (v : Fin T → ℝ) : ℝ :=
  ((∑ t, v t)^2 - ∑ t, (v t)^2) / 2

def amplitudePairGeneral {m T : ℕ} (C : RealTensor m T) (u : Potential m T) : ℝ :=
  ∑ e, C e * amplitudeModePair (fun t => u t (e t))

def amplitudeDotGeneral {m T : ℕ} (u v : Potential m T) : ℝ :=
  ∑ t, ∑ i, u t i * v t i

def amplitudeCenteredGeneral {m T : ℕ} (u : Potential m T) : Prop :=
  ∀ t, (∑ i, u t i) = 0

def amplitudeProfileGeneral {m T : ℕ} (y h : Potential m T) : Potential m T :=
  fun t i => y t i * (1 + h t i)

def amplitudeResidualGeneral {m T : ℕ} (A : RealTensor m T)
    (y : Potential m T) (value : ℝ) : Potential m T :=
  fun t i => margin (weightedTensor A y) t i - value * (y t i)^T

/-- Weighted centering is exact for every reference in the unit domain. -/
def amplitudeCenterGeneral {m T : ℕ} (y u : Potential m T) : Potential m T :=
  fun t i => u t i - ∑ j, (y t j)^T * u t j

def amplitudeTestStep (q : ℕ) : ℝ := ((q : ℝ)⁻¹)^2

def rawAmplitudeTestGeneral {m T : ℕ} (q : ℕ)
    (y w : Potential m T) : Potential m T :=
  amplitudeProfileGeneral y (fun t i => amplitudeTestStep q * w t i)

def amplitudeModeMassGeneral {m T : ℕ} (q : ℕ)
    (y w : Potential m T) (t : Fin T) : ℝ :=
  ∑ i, (y t i)^T * (1 + amplitudeTestStep q * w t i)^T

def amplitudeModeRootGeneral {m T : ℕ} (q : ℕ)
    (y w : Potential m T) (t : Fin T) : ℝ :=
  (amplitudeModeMassGeneral q y w t)^((T : ℝ)⁻¹)

def amplitudeTestNormalizerGeneral {m T : ℕ} (q : ℕ)
    (y w : Potential m T) : ℝ :=
  ∏ t, (amplitudeModeRootGeneral q y w t)⁻¹

def normalizedAmplitudeTestGeneral {m T : ℕ} (q : ℕ)
    (y w : Potential m T) : Potential m T :=
  fun t i => rawAmplitudeTestGeneral q y w t i / amplitudeModeRootGeneral q y w t

/-- This is the usual sum over unordered differences, via half the ordered sum. -/
def amplitudeGraphGeneral {m T : ℕ} (B : RealTensor m T) (u : Potential m T) : ℝ :=
  (∑ e, B e * orderedPairEnergy (fun t => u t (e t))) / 2

theorem amplitude_center_exact {m T : ℕ} (y u : Potential m T)
    (hy : y ∈ unitDomain m T) (t : Fin T) :
    (∑ i, (y t i)^T * amplitudeCenterGeneral y u t i) = 0 := by
  simp only [amplitudeCenterGeneral, mul_sub, Finset.sum_sub_distrib,
    ← Finset.sum_mul, hy.2, one_mul, sub_self]

theorem amplitude_mode_mass_eq_raw {m T : ℕ} (q : ℕ)
    (y w : Potential m T) (t : Fin T) :
    amplitudeModeMassGeneral q y w t = ∑ i, (rawAmplitudeTestGeneral q y w t i)^T := by
  simp only [amplitudeModeMassGeneral, rawAmplitudeTestGeneral,
    amplitudeProfileGeneral, mul_pow]

theorem normalized_amplitude_general_value {m T : ℕ} (q : ℕ)
    (A : RealTensor m T) (y w : Potential m T) :
    evaluate A (normalizedAmplitudeTestGeneral q y w) =
      amplitudeTestNormalizerGeneral q y w * evaluate A (rawAmplitudeTestGeneral q y w) := by
  unfold evaluate normalizedAmplitudeTestGeneral amplitudeTestNormalizerGeneral
  simp only [div_eq_mul_inv, Finset.prod_mul_distrib]
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro e _
  ring

/-- The finite marginal identity for any coordinate test, not just powers. -/
theorem amplitude_margin_linear_test {m T : ℕ}
    (C : RealTensor m T) (w : Potential m T) :
    amplitudeDotGeneral (margin C) w = ∑ e, C e * (∑ t, w t (e t)) := by
  unfold amplitudeDotGeneral margin
  simp only [Finset.sum_mul]
  calc
    _ = ∑ t, ∑ e, ∑ i, (if e t = i then C e else 0) * w t i := by
      apply Finset.sum_congr rfl
      intro t _
      rw [Finset.sum_comm]
    _ = ∑ e, ∑ t, ∑ i, (if e t = i then C e else 0) * w t i := by
      rw [Finset.sum_comm]
    _ = _ := by
      apply Finset.sum_congr rfl
      intro e _
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro t _
      simp

end DegreeSix.GeneralTensor

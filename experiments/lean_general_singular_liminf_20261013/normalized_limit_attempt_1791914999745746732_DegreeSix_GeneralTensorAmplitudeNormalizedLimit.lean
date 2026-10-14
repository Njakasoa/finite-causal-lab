import DegreeSix.GeneralTensorAmplitudeNormalization
import DegreeSix.GeneralTensorAmplitudeRawLimit

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- The actual modewise normalized test has the raw quadratic gain minus
its independently proved mode-mass correction. No limit for the normalizer
is assumed, and zero cells of the limiting tensor are allowed. -/
theorem amplitude_normalized_scaled_limit {ι : Type*} {l : Filter ι} [NeBot l]
    {m T : ℕ} (hT : 2 ≤ T)
    (q : ι → ℕ) (A : ι → RealTensor m T)
    (y w : ι → Potential m T) (D : RealTensor m T)
    (g u β : Potential m T) (value : ℝ)
    (hq : Tendsto q l atTop)
    (hA : ∀ᶠ n in l, ∀ e, 0 ≤ A n e)
    (hy : ∀ᶠ n in l, y n ∈ unitDomain m T)
    (hcenter : ∀ᶠ n in l, ∀ t,
      (∑ i, (y n t i)^T * w n t i) = 0)
    (hβ : ∀ t i, Tendsto (fun n => (y n t i)^T) l (𝓝 (β t i)))
    (hweighted : ∀ e, Tendsto
      (fun n => weightedTensor (A n) (y n) e/(q n : ℝ)) l (𝓝 (D e)))
    (hres : ∀ t i, Tendsto
      (fun n => (q n : ℝ) *
        amplitudeResidualGeneral (A n) (y n) (evaluate (A n) (y n)) t i)
      l (𝓝 (g t i)))
    (hw : ∀ t i, Tendsto (fun n => w n t i) l (𝓝 (u t i)))
    (hvalue : Tendsto
      (fun n => evaluate (A n) (y n)/(q n : ℝ)) l (𝓝 value)) :
    Tendsto (fun n => (q n : ℝ)^3 *
      (evaluate (A n) (normalizedAmplitudeTestGeneral (q n) (y n) (w n)) -
        evaluate (A n) (y n))) l
      (𝓝 (amplitudeDotGeneral g u + amplitudePairGeneral D u -
        value * (((T : ℝ) - 1) / 2) *
          (∑ t, ∑ i, β t i * (u t i)^2))) := by
  let N : ι → ℝ := fun n =>
    amplitudeTestNormalizerGeneral (q n) (y n) (w n)
  let R : ι → ℝ := fun n =>
    evaluate (A n) (rawAmplitudeTestGeneral (q n) (y n) (w n))
  let E : ι → ℝ := fun n => evaluate (A n) (y n)
  have hraw := amplitude_raw_scaled_limit q A y w D g u value
    hq hA hy hcenter hweighted hres hw hvalue
  have hN := amplitude_test_normalizer_limit q hq y w β u hy hβ hw
  have hN4 := amplitude_test_normalizer_scaled_limit hT q hq y w β u
    hy hcenter hβ hw
  have hmain := (hN.mul hraw).add (hN4.mul hvalue)
  have hmain' : Tendsto (fun n =>
      N n * ((q n : ℝ)^3 * (R n - E n)) +
        ((q n : ℝ)^4 * (N n - 1)) * (E n/(q n : ℝ))) l
      (𝓝 (amplitudeDotGeneral g u + amplitudePairGeneral D u -
        value * (((T : ℝ) - 1) / 2) *
          (∑ t, ∑ i, β t i * (u t i)^2))) := by
    convert hmain using 1
    congr 1
    ring
  apply hmain'.congr'
  filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ))]
    with n hqn
  have hqne : (q n : ℝ) ≠ 0 := by
    exact_mod_cast (show q n ≠ 0 by omega)
  rw [normalized_amplitude_general_value]
  dsimp [N, R, E]
  field_simp
  ring

end DegreeSix.GeneralTensor

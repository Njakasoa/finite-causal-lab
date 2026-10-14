import DegreeSix.GeneralTensorAmplitudeTestData
import DegreeSix.GeneralTensorScalarCubicRemainder
import Mathlib.Analysis.SpecialFunctions.Pow.Continuity

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

theorem amplitude_inverse_natural_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) :
    Tendsto (fun n => (q n : ℝ)⁻¹) l (𝓝 (0 : ℝ)) := by
  simpa only [Function.comp_def] using
    tendsto_inv_atTop_zero.comp (tendsto_natCast_atTop_atTop.comp hq)

theorem amplitude_test_step_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) :
    Tendsto (fun n => amplitudeTestStep (q n)) l (𝓝 (0 : ℝ)) := by
  simpa only [amplitudeTestStep, zero_pow (by decide : (2 : ℕ) ≠ 0)] using
    (amplitude_inverse_natural_limit q hq).pow 2

theorem amplitude_weighted_square_limit {ι : Type*} {l : Filter ι}
    {m T : ℕ} (y w : ι → Potential m T) (β u : Potential m T)
    (hβ : ∀ t i, Tendsto (fun n => (y n t i)^T) l (𝓝 (β t i)))
    (hw : ∀ t i, Tendsto (fun n => w n t i) l (𝓝 (u t i))) :
    Tendsto (fun n => ∑ t, ∑ i, (y n t i)^T * (w n t i)^2)
      l (𝓝 (∑ t, ∑ i, β t i * (u t i)^2)) := by
  exact tendsto_finsetSum Finset.univ (fun t _ =>
    tendsto_finsetSum Finset.univ (fun i _ => (hβ t i).mul ((hw t i).pow 2)))

theorem amplitude_mode_mass_limit {ι : Type*} {l : Filter ι} [NeBot l]
    {m T : ℕ} (q : ι → ℕ) (hq : Tendsto q l atTop)
    (y w : ι → Potential m T) (β u : Potential m T)
    (hy : ∀ᶠ n in l, y n ∈ unitDomain m T)
    (hβ : ∀ t i, Tendsto (fun n => (y n t i)^T) l (𝓝 (β t i)))
    (hw : ∀ t i, Tendsto (fun n => w n t i) l (𝓝 (u t i)))
    (t : Fin T) :
    Tendsto (fun n => amplitudeModeMassGeneral (q n) (y n) (w n) t)
      l (𝓝 (1 : ℝ)) := by
  have hβsum : ∑ i, β t i = (1 : ℝ) := by
    have hsum := tendsto_finsetSum Finset.univ (fun i _ => hβ t i)
    have he : (fun n => ∑ i, (y n t i)^T) =ᶠ[l] fun _ => (1 : ℝ) := by
      filter_upwards [hy] with n hn
      exact hn.2 t
    have hconst : Tendsto (fun _ : ι => (1 : ℝ)) l (𝓝 (1 : ℝ)) := tendsto_const_nhds
    exact tendsto_nhds_unique hsum ((tendsto_congr' he).mpr hconst)
  have hstep := amplitude_test_step_limit q hq
  have hmass : Tendsto (fun n => ∑ i, (y n t i)^T *
      (1 + amplitudeTestStep (q n) * w n t i)^T)
      l (𝓝 (∑ i, β t i * (1 + (0 : ℝ) * u t i)^T)) := by
    exact tendsto_finsetSum Finset.univ (fun i _ =>
      (hβ t i).mul ((tendsto_const_nhds.add (hstep.mul (hw t i))).pow T))
  simpa only [amplitudeModeMassGeneral, zero_mul, add_zero, one_pow, mul_one,
    hβsum] using hmass

theorem amplitude_mode_root_limit {ι : Type*} {l : Filter ι} [NeBot l]
    {m T : ℕ} (q : ι → ℕ) (hq : Tendsto q l atTop)
    (y w : ι → Potential m T) (β u : Potential m T)
    (hy : ∀ᶠ n in l, y n ∈ unitDomain m T)
    (hβ : ∀ t i, Tendsto (fun n => (y n t i)^T) l (𝓝 (β t i)))
    (hw : ∀ t i, Tendsto (fun n => w n t i) l (𝓝 (u t i)))
    (t : Fin T) :
    Tendsto (fun n => amplitudeModeRootGeneral (q n) (y n) (w n) t)
      l (𝓝 (1 : ℝ)) := by
  have hmass := amplitude_mode_mass_limit q hq y w β u hy hβ hw t
  simpa only [amplitudeModeRootGeneral, Real.one_rpow] using
    hmass.rpow_const (Or.inl (by norm_num : (1 : ℝ) ≠ 0))

theorem amplitude_test_normalizer_limit {ι : Type*} {l : Filter ι} [NeBot l]
    {m T : ℕ} (q : ι → ℕ) (hq : Tendsto q l atTop)
    (y w : ι → Potential m T) (β u : Potential m T)
    (hy : ∀ᶠ n in l, y n ∈ unitDomain m T)
    (hβ : ∀ t i, Tendsto (fun n => (y n t i)^T) l (𝓝 (β t i)))
    (hw : ∀ t i, Tendsto (fun n => w n t i) l (𝓝 (u t i))) :
    Tendsto (fun n => amplitudeTestNormalizerGeneral (q n) (y n) (w n))
      l (𝓝 (1 : ℝ)) := by
  have hprod := tendsto_finsetProd Finset.univ (fun t _ =>
    (amplitude_mode_root_limit q hq y w β u hy hβ hw t).inv₀ (by norm_num))
  simpa only [amplitudeTestNormalizerGeneral, inv_one, Finset.prod_const_one]
    using hprod

end DegreeSix.GeneralTensor

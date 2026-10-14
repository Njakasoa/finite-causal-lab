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

/-- The actual modewise normalized test eventually belongs to the full unit
domain, including zero coordinates of the reference. -/
theorem normalized_amplitude_test_mem {ι : Type*} {l : Filter ι} [NeBot l]
    {m T : ℕ} (hT : 0 < T)
    (q : ι → ℕ) (hq : Tendsto q l atTop)
    (y w : ι → Potential m T) (β u : Potential m T)
    (hy : ∀ᶠ n in l, y n ∈ unitDomain m T)
    (hβ : ∀ t i, Tendsto (fun n => (y n t i)^T) l (𝓝 (β t i)))
    (hw : ∀ t i, Tendsto (fun n => w n t i) l (𝓝 (u t i))) :
    ∀ᶠ n in l, normalizedAmplitudeTestGeneral (q n) (y n) (w n) ∈
      unitDomain m T := by
  have hstep := amplitude_test_step_limit q hq
  have hfactor : ∀ t i, ∀ᶠ n in l,
      0 < 1 + amplitudeTestStep (q n) * w n t i := by
    intro t i
    have hlim : Tendsto (fun n => 1 + amplitudeTestStep (q n) * w n t i)
        l (𝓝 (1 : ℝ)) := by
      simpa only [zero_mul, add_zero] using
        (tendsto_const_nhds.add (hstep.mul (hw t i)))
    exact (tendsto_order.mp hlim).1 0 (by norm_num)
  have hmass : ∀ t, ∀ᶠ n in l,
      0 < amplitudeModeMassGeneral (q n) (y n) (w n) t := by
    intro t
    exact (tendsto_order.mp
      (amplitude_mode_mass_limit q hq y w β u hy hβ hw t)).1 0 (by norm_num)
  filter_upwards [hy, Filter.eventually_all.mpr
      (fun t => Filter.eventually_all.mpr (hfactor t)),
      Filter.eventually_all.mpr hmass] with n hyn hfn hmn
  constructor
  · intro t i
    have hroot : 0 < amplitudeModeRootGeneral (q n) (y n) (w n) t :=
      Real.rpow_pos_of_pos (hmn t) _
    exact div_nonneg (mul_nonneg (hyn.1 t i) (hfn t i).le) hroot.le
  · intro t
    have hrootpow :
        (amplitudeModeRootGeneral (q n) (y n) (w n) t)^T =
          amplitudeModeMassGeneral (q n) (y n) (w n) t :=
      power_root hT (hmn t).le
    calc
      (∑ i, (normalizedAmplitudeTestGeneral (q n) (y n) (w n) t i)^T) =
          (∑ i, (rawAmplitudeTestGeneral (q n) (y n) (w n) t i)^T) /
            (amplitudeModeRootGeneral (q n) (y n) (w n) t)^T := by
              simp only [normalizedAmplitudeTestGeneral, div_pow, Finset.sum_div]
      _ = amplitudeModeMassGeneral (q n) (y n) (w n) t /
            amplitudeModeMassGeneral (q n) (y n) (w n) t := by
              rw [hrootpow, amplitude_mode_mass_eq_raw]
      _ = 1 := div_self (ne_of_gt (hmn t))

/-- Exact mode-mass expansion. Weighted centering removes the linear term. -/
theorem amplitude_mode_mass_expansion {m T : ℕ} (q : ℕ)
    (y w : Potential m T) (hy : y ∈ unitDomain m T)
    (hc : ∀ t, (∑ i, (y t i)^T * w t i) = 0) (t : Fin T) :
    amplitudeModeMassGeneral q y w t - 1 =
      ((T : ℝ) * ((T : ℝ) - 1) / 2) *
        (amplitudeTestStep q)^2 * (∑ i, (y t i)^T * (w t i)^2) +
      ∑ i, (y t i)^T *
        scalarCubicRemainder T (amplitudeTestStep q * w t i) := by
  have hterm (i : Fin m) :
      (1 + amplitudeTestStep q * w t i)^T =
        1 + (T : ℝ) * (amplitudeTestStep q * w t i) +
          ((T : ℝ) * ((T : ℝ) - 1) / 2) *
            (amplitudeTestStep q * w t i)^2 +
          scalarCubicRemainder T (amplitudeTestStep q * w t i) := by
    unfold scalarCubicRemainder
    ring
  have hlinear :
      (∑ i, (y t i)^T * ((T : ℝ) * (amplitudeTestStep q * w t i))) =
        (T : ℝ) * amplitudeTestStep q * (∑ i, (y t i)^T * w t i) := by
    rw [mul_assoc]
    simp only [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    ring
  have hquad :
      (∑ i, (y t i)^T *
        (((T : ℝ) * ((T : ℝ) - 1) / 2) *
          (amplitudeTestStep q * w t i)^2)) =
        ((T : ℝ) * ((T : ℝ) - 1) / 2) *
          (amplitudeTestStep q)^2 * (∑ i, (y t i)^T * (w t i)^2) := by
    rw [mul_assoc]
    simp only [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    ring
  unfold amplitudeModeMassGeneral
  simp_rw [hterm]
  simp only [mul_add, Finset.sum_add_distrib, mul_one]
  rw [hlinear, hquad, hy.2 t, hc t]
  ring

/-- The G035 cubic power bound kills the scaled remainder of one coordinate. -/
theorem amplitude_scaled_cubic_remainder_limit {ι : Type*} {l : Filter ι}
    (T : ℕ) (q : ι → ℕ) (hq : Tendsto q l atTop)
    (w : ι → ℝ) (u : ℝ) (hw : Tendsto w l (𝓝 u)) :
    Tendsto (fun n => (q n : ℝ)^4 *
      scalarCubicRemainder T (amplitudeTestStep (q n) * w n))
      l (𝓝 (0 : ℝ)) := by
  have hi := amplitude_inverse_natural_limit q hq
  have hd : Tendsto (fun n => amplitudeTestStep (q n) * w n)
      l (𝓝 (0 : ℝ)) := by
    simpa only [zero_mul] using (amplitude_test_step_limit q hq).mul hw
  have hsmall : ∀ᶠ n in l, |amplitudeTestStep (q n) * w n| ≤ 1 := by
    filter_upwards [(tendsto_order.mp hd.abs).2 1 (by norm_num)] with n hn
    exact hn.le
  have hb : Tendsto (fun n => (T : ℝ)^3 * (2 : ℝ)^T *
      ((q n : ℝ)⁻¹)^2 * |w n|^3) l (𝓝 (0 : ℝ)) := by
    have hb0 := (((hi.pow 2).mul (hw.abs.pow 3)).const_mul
      ((T : ℝ)^3 * (2 : ℝ)^T))
    convert hb0 using 1
    · funext n
      ring
    · norm_num
  apply tendsto_zero_iff_norm_tendsto_zero.mpr
  apply squeeze_zero' (Eventually.of_forall (fun _ => norm_nonneg _)) ?_ hb
  filter_upwards [hsmall, hq.eventually (eventually_ge_atTop (1 : ℕ))]
    with n hdn hqn
  have hqpos : (0 : ℝ) < q n := by
    exact_mod_cast (show 0 < q n by omega)
  have hqne : (q n : ℝ) ≠ 0 := ne_of_gt hqpos
  rw [Real.norm_eq_abs, abs_mul,
    abs_of_nonneg (pow_nonneg hqpos.le 4)]
  calc
    _ ≤ (q n : ℝ)^4 *
        ((T : ℝ)^3 * (2 : ℝ)^T *
          |amplitudeTestStep (q n) * w n|^3) :=
      mul_le_mul_of_nonneg_left
        (scalar_cubic_remainder_bound T _ hdn)
        (pow_nonneg hqpos.le 4)
    _ = (T : ℝ)^3 * (2 : ℝ)^T *
          ((q n : ℝ)⁻¹)^2 * |w n|^3 := by
      simp only [amplitudeTestStep, abs_mul, abs_pow,
        abs_of_nonneg hqpos.le, abs_inv]
      field_simp

theorem amplitude_mode_mass_scaled_limit {ι : Type*} {l : Filter ι} [NeBot l]
    {m T : ℕ} (q : ι → ℕ) (hq : Tendsto q l atTop)
    (y w : ι → Potential m T) (β u : Potential m T)
    (hy : ∀ᶠ n in l, y n ∈ unitDomain m T)
    (hc : ∀ᶠ n in l, ∀ t,
      (∑ i, (y n t i)^T * w n t i) = 0)
    (hβ : ∀ t i, Tendsto (fun n => (y n t i)^T) l (𝓝 (β t i)))
    (hw : ∀ t i, Tendsto (fun n => w n t i) l (𝓝 (u t i)))
    (t : Fin T) :
    Tendsto (fun n => (q n : ℝ)^4 *
      (amplitudeModeMassGeneral (q n) (y n) (w n) t - 1))
      l (𝓝 (((T : ℝ) * ((T : ℝ) - 1) / 2) *
        (∑ i, β t i * (u t i)^2))) := by
  have hσ : Tendsto (fun n => ∑ i, (y n t i)^T * (w n t i)^2)
      l (𝓝 (∑ i, β t i * (u t i)^2)) := by
    exact tendsto_finsetSum Finset.univ (fun i _ =>
      (hβ t i).mul ((hw t i).pow 2))
  have hρ : Tendsto (fun n => ∑ i, (y n t i)^T *
      ((q n : ℝ)^4 *
        scalarCubicRemainder T (amplitudeTestStep (q n) * w n t i)))
      l (𝓝 (0 : ℝ)) := by
    have h := tendsto_finsetSum Finset.univ (fun i _ =>
      (hβ t i).mul (amplitude_scaled_cubic_remainder_limit T q hq
        (fun n => w n t i) (u t i) (hw t i)))
    simpa only [mul_zero, Finset.sum_const_zero] using h
  have hmain := (hσ.const_mul ((T : ℝ) * ((T : ℝ) - 1) / 2)).add hρ
  have he : (fun n => (q n : ℝ)^4 *
      (amplitudeModeMassGeneral (q n) (y n) (w n) t - 1)) =ᶠ[l]
      (fun n => ((T : ℝ) * ((T : ℝ) - 1) / 2) *
          (∑ i, (y n t i)^T * (w n t i)^2) +
        ∑ i, (y n t i)^T * ((q n : ℝ)^4 *
          scalarCubicRemainder T (amplitudeTestStep (q n) * w n t i))) := by
    filter_upwards [hy, hc, hq.eventually (eventually_ge_atTop (1 : ℕ))]
      with n hyn hcn hqn
    have hqne : (q n : ℝ) ≠ 0 := by
      exact_mod_cast (show q n ≠ 0 by omega)
    have hscale : (q n : ℝ)^4 * (amplitudeTestStep (q n))^2 = 1 := by
      dsimp [amplitudeTestStep]
      field_simp
    rw [amplitude_mode_mass_expansion (q n) (y n) (w n) hyn hcn t]
    rw [mul_add]
    congr 1
    · calc
        (q n : ℝ)^4 *
            (((T : ℝ) * ((T : ℝ) - 1) / 2) *
              (amplitudeTestStep (q n))^2 *
              (∑ i, (y n t i)^T * (w n t i)^2)) =
            ((q n : ℝ)^4 * (amplitudeTestStep (q n))^2) *
              (((T : ℝ) * ((T : ℝ) - 1) / 2) *
                (∑ i, (y n t i)^T * (w n t i)^2)) := by ring
        _ = _ := by rw [hscale, one_mul]
    · rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro i _
      ring
  exact (tendsto_congr' he).mpr (by simpa only [add_zero] using hmain)

/-- A positive genuine T-th root inherits a scaled mass correction through
the finite geometric identity, without a Taylor premise. -/
theorem amplitude_root_scaled_limit {ι : Type*} {l : Filter ι}
    (T : ℕ) (hT : 0 < T) (M k : ι → ℝ) (D : ℝ)
    (hM : Tendsto M l (𝓝 (1 : ℝ)))
    (hD : Tendsto (fun n => k n * (M n - 1)) l (𝓝 D)) :
    Tendsto (fun n => k n * ((M n)^((T : ℝ)⁻¹) - 1))
      l (𝓝 (D / (T : ℝ))) := by
  let N : ι → ℝ := fun n => (M n)^((T : ℝ)⁻¹)
  let S : ι → ℝ := fun n => scalarGeometricSum T (N n)
  have hN : Tendsto N l (𝓝 (1 : ℝ)) := by
    simpa only [N, Real.one_rpow] using
      hM.rpow_const (Or.inl (by norm_num : (1 : ℝ) ≠ 0))
  have hS : Tendsto S l (𝓝 (T : ℝ)) := by
    have hs := tendsto_finsetSum (Finset.range T) (fun j _ => hN.pow j)
    simpa only [S, scalarGeometricSum, one_pow, Finset.sum_const,
      Finset.card_range, nsmul_eq_mul, mul_one] using hs
  have hTpos : (0 : ℝ) < T := by exact_mod_cast hT
  have he : (fun n => k n * (N n - 1)) =ᶠ[l]
      (fun n => (k n * (M n - 1)) / S n) := by
    filter_upwards [(tendsto_order.mp hM).1 0 (by norm_num),
      (tendsto_order.mp hS).1 0 hTpos] with n hMn hSn
    have hpow : (N n)^T = M n := power_root hT hMn.le
    have hgeom : (N n - 1) * S n = M n - 1 := by
      simpa only [S, hpow] using scalar_geometric_sum_identity T (N n)
    apply (eq_div_iff (ne_of_gt hSn)).mpr
    calc
      (k n * (N n - 1)) * S n = k n * ((N n - 1) * S n) := by ring
      _ = k n * (M n - 1) := by rw [hgeom]
  have hquot := hD.div hS (ne_of_gt hTpos)
  exact (tendsto_congr' he).mpr hquot

theorem amplitude_inverse_root_scaled_limit {ι : Type*} {l : Filter ι}
    (T : ℕ) (hT : 0 < T) (M k : ι → ℝ) (D : ℝ)
    (hM : Tendsto M l (𝓝 (1 : ℝ)))
    (hD : Tendsto (fun n => k n * (M n - 1)) l (𝓝 D)) :
    Tendsto (fun n => k n * (((M n)^((T : ℝ)⁻¹))⁻¹ - 1))
      l (𝓝 (-D / (T : ℝ))) := by
  let N : ι → ℝ := fun n => (M n)^((T : ℝ)⁻¹)
  have hN : Tendsto N l (𝓝 (1 : ℝ)) := by
    simpa only [N, Real.one_rpow] using
      hM.rpow_const (Or.inl (by norm_num : (1 : ℝ) ≠ 0))
  have hroot := amplitude_root_scaled_limit T hT M k D hM hD
  have he : (fun n => k n * ((N n)⁻¹ - 1)) =ᶠ[l]
      (fun n => -(k n * (N n - 1)) * (N n)⁻¹) := by
    filter_upwards [(tendsto_order.mp hN).1 0 (by norm_num)] with n hNn
    have hNne : N n ≠ 0 := ne_of_gt hNn
    field_simp
    ring
  have hlim := hroot.neg.mul (hN.inv₀ (by norm_num : (1 : ℝ) ≠ 0))
  exact (tendsto_congr' he).mpr (by simpa only [N, neg_div, inv_one, mul_one] using hlim)

/-- The first correction of a finite product is the sum of its factor
corrections, provided each factor tends to one. -/
theorem amplitude_finite_product_scaled_limit {ι α : Type*} {l : Filter ι}
    (s : Finset α) (f : α → ι → ℝ) (k : ι → ℝ) (d : α → ℝ)
    (hf : ∀ a, Tendsto (f a) l (𝓝 (1 : ℝ)))
    (hd : ∀ a, Tendsto (fun n => k n * (f a n - 1)) l (𝓝 (d a))) :
    Tendsto (fun n => k n * (s.prod (fun a => f a n) - 1))
      l (𝓝 (s.sum d)) := by
  classical
  induction s using Finset.induction_on with
  | empty =>
      simpa using (tendsto_const_nhds :
        Tendsto (fun _ : ι => (0 : ℝ)) l (𝓝 (0 : ℝ)))
  | @insert a s ha ih =>
      have hp : Tendsto (fun n => s.prod (fun t => f t n)) l (𝓝 (1 : ℝ)) := by
        have h := tendsto_finsetProd s (fun t _ => hf t)
        simpa only [Finset.prod_const_one] using h
      have hs := ((hd a).mul hp).add ih
      have hs' : Tendsto (fun n =>
          (k n * (f a n - 1)) * s.prod (fun t => f t n) +
            k n * (s.prod (fun t => f t n) - 1))
          l (𝓝 (d a + s.sum d)) := by
        simpa only [mul_one] using hs
      convert hs' using 1
      · funext n
        rw [Finset.prod_insert ha]
        ring
      · rw [Finset.sum_insert ha]

/-- The second-order correction of the actual product of inverse mode roots.
It is derived from the exact weighted centering and the G035 cubic bound. -/
theorem amplitude_test_normalizer_scaled_limit {ι : Type*} {l : Filter ι} [NeBot l]
    {m T : ℕ} (hT : 2 ≤ T)
    (q : ι → ℕ) (hq : Tendsto q l atTop)
    (y w : ι → Potential m T) (β u : Potential m T)
    (hy : ∀ᶠ n in l, y n ∈ unitDomain m T)
    (hc : ∀ᶠ n in l, ∀ t,
      (∑ i, (y n t i)^T * w n t i) = 0)
    (hβ : ∀ t i, Tendsto (fun n => (y n t i)^T) l (𝓝 (β t i)))
    (hw : ∀ t i, Tendsto (fun n => w n t i) l (𝓝 (u t i))) :
    Tendsto (fun n => (q n : ℝ)^4 *
      (amplitudeTestNormalizerGeneral (q n) (y n) (w n) - 1))
      l (𝓝 (-(((T : ℝ) - 1) / 2) *
        (∑ t, ∑ i, β t i * (u t i)^2))) := by
  have hTpos : 0 < T := by omega
  have hTne : (T : ℝ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hTpos)
  let M : Fin T → ι → ℝ := fun t n =>
    amplitudeModeMassGeneral (q n) (y n) (w n) t
  let f : Fin T → ι → ℝ := fun t n =>
    (amplitudeModeRootGeneral (q n) (y n) (w n) t)⁻¹
  let d : Fin T → ℝ := fun t =>
    -(((T : ℝ) - 1) / 2) * (∑ i, β t i * (u t i)^2)
  have hf : ∀ t, Tendsto (f t) l (𝓝 (1 : ℝ)) := by
    intro t
    simpa only [f, inv_one] using
      (amplitude_mode_root_limit q hq y w β u hy hβ hw t).inv₀
        (by norm_num : (1 : ℝ) ≠ 0)
  have hd : ∀ t, Tendsto (fun n => (q n : ℝ)^4 * (f t n - 1))
      l (𝓝 (d t)) := by
    intro t
    have h := amplitude_inverse_root_scaled_limit T hTpos (M t)
      (fun n => (q n : ℝ)^4)
      (((T : ℝ) * ((T : ℝ) - 1) / 2) *
        (∑ i, β t i * (u t i)^2))
      (amplitude_mode_mass_limit q hq y w β u hy hβ hw t)
      (amplitude_mode_mass_scaled_limit q hq y w β u hy hc hβ hw t)
    convert h using 1
    · rfl
    · dsimp [d]
      field_simp
      ring
  have hprod := amplitude_finite_product_scaled_limit Finset.univ f
    (fun n => (q n : ℝ)^4) d hf hd
  convert hprod using 1
  · rfl
  · dsimp [d]
    simp only [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro t _
    ring

end DegreeSix.GeneralTensor

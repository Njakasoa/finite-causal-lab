import DegreeSix.GeneralTensorAmplitudeNormalizedLimit
import DegreeSix.GeneralTensorLayerDegreeBound
import DegreeSix.GeneralTensorGHIntegerSecondOrderBound

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter
open DegreeSix.GeneralPopulation.IG

def ghAmplitudeRoot {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (q : ℕ) : ℝ := finiteGHPositiveRoot hm hT hr hrm q

def ghAmplitudePotential {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (high : Fin T → Fin m → Bool) (q : ℕ) : Potential m T :=
  rowScalarPotential high (ghAmplitudeRoot hm hT hr hrm q)

theorem gh_amplitude_root_limit {ι : Type*} {l : Filter ι}
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (q : ι → ℕ) (hq : Tendsto q l atTop) :
    Tendsto (fun n => ghAmplitudeRoot hm hT hr hrm (q n)) l (𝓝 (1 : ℝ)) := by
  apply finite_gh_root_tends_to_one hm hT hr hrm q hq
  filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ))]
    with n hqn
  exact finite_gh_positive_root_spec hm hT hr hrm hqn

theorem gh_amplitude_denominator_limit {ι : Type*} {l : Filter ι}
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (q : ι → ℕ) (hq : Tendsto q l atTop) :
    Tendsto (fun n => ((m-r : ℕ) : ℝ) + (r : ℝ) *
      (ghAmplitudeRoot hm hT hr hrm (q n))^T) l (𝓝 (m : ℝ)) := by
  have hz := gh_amplitude_root_limit hm hT hr hrm q hq
  have hmr : ((m-r : ℕ) : ℝ)+(r : ℝ)=(m : ℝ) := by
    exact_mod_cast Nat.sub_add_cancel hrm.le
  have h : Tendsto (fun n => ((m-r : ℕ) : ℝ) + (r : ℝ) *
      (ghAmplitudeRoot hm hT hr hrm (q n))^T) l
      (𝓝 (((m-r : ℕ) : ℝ) + (r : ℝ) * 1^T)) :=
    tendsto_const_nhds.add (tendsto_const_nhds.mul (hz.pow T))
  simpa only [one_pow, mul_one, hmr] using h

theorem gh_amplitude_coordinate_power_limit {ι : Type*} {l : Filter ι}
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (q : ι → ℕ) (hq : Tendsto q l atTop) (t : Fin T) (i : Fin m) :
    Tendsto (fun n => (ghAmplitudePotential hm hT hr hrm high (q n) t i)^T)
      l (𝓝 (1/(m : ℝ))) := by
  have hz := gh_amplitude_root_limit hm hT hr hrm q hq
  have hden := gh_amplitude_denominator_limit hm hT hr hrm q hq
  have hmne : (m : ℝ) ≠ 0 := by exact_mod_cast (show m ≠ 0 by omega)
  have hnum : Tendsto (fun n =>
      if high t i = true then (ghAmplitudeRoot hm hT hr hrm (q n))^T else 1)
      l (𝓝 (1 : ℝ)) := by
    split_ifs
    · simpa using hz.pow T
    · exact tendsto_const_nhds
  have hratio := hnum.div hden hmne
  have heq : (fun n => (ghAmplitudePotential hm hT hr hrm high (q n) t i)^T) =ᶠ[l]
      (fun n => (if high t i = true then
        (ghAmplitudeRoot hm hT hr hrm (q n))^T else 1) /
        (((m-r : ℕ) : ℝ)+(r : ℝ)*
          (ghAmplitudeRoot hm hT hr hrm (q n))^T)) := by
    filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ))]
      with n hqn
    have hzpos : 0 < ghAmplitudeRoot hm hT hr hrm (q n) := by
      have hs := finite_gh_positive_root_spec hm hT hr hrm hqn
      dsimp [ghAmplitudeRoot]
      linarith [hs.1]
    exact row_scalar_potential_pow (show 0 < m by omega)
      (show 0 < T by omega) hrm.le high hh hzpos t i
  exact hratio.congr' heq.symm

theorem gh_amplitude_product_limit {ι : Type*} {l : Filter ι}
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (q : ι → ℕ) (hq : Tendsto q l atTop) (e : Cell m T) :
    Tendsto (fun n => ∏ t, ghAmplitudePotential hm hT hr hrm high (q n) t (e t))
      l (𝓝 (1/(m : ℝ))) := by
  have hz := gh_amplitude_root_limit hm hT hr hrm q hq
  have hden := gh_amplitude_denominator_limit hm hT hr hrm q hq
  have hmne : (m : ℝ) ≠ 0 := by exact_mod_cast (show m ≠ 0 by omega)
  have hratio := (hz.pow (rowHighCount high e)).div hden hmne
  have heq : (fun n => ∏ t, ghAmplitudePotential hm hT hr hrm high (q n) t (e t)) =ᶠ[l]
      (fun n => (ghAmplitudeRoot hm hT hr hrm (q n))^(rowHighCount high e) /
        (((m-r : ℕ) : ℝ)+(r : ℝ)*
          (ghAmplitudeRoot hm hT hr hrm (q n))^T)) := by
    filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ))]
      with n hqn
    have hzpos : 0 < ghAmplitudeRoot hm hT hr hrm (q n) := by
      have hs := finite_gh_positive_root_spec hm hT hr hrm hqn
      dsimp [ghAmplitudeRoot]
      linarith [hs.1]
    exact row_scalar_product (show 0 < m by omega)
      (show 0 < T by omega) hrm.le high hh hzpos e
  simpa only [one_pow] using hratio.congr' heq.symm

/-- Balanced natural margins give the prescribed high-group incidence in
each independently oriented mode. -/
theorem gh_amplitude_high_group_mass {m T r q : ℕ}
    (A : IntegerTensor m T) (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (hmargin : ∀ t i, naturalMargin A t i =
      if high t i = true then q+1 else q) (t : Fin T) :
    (∑ i, if high t i = true then margin (integerToReal A) t i else 0) =
      (finiteGHH r q : ℝ) := by
  have hcount : (Finset.univ.filter (fun i : Fin m => high t i = true)).card = r :=
    hh t
  calc
    _ = ∑ i ∈ Finset.univ.filter (fun i : Fin m => high t i = true),
        ((q : ℝ)+1) := by
          rw [← Finset.sum_filter]
          apply Finset.sum_congr rfl
          intro i hi
          have hit : high t i = true := (Finset.mem_filter.mp hi).2
          simp [integer_to_real_margin, hmargin t i, hit]
    _ = (r : ℝ)*((q : ℝ)+1) := by
      simp only [Finset.sum_const, hcount, nsmul_eq_mul]
    _ = (finiteGHH r q : ℝ) := by simp [finiteGHH]

/-- The true GH layer masses follow from the natural total mass, balanced
margins, and adjacent-layer support; they are not extra hypotheses. -/
theorem gh_amplitude_layer_masses {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (_hr : 0 < r) (_hrm : r < m)
    (hq : 1 ≤ q) (A : IntegerTensor m T)
    (hA : A ∈ integerDomain m T q r)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (hmargin : ∀ t i, naturalMargin A t i =
      if high t i = true then q+1 else q)
    (hsupport : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q+1 → A e = 0) :
    rowLayerMass (integerToReal A) high (finiteGHK m T r q) =
      (finiteGHA m T r q : ℝ) ∧
    rowLayerMass (integerToReal A) high (finiteGHK m T r q+1) =
      (finiteGHB m T r q : ℝ) := by
  have hmass : mass (integerToReal A) = ((m*q+r : ℕ) : ℝ) := by
    rw [integer_to_real_mass]
    exact_mod_cast hA
  have hsreal : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q+1 → integerToReal A e = 0 := by
    intro e he he1
    simp [integerToReal, hsupport e he he1]
  exact finite_gh_row_layer_masses_of_support (show 0 < m by omega)
    (show 0 < T by omega) (show 0 < q by omega)
    (integerToReal A) high hsreal hmass
    (gh_amplitude_high_group_mass A high hh hmargin)

/-- Every balanced two-layer tensor has exactly the GH scalar reference
value at the constructed root. -/
theorem gh_amplitude_evaluate_exact {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 1 ≤ q) (A : IntegerTensor m T)
    (hA : A ∈ integerDomain m T q r)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (hmargin : ∀ t i, naturalMargin A t i =
      if high t i = true then q+1 else q)
    (hsupport : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q+1 → A e = 0) :
    evaluate (integerToReal A)
      (ghAmplitudePotential hm hT hr hrm high q) =
      relaxedMinimum m T q r := by
  obtain ⟨ha, hb⟩ := gh_amplitude_layer_masses hm hT hr hrm hq A hA
    high hh hmargin hsupport
  have hsreal : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q+1 → integerToReal A e = 0 := by
    intro e he he1
    simp [integerToReal, hsupport e he he1]
  have hs := finite_gh_positive_root_spec hm hT hr hrm hq
  have hz : 0 < ghAmplitudeRoot hm hT hr hrm q := by
    dsimp [ghAmplitudeRoot]
    linarith [hs.1]
  rw [ghAmplitudePotential, evaluate_row_scalar (show 0 < m by omega)
    (show 0 < T by omega) hrm.le _ high hh hz,
    row_two_layer_numerator _ high (finiteGHK m T r q) hsreal, ha, hb]
  exact hs.2.2

/-- The amplitude residual is exactly the upper-layer degree deviation,
with its GH sign converted to the centered lower-layer deviation. -/
theorem gh_amplitude_residual_exact {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 1 ≤ q) (A : IntegerTensor m T)
    (hA : A ∈ integerDomain m T q r)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (hmargin : ∀ t i, naturalMargin A t i =
      if high t i = true then q+1 else q)
    (hsupport : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q+1 → A e = 0)
    (t : Fin T) (i : Fin m) :
    amplitudeResidualGeneral (integerToReal A)
      (ghAmplitudePotential hm hT hr hrm high q)
      (evaluate (integerToReal A)
        (ghAmplitudePotential hm hT hr hrm high q)) t i =
    -(ghAmplitudeRoot hm hT hr hrm q)^(finiteGHK m T r q) *
      (ghAmplitudeRoot hm hT hr hrm q - 1) *
      centeredLayerDeviation r q A high t i /
      (((m-r : ℕ) : ℝ) + (r : ℝ)*
        (ghAmplitudeRoot hm hT hr hrm q)^T) := by
  let z := ghAmplitudeRoot hm hT hr hrm q
  let y := ghAmplitudePotential hm hT hr hrm high q
  have hs := finite_gh_positive_root_spec hm hT hr hrm hq
  have hz : 1 < z := hs.1
  have hsreal : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q+1 → integerToReal A e = 0 := by
    intro e he he1
    simp [integerToReal, hsupport e he he1]
  have hmreal : ∀ t i, margin (integerToReal A) t i =
      if high t i = true then (q : ℝ)+1 else (q : ℝ) := by
    intro s j
    rw [integer_to_real_margin, hmargin s j]
    split_ifs <;> push_cast <;> rfl
  have heval : evaluate (integerToReal A) y = finiteGHScalar m T r q z := by
    rw [show y = ghAmplitudePotential hm hT hr hrm high q from rfl,
      gh_amplitude_evaluate_exact hm hT hr hrm hq A hA high hh hmargin hsupport]
    exact hs.2.2.symm
  have htangent := row_layer_tangent_residual_identity hm hT hq hr hrm
    (integerToReal A) high hh hsreal hmreal hz hs.2.1 heval t i
  have hupper := gh_upper_layer_deviation_eq_neg
    (show 0 < m by omega) (show 0 < T by omega)
    (show 0 < q by omega) hr hrm A high hsupport hmargin t i
  have hpow : (y t i)^T = y t i * (y t i)^(T-1) := by
    rw [← pow_succ', Nat.sub_add_cancel (show 1 ≤ T by omega)]
  have hres : amplitudeResidualGeneral (integerToReal A) y
      (evaluate (integerToReal A) y) t i =
      y t i * (modeSlope (integerToReal A) y t i -
        evaluate (integerToReal A) y * (y t i)^(T-1)) := by
    unfold amplitudeResidualGeneral
    rw [weighted_margin_eq_mul_modeSlope, hpow]
    ring
  change rowLayerMargin (integerToReal A) high (finiteGHK m T r q+1) t i -
      ghUpperLayerDegree m T r q high t i =
      -centeredLayerDeviation r q A high t i at hupper
  have hgh : finiteGHUpperDegree m T r q (high t i) =
      ghUpperLayerDegree m T r q high t i := rfl
  calc
    _ = y t i * (modeSlope (integerToReal A) y t i -
        evaluate (integerToReal A) y * (y t i)^(T-1)) := hres
    _ = z^(finiteGHK m T r q) * (z-1) *
        (rowLayerMargin (integerToReal A) high (finiteGHK m T r q+1) t i -
          finiteGHUpperDegree m T r q (high t i)) /
        (((m-r : ℕ) : ℝ)+(r : ℝ)*z^T) := by
          simpa only [y, ghAmplitudePotential, z] using htangent
    _ = _ := by
      rw [hgh, hupper]
      dsimp [z]
      ring

theorem gh_amplitude_potential_mem {ι : Type*} {l : Filter ι}
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (high : Fin T → Fin m → Bool)
    (q : ι → ℕ) (hq : Tendsto q l atTop) :
    ∀ᶠ n in l, ghAmplitudePotential hm hT hr hrm high (q n) ∈
      unitDomain m T := by
  filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ))]
    with n hqn
  have hs := finite_gh_positive_root_spec hm hT hr hrm hqn
  exact row_scalar_mem (show 0 < m by omega) (show 0 < T by omega)
    high (by dsimp [ghAmplitudeRoot]; linarith [hs.1])

/-- Cellwise natural tensor convergence transfers through the exact GH
product, even when the limiting tensor has zero cells. -/
theorem gh_amplitude_weighted_limit {ι : Type*} {l : Filter ι}
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (q : ι → ℕ) (hq : Tendsto q l atTop)
    (A : ι → IntegerTensor m T) (B : RealTensor m T)
    (hcell : ∀ e, Tendsto (fun n => (A n e : ℝ)/(q n : ℝ)) l (𝓝 (B e)))
    (e : Cell m T) :
    Tendsto (fun n => weightedTensor (integerToReal (A n))
      (ghAmplitudePotential hm hT hr hrm high (q n)) e/(q n : ℝ))
      l (𝓝 (B e/(m : ℝ))) := by
  have hp := gh_amplitude_product_limit hm hT hr hrm high hh q hq e
  have h := (hcell e).mul hp
  convert h using 1
  · funext n
    unfold weightedTensor integerToReal
    ring_nf
  · ring_nf

/-- The exact scalar GH value, together with its elementary margin bounds,
shows that the evaluation divided by q tends to one. -/
theorem gh_amplitude_value_limit {ι : Type*} {l : Filter ι}
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (q : ι → ℕ) (hq : Tendsto q l atTop)
    (A : ι → IntegerTensor m T)
    (hstructure : ∀ᶠ n in l,
      A n ∈ integerDomain m T (q n) r ∧
      (∀ t i, naturalMargin (A n) t i =
        if high t i = true then q n+1 else q n) ∧
      (∀ e, rowHighCount high e ≠ finiteGHK m T r (q n) →
        rowHighCount high e ≠ finiteGHK m T r (q n)+1 → A n e=0)) :
    Tendsto (fun n => evaluate (integerToReal (A n))
      (ghAmplitudePotential hm hT hr hrm high (q n))/(q n : ℝ))
      l (𝓝 (1 : ℝ)) := by
  have hqreal : Tendsto (fun n => (q n : ℝ)) l atTop :=
    tendsto_natCast_atTop_atTop.comp hq
  have hinv : Tendsto (fun n => ((q n : ℝ)⁻¹)) l (𝓝 (0 : ℝ)) := by
    simpa only [Function.comp_def] using
      (tendsto_inv_atTop_zero.comp hqreal :
        Tendsto ((fun x : ℝ => x⁻¹) ∘ fun n => (q n : ℝ)) l (𝓝 (0 : ℝ)))
  have hupper : Tendsto (fun n => 1+(q n : ℝ)⁻¹) l (𝓝 (1 : ℝ)) := by
    simpa only [add_zero] using tendsto_const_nhds.add hinv
  have hrelaxed : Tendsto (fun n => relaxedMinimum m T (q n) r/(q n : ℝ))
      l (𝓝 (1 : ℝ)) := by
    apply tendsto_const_nhds.squeeze' hupper
    · filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ))]
        with n hqn
      have hb := finite_gh_relaxed_minimum_between_margins hm hT hqn hr hrm
      have hqpos : (0 : ℝ) < (q n : ℝ) := by exact_mod_cast (show 0 < q n by omega)
      exact (le_div_iff₀ hqpos).2 (by nlinarith [hb.1])
    · filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ))]
        with n hqn
      have hb := finite_gh_relaxed_minimum_between_margins hm hT hqn hr hrm
      have hqpos : (0 : ℝ) < (q n : ℝ) := by exact_mod_cast (show 0 < q n by omega)
      apply (div_le_iff₀ hqpos).2
      field_simp [ne_of_gt hqpos]
      linarith [hb.2]
  apply hrelaxed.congr'
  filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ)), hstructure]
    with n hqn hs
  rw [gh_amplitude_evaluate_exact hm hT hr hrm hqn
    (A n) hs.1 high hh hs.2.1 hs.2.2]

/-- The exact tangent identity turns convergence of centered layer degrees
into the GH amplitude residual limit, with no residual limit assumption. -/
theorem gh_amplitude_residual_limit {ι : Type*} {l : Filter ι}
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (q : ι → ℕ) (hq : Tendsto q l atTop)
    (A : ι → IntegerTensor m T)
    (hstructure : ∀ᶠ n in l,
      A n ∈ integerDomain m T (q n) r ∧
      (∀ t i, naturalMargin (A n) t i =
        if high t i = true then q n+1 else q n) ∧
      (∀ e, rowHighCount high e ≠ finiteGHK m T r (q n) →
        rowHighCount high e ≠ finiteGHK m T r (q n)+1 → A n e=0))
    (δ : Potential m T)
    (hprofile : ∀ t i, Tendsto
      (fun n => centeredLayerDeviation r (q n) (A n) high t i)
      l (𝓝 (δ t i)))
    (t : Fin T) (i : Fin m) :
    Tendsto (fun n => (q n : ℝ) *
      amplitudeResidualGeneral (integerToReal (A n))
        (ghAmplitudePotential hm hT hr hrm high (q n))
        (evaluate (integerToReal (A n))
          (ghAmplitudePotential hm hT hr hrm high (q n))) t i)
      l (𝓝 (-(scalarRootSlope m T r) * δ t i/(m : ℝ))) := by
  have hz := gh_amplitude_root_limit hm hT hr hrm q hq
  have hden := gh_amplitude_denominator_limit hm hT hr hrm q hq
  have hmne : (m : ℝ) ≠ 0 := by exact_mod_cast (show m ≠ 0 by omega)
  have hpow : Tendsto (fun n =>
      (ghAmplitudeRoot hm hT hr hrm (q n))^(finiteGHK m T r (q n)))
      l (𝓝 (1 : ℝ)) := by
    have hp : Tendsto (fun n =>
        (ghAmplitudeRoot hm hT hr hrm (q n))^(layerIndex m T r))
        l (𝓝 (1 : ℝ)) := by simpa using hz.pow (layerIndex m T r)
    have heq : (fun n =>
        (ghAmplitudeRoot hm hT hr hrm (q n))^(finiteGHK m T r (q n))) =ᶠ[l]
        (fun n => (ghAmplitudeRoot hm hT hr hrm (q n))^(layerIndex m T r)) := by
      filter_upwards [hq.eventually (eventually_ge_atTop (2*m*T : ℕ))]
        with n hqn
      rw [finite_gh_index_stabilizes hm hT hr hrm hqn]
    exact hp.congr' heq.symm
  have hfactor : Tendsto (fun n =>
      (ghAmplitudeRoot hm hT hr hrm (q n))^(finiteGHK m T r (q n)) /
        (((m-r : ℕ) : ℝ)+(r : ℝ)*
          (ghAmplitudeRoot hm hT hr hrm (q n))^T))
      l (𝓝 (1/(m : ℝ))) := by
    convert hpow.div hden hmne using 1
    · funext n
      rfl
  have hslope := finite_gh_positive_root_slope_limit hm hT hr hrm q hq
  have hmain : Tendsto (fun n =>
      -(((q n : ℝ) * (ghAmplitudeRoot hm hT hr hrm (q n)-1)) *
        ((ghAmplitudeRoot hm hT hr hrm (q n))^(finiteGHK m T r (q n)) /
          (((m-r : ℕ) : ℝ)+(r : ℝ)*
            (ghAmplitudeRoot hm hT hr hrm (q n))^T)) *
        centeredLayerDeviation r (q n) (A n) high t i))
      l (𝓝 (-(scalarRootSlope m T r) * δ t i/(m : ℝ))) := by
    convert ((hslope.mul hfactor).mul (hprofile t i)).neg using 1
    · funext n
      dsimp [ghAmplitudeRoot]
      ring_nf
  apply hmain.congr'
  filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ)), hstructure]
    with n hqn hs
  rw [gh_amplitude_residual_exact hm hT hr hrm hqn
    (A n) hs.1 high hh hs.2.1 hs.2.2 t i]
  ring

end DegreeSix.GeneralTensor

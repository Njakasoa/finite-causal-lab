import DegreeSix.GeneralTensorAmplitudeNormalization
import DegreeSix.GeneralTensorIGRecovery

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter
open DegreeSix.GeneralPopulation.IG

theorem gh_limit_tensor_nonneg {ι : Type*} {l : Filter ι} [NeBot l]
    {m T : ℕ} (q : ι → ℕ) (A : ι → IntegerTensor m T) (B : RealTensor m T)
    (hB : ∀ e, Tendsto (fun n => (A n e : ℝ)/(q n : ℝ)) l (𝓝 (B e))) :
    ∀ e, 0 ≤ B e := by
  intro e
  exact ge_of_tendsto (hB e) (Filter.Eventually.of_forall
    (fun n => div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)))

theorem gh_limit_tensor_margin_ratio {ι : Type*} {l : Filter ι}
    {m T : ℕ} (q : ι → ℕ) (A : ι → IntegerTensor m T) (B : RealTensor m T)
    (hB : ∀ e, Tendsto (fun n => (A n e : ℝ)/(q n : ℝ)) l (𝓝 (B e)))
    (t : Fin T) (i : Fin m) :
    Tendsto (fun n => (naturalMargin (A n) t i : ℝ)/(q n : ℝ)) l
      (𝓝 (margin B t i)) := by
  have hf (e : Cell m T) : Tendsto
      (fun n => if e t = i then (A n e : ℝ)/(q n : ℝ) else 0) l
      (𝓝 (if e t = i then B e else 0)) := by
    by_cases he : e t = i
    · simpa only [he, ite_true] using hB e
    · simpa only [he, ite_false] using
        (tendsto_const_nhds : Tendsto (fun _ : ι => (0 : ℝ)) l (𝓝 (0 : ℝ)))
  have h := tendsto_finsetSum (Finset.univ : Finset (Cell m T)) (fun e _ => hf e)
  simpa only [margin, naturalMargin, Nat.cast_sum, Nat.cast_ite, Nat.cast_zero,
    Finset.sum_div, ite_div, zero_div] using h

theorem gh_limit_tensor_unit_margins {ι : Type*} {l : Filter ι} [NeBot l]
    {m T : ℕ} (q : ι → ℕ) (hq : Tendsto q l atTop)
    (A : ι → IntegerTensor m T) (B : RealTensor m T)
    (high : Fin T → Fin m → Bool)
    (hmargin : ∀ᶠ n in l, ∀ t i, naturalMargin (A n) t i =
      if high t i = true then q n+1 else q n)
    (hB : ∀ e, Tendsto (fun n => (A n e : ℝ)/(q n : ℝ)) l (𝓝 (B e))) :
    ∀ t i, margin B t i = 1 := by
  intro t i
  have hlim := gh_limit_tensor_margin_ratio q A B hB t i
  have hi := amplitude_inverse_natural_limit q hq
  have hone : Tendsto (fun n => (naturalMargin (A n) t i : ℝ)/(q n : ℝ))
      l (𝓝 (1 : ℝ)) := by
    by_cases hh : high t i = true
    · have he : (fun n => (naturalMargin (A n) t i : ℝ)/(q n : ℝ)) =ᶠ[l]
          fun n => 1+(q n : ℝ)⁻¹ := by
        filter_upwards [hmargin, hq.eventually (eventually_ge_atTop (1 : ℕ))]
          with n hm hqn
        simp only [hm t i, hh, ite_true, Nat.cast_add, Nat.cast_one]
        have hqne : (q n : ℝ) ≠ 0 := by exact_mod_cast (show q n ≠ 0 by omega)
        field_simp
      apply (tendsto_congr' he).mpr
      simpa only [add_zero] using tendsto_const_nhds.add hi
    · have he : (fun n => (naturalMargin (A n) t i : ℝ)/(q n : ℝ)) =ᶠ[l]
          fun _ => (1 : ℝ) := by
        filter_upwards [hmargin, hq.eventually (eventually_ge_atTop (1 : ℕ))]
          with n hm hqn
        simp only [hm t i, hh, ite_false]
        apply div_self
        exact_mod_cast (show q n ≠ 0 by omega)
      exact (tendsto_congr' he).mpr tendsto_const_nhds
  exact tendsto_nhds_unique hlim hone

/-- Central support is a closed cellwise constraint; zero cells of B are
allowed on either layer, including the zero-remainder case. -/
theorem gh_limit_tensor_central_support {ι : Type*} {l : Filter ι} [NeBot l]
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (q : ι → ℕ) (hq : Tendsto q l atTop)
    (A : ι → IntegerTensor m T) (B : RealTensor m T)
    (high : Fin T → Fin m → Bool)
    (hsupport : ∀ᶠ n in l, ∀ e, rowHighCount high e ≠ finiteGHK m T r (q n) →
      rowHighCount high e ≠ finiteGHK m T r (q n)+1 → A n e = 0)
    (hB : ∀ e, Tendsto (fun n => (A n e : ℝ)/(q n : ℝ)) l (𝓝 (B e))) :
    ∀ e, rowHighCount high e ≠ layerIndex m T r →
      rowHighCount high e ≠ layerIndex m T r+1 → B e = 0 := by
  intro e he he1
  have hz : (fun n => (A n e : ℝ)/(q n : ℝ)) =ᶠ[l] fun _ => (0 : ℝ) := by
    filter_upwards [hsupport, hq.eventually (eventually_ge_atTop (2*m*T))]
      with n hn hqn
    have hk := finite_gh_index_stabilizes hm hT hr hrm hqn
    rw [hn e (by simpa only [hk] using he) (by simpa only [hk] using he1)]
    simp
  exact tendsto_nhds_unique (hB e) ((tendsto_congr' hz).mpr tendsto_const_nhds)

theorem gh_limit_tensor_layer_ratio {ι : Type*} {l : Filter ι}
    {m T : ℕ} (q : ι → ℕ) (A : ι → IntegerTensor m T) (B : RealTensor m T)
    (high : Fin T → Fin m → Bool) (k : ℕ)
    (hB : ∀ e, Tendsto (fun n => (A n e : ℝ)/(q n : ℝ)) l (𝓝 (B e)))
    (t : Fin T) (i : Fin m) :
    Tendsto (fun n => rowLayerMargin (integerToReal (A n)) high k t i/(q n : ℝ)) l
      (𝓝 (rowLayerMargin B high k t i)) := by
  have hf (e : Cell m T) : Tendsto
      (fun n => if rowHighCount high e = k then
        (if e t = i then (A n e : ℝ)/(q n : ℝ) else 0) else 0) l
      (𝓝 (if rowHighCount high e = k then (if e t = i then B e else 0) else 0)) := by
    by_cases hk : rowHighCount high e = k
    · by_cases he : e t = i
      · simpa only [hk, he, ite_true] using hB e
      · simpa only [hk, he, ite_true, ite_false] using
          (tendsto_const_nhds : Tendsto (fun _ : ι => (0 : ℝ)) l (𝓝 (0 : ℝ)))
    · simpa only [hk, ite_false] using
        (tendsto_const_nhds : Tendsto (fun _ : ι => (0 : ℝ)) l (𝓝 (0 : ℝ)))
  have h := tendsto_finsetSum (Finset.univ : Finset (Cell m T)) (fun e _ => hf e)
  simpa only [rowLayerMargin, integerToReal, Finset.sum_div, ite_div, zero_div] using h

/-- A limit of modewise centered finite profiles is centered. -/
theorem gh_limit_profile_centered {ι : Type*} {l : Filter ι} [NeBot l]
    {m T r : ℕ} (q : ι → ℕ) (A : ι → IntegerTensor m T)
    (high : Fin T → Fin m → Bool) (δ : Potential m T)
    (hzero : ∀ᶠ n in l, ∀ t, ∑ i, centeredLayerDeviation r (q n) (A n) high t i = 0)
    (hδ : ∀ t i, Tendsto (fun n => centeredLayerDeviation r (q n) (A n) high t i)
      l (𝓝 (δ t i))) : amplitudeCenteredGeneral δ := by
  intro t
  have h := tendsto_finsetSum Finset.univ (fun i _ => hδ t i)
  have he : (fun n => ∑ i, centeredLayerDeviation r (q n) (A n) high t i) =ᶠ[l]
      fun _ => (0 : ℝ) := by
    filter_upwards [hzero] with n hn
    exact hn t
  exact tendsto_nhds_unique h ((tendsto_congr' he).mpr tendsto_const_nhds)

end DegreeSix.GeneralTensor

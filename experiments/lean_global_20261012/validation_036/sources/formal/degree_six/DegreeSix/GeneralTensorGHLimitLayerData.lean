import DegreeSix.GeneralTensorGHLimitTensorData
import DegreeSix.GeneralTensorGHAmplitudeBridge

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter
open DegreeSix.GeneralPopulation.IG

theorem gh_lower_mass_quotient_limit {ι : Type*} {l : Filter ι}
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (q : ι → ℕ) (hq : Tendsto q l atTop) :
    Tendsto (fun n => (finiteGHA m T r (q n) : ℝ)/(q n : ℝ)) l
      (𝓝 ((m : ℝ)-(layerRemainder m T r : ℝ))) := by
  have hi := amplitude_inverse_natural_limit q hq
  have hu := finite_gh_upper_mass_quotient_limit hm hT hr hrm q hq
  have hrzero : Tendsto (fun n => (r : ℝ)*(q n : ℝ)⁻¹) l (𝓝 (0 : ℝ)) := by
    simpa only [mul_zero] using hi.const_mul (r : ℝ)
  have hlim := ((tendsto_const_nhds : Tendsto (fun _ : ι => (m : ℝ))
    l (𝓝 (m : ℝ))).add hrzero).sub hu
  have he : (fun n => (finiteGHA m T r (q n) : ℝ)/(q n : ℝ)) =ᶠ[l]
      fun n => (m : ℝ)+(r : ℝ)*(q n : ℝ)⁻¹-
        (finiteGHB m T r (q n) : ℝ)/(q n : ℝ) := by
    filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ))] with n hqn
    have hs := congrArg (fun a : ℕ => (a : ℝ))
      (finite_gh_mass_sum (T := T) (r := r) (show 0 < m by omega)
        (show 0 < q n by omega))
    simp only [finiteGHN, Nat.cast_add, Nat.cast_mul] at hs
    have hqne : (q n : ℝ) ≠ 0 := by exact_mod_cast (show q n ≠ 0 by omega)
    field_simp
    nlinarith only [hs]
  apply (tendsto_congr' he).mpr
  simpa only [add_zero] using hlim

/-- The finite GH degree divided by q converges to its actual IG slope,
including boundary layer indices and zero layer remainder. -/
theorem gh_lower_degree_quotient_limit {ι : Type*} {l : Filter ι}
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (q : ι → ℕ) (hq : Tendsto q l atTop)
    (high : Fin T → Fin m → Bool) (t : Fin T) (i : Fin m) :
    Tendsto (fun n => ghLowerLayerDegree m T r (q n) high t i/(q n : ℝ)) l
      (𝓝 (igLowerDegreeSlope m T r high t i)) := by
  have ha := gh_lower_mass_quotient_limit hm hT hr hrm q hq
  let a : ℝ := if high t i = true then
    (layerIndex m T r : ℝ)/((T : ℝ)*(r : ℝ)) else
    ((T-layerIndex m T r : ℕ) : ℝ)/((T : ℝ)*((m-r : ℕ) : ℝ))
  have he : (fun n => ghLowerLayerDegree m T r (q n) high t i/(q n : ℝ)) =ᶠ[l]
      fun n => a*((finiteGHA m T r (q n) : ℝ)/(q n : ℝ)) := by
    filter_upwards [hq.eventually (eventually_ge_atTop (2*m*T))] with n hqn
    have hk := finite_gh_index_stabilizes hm hT hr hrm hqn
    dsimp [ghLowerLayerDegree, a]
    rw [hk]
    split_ifs <;> ring
  apply (tendsto_congr' he).mpr
  have hlim := ha.const_mul a
  convert hlim using 1
  unfold igLowerDegreeSlope a
  split_ifs <;> ring

/-- A finite centered profile has vanishing degree error after division by q.
Thus the limiting tensor itself satisfies the constrained IG lower degrees;
these are derived rather than imposed as a stationarity premise. -/
theorem gh_limit_tensor_lower_degrees {ι : Type*} {l : Filter ι} [NeBot l]
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (q : ι → ℕ) (hq : Tendsto q l atTop)
    (A : ι → IntegerTensor m T) (B : RealTensor m T)
    (high : Fin T → Fin m → Bool) (δ : Potential m T)
    (hB : ∀ e, Tendsto (fun n => (A n e : ℝ)/(q n : ℝ)) l (𝓝 (B e)))
    (hδ : ∀ t i, Tendsto (fun n => centeredLayerDeviation r (q n) (A n) high t i)
      l (𝓝 (δ t i))) :
    ∀ t i, rowLayerMargin B high (layerIndex m T r) t i =
      igLowerDegreeSlope m T r high t i := by
  intro t i
  have hi := amplitude_inverse_natural_limit q hq
  have hd : Tendsto (fun n => centeredLayerDeviation r (q n) (A n) high t i /
      (q n : ℝ)) l (𝓝 (0 : ℝ)) := by
    simpa only [div_eq_mul_inv, mul_zero] using (hδ t i).mul hi
  have hg := gh_lower_degree_quotient_limit hm hT hr hrm q hq high t i
  have hs := hd.add hg
  have he : (fun n => rowLayerMargin (integerToReal (A n)) high
      (layerIndex m T r) t i/(q n : ℝ)) =ᶠ[l]
      fun n => centeredLayerDeviation r (q n) (A n) high t i/(q n : ℝ)+
        ghLowerLayerDegree m T r (q n) high t i/(q n : ℝ) := by
    filter_upwards [hq.eventually (eventually_ge_atTop (2*m*T))] with n hqn
    have hk := finite_gh_index_stabilizes hm hT hr hrm hqn
    unfold centeredLayerDeviation
    rw [hk]
    ring
  have htarget : Tendsto (fun n => rowLayerMargin (integerToReal (A n)) high
      (layerIndex m T r) t i/(q n : ℝ)) l
      (𝓝 (igLowerDegreeSlope m T r high t i)) := by
    apply (tendsto_congr' he).mpr
    simpa only [zero_add] using hs
  exact tendsto_nhds_unique
    (gh_limit_tensor_layer_ratio q A B high (layerIndex m T r) hB t i) htarget

/-- For actual GH-structured natural data, centering of the limiting profile
follows from the derived finite layer masses. -/
theorem gh_limit_profile_centered_of_structure {ι : Type*} {l : Filter ι} [NeBot l]
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (q : ι → ℕ) (hq : Tendsto q l atTop)
    (A : ι → IntegerTensor m T) (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r) (δ : Potential m T)
    (hstructure : ∀ᶠ n in l, A n ∈ integerDomain m T (q n) r ∧
      (∀ t i, naturalMargin (A n) t i = if high t i = true then q n+1 else q n) ∧
      (∀ e, rowHighCount high e ≠ finiteGHK m T r (q n) →
        rowHighCount high e ≠ finiteGHK m T r (q n)+1 → A n e = 0))
    (hδ : ∀ t i, Tendsto (fun n => centeredLayerDeviation r (q n) (A n) high t i)
      l (𝓝 (δ t i))) : amplitudeCenteredGeneral δ := by
  apply gh_limit_profile_centered q A high δ _ hδ
  filter_upwards [hstructure, hq.eventually (eventually_ge_atTop (1 : ℕ))]
    with n hn hqn t
  have ha := (gh_amplitude_layer_masses hm hT hr hrm hqn (A n) hn.1
    high hh hn.2.1 hn.2.2).1
  exact centered_layer_deviation_sum_zero (show 0 < m by omega)
    (show 0 < T by omega) (show 0 < q n by omega) hr hrm (A n) high hh ha t

/-- The limiting tensor has the IG mass, derived from one complete unit
margin. No additional normalization premise is necessary. -/
theorem gh_limit_tensor_mass {m T : ℕ} (hT : 0 < T) (B : RealTensor m T)
    (hmargin : ∀ t i, margin B t i = 1) : mass B = (m : ℝ) := by
  rw [← sum_margins B ⟨0, hT⟩]
  simp only [hmargin, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    nsmul_eq_mul, mul_one]

end DegreeSix.GeneralTensor

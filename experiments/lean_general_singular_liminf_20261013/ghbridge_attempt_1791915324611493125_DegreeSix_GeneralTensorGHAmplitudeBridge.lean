import DegreeSix.GeneralTensorAmplitudeNormalizedLimit
import DegreeSix.GeneralTensorLayerDegreeBound
import DegreeSix.GeneralTensorGHIntegerSecondOrderBound

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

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

end DegreeSix.GeneralTensor

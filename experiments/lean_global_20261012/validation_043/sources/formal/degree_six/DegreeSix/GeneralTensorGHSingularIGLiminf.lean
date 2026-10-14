import DegreeSix.GeneralTensorSingularIGLiminf
import DegreeSix.GeneralTensorGHAmplitudeBridge
import DegreeSix.GeneralTensorGHLimitTensorData
import DegreeSix.GeneralTensorIGEnergyCoordinates

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- Natural GH margins and two-layer support supply every asymptotic input of
the abstract, genuinely normalized amplitude-test lower bound. -/
private theorem gh_singular_ig_inputs {ι : Type*} {l : Filter ι} [NeBot l]
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (q : ι → ℕ) (hq : Tendsto q l atTop)
    (A : ι → IntegerTensor m T) (B : RealTensor m T)
    (δ : Potential m T)
    (hstructure : ∀ᶠ n in l,
      A n ∈ integerDomain m T (q n) r ∧
      (∀ t i, naturalMargin (A n) t i =
        if high t i = true then q n+1 else q n) ∧
      (∀ e, rowHighCount high e ≠ finiteGHK m T r (q n) →
        rowHighCount high e ≠ finiteGHK m T r (q n)+1 → A n e=0))
    (hcell : ∀ e, Tendsto (fun n => (A n e : ℝ)/(q n : ℝ)) l (𝓝 (B e)))
    (hprofile : ∀ t i, Tendsto
      (fun n => centeredLayerDeviation r (q n) (A n) high t i)
      l (𝓝 (δ t i))) :
    (∀ᶠ n in l, ∀ e, 0 ≤ integerToReal (A n) e) ∧
    (∀ᶠ n in l, ghAmplitudePotential hm hT hr hrm high (q n) ∈ unitDomain m T) ∧
    (∀ t i, Tendsto (fun n =>
      (ghAmplitudePotential hm hT hr hrm high (q n) t i)^T)
      l (𝓝 (1 / (m : ℝ)))) ∧
    (∀ e, Tendsto (fun n => weightedTensor (integerToReal (A n))
      (ghAmplitudePotential hm hT hr hrm high (q n)) e/(q n : ℝ))
      l (𝓝 (B e / (m : ℝ)))) ∧
    (∀ t i, Tendsto (fun n => (q n : ℝ) *
      amplitudeResidualGeneral (integerToReal (A n))
        (ghAmplitudePotential hm hT hr hrm high (q n))
        (evaluate (integerToReal (A n))
          (ghAmplitudePotential hm hT hr hrm high (q n))) t i)
      l (𝓝 (-(scalarRootSlope m T r / (m : ℝ)) * δ t i))) ∧
    Tendsto (fun n => evaluate (integerToReal (A n))
      (ghAmplitudePotential hm hT hr hrm high (q n))/(q n : ℝ))
      l (𝓝 (1 : ℝ)) ∧
    (∀ t i, margin B t i = 1) ∧
    (∀ᶠ n in l, evaluate (integerToReal (A n))
      (ghAmplitudePotential hm hT hr hrm high (q n)) =
      relaxedMinimum m T (q n) r) := by
  have hA : ∀ᶠ n in l, ∀ e, 0 ≤ integerToReal (A n) e :=
    Filter.Eventually.of_forall (fun n e => Nat.cast_nonneg _)
  have hy := gh_amplitude_potential_mem hm hT hr hrm high q hq
  have hβ := gh_amplitude_coordinate_power_limit hm hT hr hrm high hh q hq
  have hweighted := gh_amplitude_weighted_limit hm hT hr hrm high hh q hq A B hcell
  have hres : ∀ t i, Tendsto (fun n => (q n : ℝ) *
      amplitudeResidualGeneral (integerToReal (A n))
        (ghAmplitudePotential hm hT hr hrm high (q n))
        (evaluate (integerToReal (A n))
          (ghAmplitudePotential hm hT hr hrm high (q n))) t i)
      l (𝓝 (-(scalarRootSlope m T r / (m : ℝ)) * δ t i)) := by
    intro t i
    convert gh_amplitude_residual_limit hm hT hr hrm high hh q hq A
      hstructure δ hprofile t i using 1
    ring_nf
  have hvalue := gh_amplitude_value_limit hm hT hr hrm high hh q hq A hstructure
  have hmarginNatural : ∀ᶠ n in l, ∀ t i,
      naturalMargin (A n) t i =
        if high t i = true then q n+1 else q n := by
    filter_upwards [hstructure] with n hn
    exact hn.2.1
  have hmargin := gh_limit_tensor_unit_margins q hq A B high hmarginNatural hcell
  have heval : ∀ᶠ n in l, evaluate (integerToReal (A n))
      (ghAmplitudePotential hm hT hr hrm high (q n)) =
      relaxedMinimum m T (q n) r := by
    filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ)), hstructure]
      with n hqn hs
    exact gh_amplitude_evaluate_exact hm hT hr hrm hqn (A n) hs.1
      high hh hs.2.1 hs.2.2
  exact ⟨hA, hy, hβ, hweighted, hres, hvalue, hmargin, heval⟩

/-- Every finite cluster value of the scaled GH norm gap bounds the full
extended IG energy. The GH reference and its positive root are constructed. -/
theorem gh_singular_ig_finite_cluster_bound {ι : Type*} {l : Filter ι} [NeBot l]
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (q : ι → ℕ) (hq : Tendsto q l atTop)
    (A : ι → IntegerTensor m T) (B : RealTensor m T)
    (δ : Potential m T)
    (hstructure : ∀ᶠ n in l,
      A n ∈ integerDomain m T (q n) r ∧
      (∀ t i, naturalMargin (A n) t i =
        if high t i = true then q n+1 else q n) ∧
      (∀ e, rowHighCount high e ≠ finiteGHK m T r (q n) →
        rowHighCount high e ≠ finiteGHK m T r (q n)+1 → A n e=0))
    (hcell : ∀ e, Tendsto (fun n => (A n e : ℝ)/(q n : ℝ)) l (𝓝 (B e)))
    (hprofile : ∀ t i, Tendsto
      (fun n => centeredLayerDeviation r (q n) (A n) high t i)
      l (𝓝 (δ t i)))
    (L : ℝ)
    (hcluster : Tendsto (fun n => (q n : ℝ)^3 *
      (norm (integerToReal (A n)) - relaxedMinimum m T (q n) r))
      l (𝓝 L)) :
    igProfileEnergyGeneral B δ (scalarRootSlope m T r) ≤ (L : EReal) := by
  obtain ⟨hA, hy, hβ, hweighted, hres, hvalue, hmargin, heval⟩ :=
    gh_singular_ig_inputs hm hT hr hrm high hh q hq A B δ
      hstructure hcell hprofile
  have hclusterEval : Tendsto (fun n => (q n : ℝ)^3 *
      (norm (integerToReal (A n)) - evaluate (integerToReal (A n))
        (ghAmplitudePotential hm hT hr hrm high (q n)))) l (𝓝 L) := by
    apply hcluster.congr'
    filter_upwards [heval] with n hn
    rw [hn]
  rw [ig_profile_energy_eq_amplitude_energy (show 0 < m by omega)
    (show 0 < T by omega)]
  exact singular_ig_finite_cluster_bound (show 0 < m by omega) hT q
    (fun n => integerToReal (A n))
    (fun n => ghAmplitudePotential hm hT hr hrm high (q n))
    B δ (scalarRootSlope m T r) L hq hA hy hβ hweighted hres
    hvalue hmargin hclusterEval

/-- Infinite IG energy forces the scaled true GH norm gap to diverge. -/
theorem gh_singular_ig_infinite_energy_diverges {ι : Type*} {l : Filter ι} [NeBot l]
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (q : ι → ℕ) (hq : Tendsto q l atTop)
    (A : ι → IntegerTensor m T) (B : RealTensor m T)
    (δ : Potential m T)
    (hstructure : ∀ᶠ n in l,
      A n ∈ integerDomain m T (q n) r ∧
      (∀ t i, naturalMargin (A n) t i =
        if high t i = true then q n+1 else q n) ∧
      (∀ e, rowHighCount high e ≠ finiteGHK m T r (q n) →
        rowHighCount high e ≠ finiteGHK m T r (q n)+1 → A n e=0))
    (hcell : ∀ e, Tendsto (fun n => (A n e : ℝ)/(q n : ℝ)) l (𝓝 (B e)))
    (hprofile : ∀ t i, Tendsto
      (fun n => centeredLayerDeviation r (q n) (A n) high t i)
      l (𝓝 (δ t i)))
    (henergy : igProfileEnergyGeneral B δ (scalarRootSlope m T r) = ⊤) :
    Tendsto (fun n => (q n : ℝ)^3 *
      (norm (integerToReal (A n)) - relaxedMinimum m T (q n) r))
      l atTop := by
  obtain ⟨hA, hy, hβ, hweighted, hres, hvalue, hmargin, heval⟩ :=
    gh_singular_ig_inputs hm hT hr hrm high hh q hq A B δ
      hstructure hcell hprofile
  have henergyAmplitude : amplitudeEnergyGeneral B δ (scalarRootSlope m T r) = ⊤ := by
    rw [← ig_profile_energy_eq_amplitude_energy (show 0 < m by omega)
      (show 0 < T by omega)]
    exact henergy
  have hdiv := singular_ig_infinite_energy_diverges (show 0 < m by omega)
    hT q (fun n => integerToReal (A n))
    (fun n => ghAmplitudePotential hm hT hr hrm high (q n))
    B δ (scalarRootSlope m T r) hq hA hy hβ hweighted hres
    hvalue hmargin henergyAmplitude
  apply hdiv.congr'
  filter_upwards [heval] with n hn
  rw [hn]

end DegreeSix.GeneralTensor

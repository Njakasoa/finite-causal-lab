import DegreeSix.GeneralTensorAmplitudeEnergy
import DegreeSix.GeneralTensorAmplitudeNormalizedLimit

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- The centered, truly normalized amplitude test realizes exactly the IG
quadratic objective in the limit. No connectedness or positive-cell premise
is imposed on the limiting tensor. -/
theorem singular_ig_normalized_test_limit {ι : Type*} {l : Filter ι} [NeBot l]
    {m T : ℕ} (hm : 0 < m) (hT : 2 ≤ T)
    (q : ι → ℕ) (A : ι → RealTensor m T)
    (y : ι → Potential m T) (B : RealTensor m T)
    (δ u : Potential m T) (c : ℝ)
    (hu : amplitudeCenteredGeneral u)
    (hq : Tendsto q l atTop)
    (hA : ∀ᶠ n in l, ∀ e, 0 ≤ A n e)
    (hy : ∀ᶠ n in l, y n ∈ unitDomain m T)
    (hβ : ∀ t i, Tendsto (fun n => (y n t i)^T)
      l (𝓝 (1 / (m : ℝ))))
    (hweighted : ∀ e, Tendsto
      (fun n => weightedTensor (A n) (y n) e/(q n : ℝ))
      l (𝓝 (B e / (m : ℝ))))
    (hres : ∀ t i, Tendsto
      (fun n => (q n : ℝ) *
        amplitudeResidualGeneral (A n) (y n) (evaluate (A n) (y n)) t i)
      l (𝓝 (-(c / (m : ℝ)) * δ t i)))
    (hvalue : Tendsto
      (fun n => evaluate (A n) (y n)/(q n : ℝ)) l (𝓝 (1 : ℝ)))
    (hmargin : ∀ t i, margin B t i = 1) :
    Tendsto (fun n => (q n : ℝ)^3 *
      (evaluate (A n) (normalizedAmplitudeTestGeneral (q n) (y n)
        (amplitudeCenterGeneral (y n) u)) - evaluate (A n) (y n)))
      l (𝓝 (amplitudeEnergyObjectiveGeneral B δ c u)) := by
  have hmne : (m : ℝ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hm)
  let w : ι → Potential m T := fun n => amplitudeCenterGeneral (y n) u
  have hw : ∀ t i, Tendsto (fun n => w n t i) l (𝓝 (u t i)) :=
    amplitude_center_limit y u hu hβ
  have hcenter : ∀ᶠ n in l, ∀ t,
      (∑ i, (y n t i)^T * w n t i) = 0 := by
    filter_upwards [hy] with n hyn t
    exact amplitude_center_exact (y n) u hyn t
  have hnorm := amplitude_normalized_scaled_limit hT q A y w
    (fun e => B e / (m : ℝ))
    (fun t i => -(c / (m : ℝ)) * δ t i)
    u (fun _ _ => 1 / (m : ℝ)) 1 hq hA hy hcenter hβ
    hweighted hres hw hvalue
  have hdot : amplitudeDotGeneral
      (fun t i => -(c / (m : ℝ)) * δ t i) u =
      -(c / (m : ℝ)) * amplitudeDotGeneral δ u := by
    unfold amplitudeDotGeneral
    simp only [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro t _
    apply Finset.sum_congr rfl
    intro i _
    ring
  have hpair : amplitudePairGeneral (fun e => B e / (m : ℝ)) u =
      amplitudePairGeneral B u / (m : ℝ) := by
    unfold amplitudePairGeneral
    rw [Finset.sum_div]
    apply Finset.sum_congr rfl
    intro e _
    ring
  have hsquare : (∑ t, ∑ i, (1 / (m : ℝ)) * (u t i)^2) =
      (∑ t, ∑ i, (u t i)^2) / (m : ℝ) := by
    simp only [one_div, ← Finset.mul_sum]
    ring
  have hidentity :
      amplitudeDotGeneral (fun t i => -(c / (m : ℝ)) * δ t i) u +
        amplitudePairGeneral (fun e => B e / (m : ℝ)) u -
          (1 : ℝ) * (((T : ℝ) - 1) / 2) *
            (∑ t, ∑ i, (1 / (m : ℝ)) * (u t i)^2) =
        amplitudeEnergyObjectiveGeneral B δ c u := by
    rw [hdot, hpair, hsquare]
    unfold amplitudeEnergyObjectiveGeneral
    rw [amplitude_graph_pair_identity B hmargin u]
    field_simp
    ring
  rw [← hidentity]
  exact hnorm

theorem singular_ig_test_dominated {ι : Type*} {l : Filter ι} [NeBot l]
    {m T : ℕ} (hm : 0 < m) (hT : 2 ≤ T)
    (q : ι → ℕ) (A : ι → RealTensor m T)
    (y : ι → Potential m T) (B : RealTensor m T)
    (δ u : Potential m T) (c : ℝ)
    (hu : amplitudeCenteredGeneral u)
    (hq : Tendsto q l atTop)
    (hA : ∀ᶠ n in l, ∀ e, 0 ≤ A n e)
    (hy : ∀ᶠ n in l, y n ∈ unitDomain m T)
    (hβ : ∀ t i, Tendsto (fun n => (y n t i)^T)
      l (𝓝 (1 / (m : ℝ))))
    (hweighted : ∀ e, Tendsto
      (fun n => weightedTensor (A n) (y n) e/(q n : ℝ))
      l (𝓝 (B e / (m : ℝ))))
    (hres : ∀ t i, Tendsto
      (fun n => (q n : ℝ) *
        amplitudeResidualGeneral (A n) (y n) (evaluate (A n) (y n)) t i)
      l (𝓝 (-(c / (m : ℝ)) * δ t i)))
    (hvalue : Tendsto
      (fun n => evaluate (A n) (y n)/(q n : ℝ)) l (𝓝 (1 : ℝ)))
    (hmargin : ∀ t i, margin B t i = 1) :
    Tendsto (fun n => (q n : ℝ)^3 *
      (evaluate (A n) (normalizedAmplitudeTestGeneral (q n) (y n)
        (amplitudeCenterGeneral (y n) u)) - evaluate (A n) (y n)))
      l (𝓝 (amplitudeEnergyObjectiveGeneral B δ c u)) ∧
    ∀ᶠ n in l, (q n : ℝ)^3 *
      (evaluate (A n) (normalizedAmplitudeTestGeneral (q n) (y n)
        (amplitudeCenterGeneral (y n) u)) - evaluate (A n) (y n)) ≤
      (q n : ℝ)^3 * (norm (A n) - evaluate (A n) (y n)) := by
  have hlimit := singular_ig_normalized_test_limit hm hT q A y B δ u c
    hu hq hA hy hβ hweighted hres hvalue hmargin
  have hw := amplitude_center_limit y u hu hβ
  have hmem := normalized_amplitude_test_mem (show 0 < T by omega)
    q hq y (fun n => amplitudeCenterGeneral (y n) u)
    (fun _ _ => 1 / (m : ℝ)) u hy hβ hw
  refine ⟨hlimit, ?_⟩
  filter_upwards [hmem] with n hmemn
  have hnorm := evaluate_le_norm hm (show 0 < T by omega) (A n) hmemn
  exact mul_le_mul_of_nonneg_left
    (sub_le_sub_right hnorm (evaluate (A n) (y n)))
    (by positivity : 0 ≤ (q n : ℝ)^3)

/-- Every finite cluster limit of the scaled true norm gap bounds the
extended energy, with all tests constructed and normalized in the proof. -/
theorem singular_ig_finite_cluster_bound {ι : Type*} {l : Filter ι} [NeBot l]
    {m T : ℕ} (hm : 0 < m) (hT : 2 ≤ T)
    (q : ι → ℕ) (A : ι → RealTensor m T)
    (y : ι → Potential m T) (B : RealTensor m T)
    (δ : Potential m T) (c L : ℝ)
    (hq : Tendsto q l atTop)
    (hA : ∀ᶠ n in l, ∀ e, 0 ≤ A n e)
    (hy : ∀ᶠ n in l, y n ∈ unitDomain m T)
    (hβ : ∀ t i, Tendsto (fun n => (y n t i)^T)
      l (𝓝 (1 / (m : ℝ))))
    (hweighted : ∀ e, Tendsto
      (fun n => weightedTensor (A n) (y n) e/(q n : ℝ))
      l (𝓝 (B e / (m : ℝ))))
    (hres : ∀ t i, Tendsto
      (fun n => (q n : ℝ) *
        amplitudeResidualGeneral (A n) (y n) (evaluate (A n) (y n)) t i)
      l (𝓝 (-(c / (m : ℝ)) * δ t i)))
    (hvalue : Tendsto
      (fun n => evaluate (A n) (y n)/(q n : ℝ)) l (𝓝 (1 : ℝ)))
    (hmargin : ∀ t i, margin B t i = 1)
    (hcluster : Tendsto (fun n => (q n : ℝ)^3 *
      (norm (A n) - evaluate (A n) (y n))) l (𝓝 L)) :
    amplitudeEnergyGeneral B δ c ≤ (L : EReal) := by
  apply amplitude_energy_le_of_all_tests B δ c L
  intro u hu
  have htest := singular_ig_test_dominated hm hT q A y B δ u c hu
    hq hA hy hβ hweighted hres hvalue hmargin
  exact le_of_tendsto_of_tendsto htest.1 hcluster htest.2

/-- If the centered quadratic energy is unbounded above, the scaled true
norm gap diverges to +∞. This asserts no finite limsup or recovery theorem. -/
theorem singular_ig_infinite_energy_diverges {ι : Type*} {l : Filter ι} [NeBot l]
    {m T : ℕ} (hm : 0 < m) (hT : 2 ≤ T)
    (q : ι → ℕ) (A : ι → RealTensor m T)
    (y : ι → Potential m T) (B : RealTensor m T)
    (δ : Potential m T) (c : ℝ)
    (hq : Tendsto q l atTop)
    (hA : ∀ᶠ n in l, ∀ e, 0 ≤ A n e)
    (hy : ∀ᶠ n in l, y n ∈ unitDomain m T)
    (hβ : ∀ t i, Tendsto (fun n => (y n t i)^T)
      l (𝓝 (1 / (m : ℝ))))
    (hweighted : ∀ e, Tendsto
      (fun n => weightedTensor (A n) (y n) e/(q n : ℝ))
      l (𝓝 (B e / (m : ℝ))))
    (hres : ∀ t i, Tendsto
      (fun n => (q n : ℝ) *
        amplitudeResidualGeneral (A n) (y n) (evaluate (A n) (y n)) t i)
      l (𝓝 (-(c / (m : ℝ)) * δ t i)))
    (hvalue : Tendsto
      (fun n => evaluate (A n) (y n)/(q n : ℝ)) l (𝓝 (1 : ℝ)))
    (hmargin : ∀ t i, margin B t i = 1)
    (henergy : amplitudeEnergyGeneral B δ c = ⊤) :
    Tendsto (fun n => (q n : ℝ)^3 *
      (norm (A n) - evaluate (A n) (y n))) l atTop := by
  have hlarge (b : ℝ) : ∃ u : Potential m T,
      amplitudeCenteredGeneral u ∧
        b < amplitudeEnergyObjectiveGeneral B δ c u := by
    by_contra h
    push Not at h
    have hbound := amplitude_energy_le_of_all_tests B δ c b h
    rw [henergy] at hbound
    simp at hbound
  apply tendsto_atTop.2
  intro b
  obtain ⟨u, hu, hb⟩ := hlarge b
  have htest := singular_ig_test_dominated hm hT q A y B δ u c hu
    hq hA hy hβ hweighted hres hvalue hmargin
  filter_upwards [(tendsto_order.mp htest.1).1 b hb, htest.2]
    with n hbn hdom
  exact hbn.le.trans hdom

end DegreeSix.GeneralTensor

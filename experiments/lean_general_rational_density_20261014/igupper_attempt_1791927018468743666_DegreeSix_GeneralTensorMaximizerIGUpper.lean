import DegreeSix.GeneralTensorMaximizerAmplitudeBounds
import DegreeSix.GeneralTensorSingularIGLiminf
import Mathlib.Topology.Sequences

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology Classical
open Filter

/-- The normalized quadratic expansion applies to any convergent sequence
of exactly weighted-centered amplitude potentials, not only to a centered
test built from one fixed limiting potential. -/
theorem singular_ig_centered_normalized_limit {ι : Type*} {l : Filter ι} [NeBot l]
    {m T : ℕ} (hm : 0 < m) (hT : 2 ≤ T)
    (q : ι → ℕ) (A : ι → RealTensor m T)
    (y w : ι → Potential m T) (B : RealTensor m T)
    (δ u : Potential m T) (c : ℝ)
    (hq : Tendsto q l atTop)
    (hA : ∀ᶠ n in l, ∀ e, 0 ≤ A n e)
    (hy : ∀ᶠ n in l, y n ∈ unitDomain m T)
    (hcenter : ∀ᶠ n in l, ∀ t,
      (∑ i, (y n t i)^T * w n t i) = 0)
    (hβ : ∀ t i, Tendsto (fun n => (y n t i)^T)
      l (𝓝 (1 / (m : ℝ))))
    (hweighted : ∀ e, Tendsto
      (fun n => weightedTensor (A n) (y n) e/(q n : ℝ))
      l (𝓝 (B e / (m : ℝ))))
    (hres : ∀ t i, Tendsto
      (fun n => (q n : ℝ) *
        amplitudeResidualGeneral (A n) (y n) (evaluate (A n) (y n)) t i)
      l (𝓝 (-(c / (m : ℝ)) * δ t i)))
    (hw : ∀ t i, Tendsto (fun n => w n t i) l (𝓝 (u t i)))
    (hvalue : Tendsto
      (fun n => evaluate (A n) (y n)/(q n : ℝ)) l (𝓝 (1 : ℝ)))
    (hmargin : ∀ t i, margin B t i = 1) :
    Tendsto (fun n => (q n : ℝ)^3 *
      (evaluate (A n) (normalizedAmplitudeTestGeneral (q n) (y n) (w n)) -
        evaluate (A n) (y n)))
      l (𝓝 (amplitudeEnergyObjectiveGeneral B δ c u)) := by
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

/-- A convergent inverse potential of genuine norm maximizers identifies
the limit of the genuine scaled norm gap. Centering follows from the exact
inverse representation, rather than being assumed of the limit. -/
theorem singular_ig_true_maximizer_cluster_limit {ι : Type*} {l : Filter ι} [NeBot l]
    {m T : ℕ} (hm : 0 < m) (hT : 2 ≤ T)
    (q : ι → ℕ) (A : ι → RealTensor m T)
    (y x : ι → Potential m T) (B : RealTensor m T)
    (δ u : Potential m T) (c : ℝ)
    (hq : Tendsto q l atTop)
    (hA : ∀ᶠ n in l, ∀ e, 0 ≤ A n e)
    (hy : ∀ᶠ n in l, y n ∈ unitDomain m T)
    (hypos : ∀ᶠ n in l, ∀ t i, 0 < y n t i)
    (hx : ∀ᶠ n in l, x n ∈ unitDomain m T ∧
      norm (A n) = evaluate (A n) (x n))
    (hβ : ∀ t i, Tendsto (fun n => (y n t i)^T)
      l (𝓝 (1 / (m : ℝ))))
    (hweighted : ∀ e, Tendsto
      (fun n => weightedTensor (A n) (y n) e/(q n : ℝ))
      l (𝓝 (B e / (m : ℝ))))
    (hres : ∀ t i, Tendsto
      (fun n => (q n : ℝ) *
        amplitudeResidualGeneral (A n) (y n) (evaluate (A n) (y n)) t i)
      l (𝓝 (-(c / (m : ℝ)) * δ t i)))
    (hw : ∀ t i, Tendsto
      (fun n => inverseAmplitudePotential (q n) (x n) (y n) t i)
      l (𝓝 (u t i)))
    (hvalue : Tendsto
      (fun n => evaluate (A n) (y n)/(q n : ℝ)) l (𝓝 (1 : ℝ)))
    (hmargin : ∀ t i, margin B t i = 1) :
    amplitudeCenteredGeneral u ∧
    Tendsto (fun n => (q n : ℝ)^3 *
      (norm (A n) - evaluate (A n) (y n)))
      l (𝓝 (amplitudeEnergyObjectiveGeneral B δ c u)) := by
  let w : ι → Potential m T := fun n => inverseAmplitudePotential (q n) (x n) (y n)
  have hqpos : ∀ᶠ n in l, 0 < q n := hq.eventually (eventually_ge_atTop 1)
  have hcenter : ∀ᶠ n in l, ∀ t,
      (∑ i, (y n t i)^T * w n t i) = 0 := by
    filter_upwards [hx, hy, hypos] with n hxn hyn hynpos t
    exact inverse_amplitude_weighted_center (q n) (x n) (y n) hyn
      (fun s => ne_of_gt (amplitude_mode_average_pos (by omega : 0 < T)
        (x n) (y n) hxn.1 hynpos s)) t
  have hucenter := weighted_center_limit_centered hm y w u hcenter hβ hw
  have hlimit := singular_ig_centered_normalized_limit hm hT q A y w B δ u c
    hq hA hy hcenter hβ hweighted hres hw hvalue hmargin
  have heq : ∀ᶠ n in l,
      norm (A n) = evaluate (A n)
        (normalizedAmplitudeTestGeneral (q n) (y n) (w n)) := by
    filter_upwards [hx, hypos, hqpos] with n hxn hyn hqn
    rw [normalized_inverse_amplitude (by omega : 0 < T) (q n) hqn
      (x n) (y n) hxn.1 hyn]
    exact hxn.2
  refine ⟨hucenter, ?_⟩
  apply hlimit.congr'
  filter_upwards [heq] with n hn
  rw [← hn]

/-- A coordinatewise bounded inverse-amplitude sequence has a genuine
convergent subsequence in the finite product of compact intervals. -/
theorem bounded_inverse_amplitude_subsequence {m T : ℕ}
    (w : ℕ → Potential m T) (W : ℝ)
    (hbound : ∀ᶠ n in atTop, ∀ t i, |w n t i| ≤ W) :
    ∃ (u : Potential m T) (φ : ℕ → ℕ), StrictMono φ ∧
      ∀ t i, Tendsto (fun n => w (φ n) t i) atTop (𝓝 (u t i)) := by
  let S : Set (Potential m T) := Set.Icc (fun _ _ => -W) (fun _ _ => W)
  have hcompact : IsCompact S := isCompact_Icc
  have hmem : ∀ᶠ n in atTop, w n ∈ S := by
    filter_upwards [hbound] with n hn
    constructor
    · intro t i
      exact (abs_le.mp (hn t i)).1
    · intro t i
      exact (abs_le.mp (hn t i)).2
  obtain ⟨u, _hu, φ, hφ, hlim⟩ := hcompact.tendsto_subseq' hmem.frequently
  refine ⟨u, φ, hφ, ?_⟩
  intro t i
  have he : Continuous (fun v : Potential m T => v t i) := by fun_prop
  exact he.continuousAt.tendsto.comp hlim

end DegreeSix.GeneralTensor

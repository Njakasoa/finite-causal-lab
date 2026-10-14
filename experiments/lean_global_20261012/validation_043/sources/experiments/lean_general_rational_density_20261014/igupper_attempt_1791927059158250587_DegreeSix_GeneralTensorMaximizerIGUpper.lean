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

/-- A finite IG-energy bound gives an eventual upper bound for the genuine
norm gap whenever the inverse coordinates of every true maximizer are
eventually uniformly bounded. The maximizers and every amplitude cluster
are chosen in the proof; neither their convergence nor a norm-gap bound is
assumed. The intended GH application obtains `hW` from positive dominant
central cells and the fourth-order displacement estimate. -/
theorem singular_ig_true_norm_eventual_upper {m T : ℕ}
    (hm : 0 < m) (hT : 2 ≤ T)
    (q : ℕ → ℕ) (A : ℕ → RealTensor m T)
    (y : ℕ → Potential m T) (B : RealTensor m T)
    (δ : Potential m T) (c W L : ℝ)
    (hq : Tendsto q atTop atTop)
    (hA : ∀ᶠ n in atTop, ∀ e, 0 ≤ A n e)
    (hy : ∀ᶠ n in atTop, y n ∈ unitDomain m T)
    (hypos : ∀ᶠ n in atTop, ∀ t i, 0 < y n t i)
    (hβ : ∀ t i, Tendsto (fun n => (y n t i)^T)
      atTop (𝓝 (1 / (m : ℝ))))
    (hweighted : ∀ e, Tendsto
      (fun n => weightedTensor (A n) (y n) e/(q n : ℝ))
      atTop (𝓝 (B e / (m : ℝ))))
    (hres : ∀ t i, Tendsto
      (fun n => (q n : ℝ) *
        amplitudeResidualGeneral (A n) (y n) (evaluate (A n) (y n)) t i)
      atTop (𝓝 (-(c / (m : ℝ)) * δ t i)))
    (hvalue : Tendsto
      (fun n => evaluate (A n) (y n)/(q n : ℝ)) atTop (𝓝 (1 : ℝ)))
    (hmargin : ∀ t i, margin B t i = 1)
    (henergy : amplitudeEnergyGeneral B δ c ≤ (L : EReal))
    (hW : ∀ᶠ n in atTop, ∀ x : Potential m T,
      x ∈ unitDomain m T → norm (A n) = evaluate (A n) x →
      ∀ t i, |inverseAmplitudePotential (q n) x (y n) t i| ≤ W)
    (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ n in atTop, (q n : ℝ)^3 *
      (norm (A n) - evaluate (A n) (y n)) < L + ε := by
  let x : ℕ → Potential m T := fun n =>
    Classical.choose (norm_maximizer hm (by omega : 0 < T) (A n))
  have hx : ∀ n, x n ∈ unitDomain m T ∧
      norm (A n) = evaluate (A n) (x n) := by
    intro n
    have h := Classical.choose_spec (norm_maximizer hm (by omega : 0 < T) (A n))
    exact ⟨h.1, h.2.2⟩
  let w : ℕ → Potential m T := fun n =>
    inverseAmplitudePotential (q n) (x n) (y n)
  have hwbound : ∀ᶠ n in atTop, ∀ t i, |w n t i| ≤ W := by
    filter_upwards [hW] with n hn
    exact hn (x n) (hx n).1 (hx n).2
  by_contra hgoal
  have hbad : ∃ᶠ n in atTop,
      L + ε ≤ (q n : ℝ)^3 *
        (norm (A n) - evaluate (A n) (y n)) := by
    change ¬∀ᶠ n in atTop,
      ¬ L + ε ≤ (q n : ℝ)^3 *
        (norm (A n) - evaluate (A n) (y n))
    simpa only [not_le] using hgoal
  obtain ⟨φ, hφ, hφbad⟩ := extraction_of_frequently_atTop hbad
  have hwboundφ : ∀ᶠ n in atTop, ∀ t i, |w (φ n) t i| ≤ W :=
    hφ.tendsto_atTop.eventually hwbound
  obtain ⟨u, ψ, hψ, hwψ⟩ :=
    bounded_inverse_amplitude_subsequence (fun n => w (φ n)) W hwboundφ
  let χ : ℕ → ℕ := φ ∘ ψ
  have hχ : StrictMono χ := hφ.comp hψ
  have hχtop : Tendsto χ atTop atTop := hχ.tendsto_atTop
  have hqχ : Tendsto (fun n => q (χ n)) atTop atTop := hq.comp hχtop
  have hAχ : ∀ᶠ n in atTop, ∀ e, 0 ≤ A (χ n) e := hχtop.eventually hA
  have hyχ : ∀ᶠ n in atTop, y (χ n) ∈ unitDomain m T :=
    hχtop.eventually hy
  have hyposχ : ∀ᶠ n in atTop, ∀ t i, 0 < y (χ n) t i :=
    hχtop.eventually hypos
  have hβχ : ∀ t i, Tendsto (fun n => (y (χ n) t i)^T)
      atTop (𝓝 (1 / (m : ℝ))) := by
    intro t i
    exact (hβ t i).comp hχtop
  have hweightedχ : ∀ e, Tendsto
      (fun n => weightedTensor (A (χ n)) (y (χ n)) e/(q (χ n) : ℝ))
      atTop (𝓝 (B e / (m : ℝ))) := by
    intro e
    exact (hweighted e).comp hχtop
  have hresχ : ∀ t i, Tendsto
      (fun n => (q (χ n) : ℝ) *
        amplitudeResidualGeneral (A (χ n)) (y (χ n))
          (evaluate (A (χ n)) (y (χ n))) t i)
      atTop (𝓝 (-(c / (m : ℝ)) * δ t i)) := by
    intro t i
    exact (hres t i).comp hχtop
  have hvalueχ : Tendsto
      (fun n => evaluate (A (χ n)) (y (χ n))/(q (χ n) : ℝ))
      atTop (𝓝 (1 : ℝ)) := hvalue.comp hχtop
  have hwχ : ∀ t i, Tendsto
      (fun n => inverseAmplitudePotential (q (χ n))
        (x (χ n)) (y (χ n)) t i) atTop (𝓝 (u t i)) := by
    intro t i
    exact hwψ t i
  have hcluster := singular_ig_true_maximizer_cluster_limit hm hT
    (fun n => q (χ n)) (fun n => A (χ n))
    (fun n => y (χ n)) (fun n => x (χ n)) B δ u c
    hqχ hAχ hyχ hyposχ (Filter.Eventually.of_forall (fun n => hx (χ n)))
    hβχ hweightedχ hresχ hwχ hvalueχ hmargin
  have hobjective : amplitudeEnergyObjectiveGeneral B δ c u ≤ L :=
    EReal.coe_le_coe_iff.mp
      ((amplitude_energy_test_le B δ c u hcluster.1).trans henergy)
  have hbadχ : ∀ n, L + ε ≤ (q (χ n) : ℝ)^3 *
      (norm (A (χ n)) - evaluate (A (χ n)) (y (χ n))) := by
    intro n
    exact hφbad (ψ n)
  have hcontra : L + ε ≤ amplitudeEnergyObjectiveGeneral B δ c u :=
    ge_of_tendsto hcluster.2 (Filter.Eventually.of_forall hbadχ)
  linarith

end DegreeSix.GeneralTensor

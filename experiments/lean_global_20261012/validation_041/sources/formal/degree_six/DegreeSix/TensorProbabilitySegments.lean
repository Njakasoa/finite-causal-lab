import DegreeSix.TensorProbabilityBridge

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling

def probabilityLine (p d : Potential) (u : ℝ) : Potential := p+u•d

theorem probability_line_apply (p d : Potential) (u : ℝ) (r : Fin 3) (i : Labels) :
    probabilityLine p d u r i=p r i+u*d r i := rfl

theorem probability_line_zero (p d : Potential) : probabilityLine p d 0=p := by
  simp [probabilityLine]

theorem probability_line_chord_one (p₀ p₁ : Potential) :
    probabilityLine p₀ (p₁-p₀) 1=p₁ := by simp [probabilityLine]

theorem probability_line_has_deriv (p d : Potential) (u : ℝ) :
    HasDerivAt (probabilityLine p d) d u := by
  change HasDerivAt (fun v : ℝ => p+v•d) d u
  apply HasDerivAt.const_add
  simpa only [id_eq,one_smul] using (hasDerivAt_id u).smul_const d

theorem probability_line_cont_diff (n : WithTop ℕ∞) (p d : Potential) :
    ContDiff ℝ n (probabilityLine p d) := contDiff_const.add (contDiff_id.smul contDiff_const)

theorem probability_chord_lower {p₀ p₁ : Potential} {a u : ℝ}
    (h₀ : ∀ r i, a≤p₀ r i) (h₁ : ∀ r i, a≤p₁ r i) (hu : u∈Set.Icc (0 : ℝ) 1) :
    ∀ r i, a≤probabilityLine p₀ (p₁-p₀) u r i := by
  intro r i
  rw [probability_line_apply]
  change a≤p₀ r i+u*(p₁ r i-p₀ r i)
  have hleft := mul_nonneg (sub_nonneg.mpr hu.2) (sub_nonneg.mpr (h₀ r i))
  have hright := mul_nonneg hu.1 (sub_nonneg.mpr (h₁ r i))
  nlinarith

theorem probability_chord_upper {p₀ p₁ : Potential} {b u : ℝ}
    (h₀ : ∀ r i, p₀ r i≤b) (h₁ : ∀ r i, p₁ r i≤b) (hu : u∈Set.Icc (0 : ℝ) 1) :
    ∀ r i, probabilityLine p₀ (p₁-p₀) u r i≤b := by
  intro r i
  rw [probability_line_apply]
  change p₀ r i+u*(p₁ r i-p₀ r i)≤b
  have hleft := mul_nonneg (sub_nonneg.mpr hu.2) (sub_nonneg.mpr (h₀ r i))
  have hright := mul_nonneg hu.1 (sub_nonneg.mpr (h₁ r i))
  nlinarith

theorem probability_chord_mem {p₀ p₁ : Potential} (h₀ : p₀∈probabilityDomain)
    (h₁ : p₁∈probabilityDomain) {u : ℝ} (hu : u∈Set.Icc (0 : ℝ) 1) :
    probabilityLine p₀ (p₁-p₀) u∈probabilityDomain := by
  constructor
  · exact probability_chord_lower h₀.1 h₁.1 hu
  · intro r
    change (∑ i, (p₀ r i+u*(p₁ r i-p₀ r i)))=1
    rw [Finset.sum_add_distrib,← Finset.mul_sum,Finset.sum_sub_distrib,h₀.2 r,h₁.2 r]
    ring

theorem probability_domain_coordinate_upper {p : Potential} (hp : p∈probabilityDomain)
    (r : Fin 3) (i : Labels) : p r i≤1 := by
  calc
    p r i≤∑ j, p r j := Finset.single_le_sum (fun j _ => hp.1 r j) (Finset.mem_univ i)
    _=1 := hp.2 r

end DegreeSix.Tensor

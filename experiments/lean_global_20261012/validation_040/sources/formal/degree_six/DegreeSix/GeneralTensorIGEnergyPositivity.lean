import DegreeSix.GeneralTensorIGEnergyCoordinates

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology

theorem amplitude_dot_self_nonneg {m T : ℕ} (δ : Potential m T) :
    0 ≤ amplitudeDotGeneral δ δ := by
  exact Finset.sum_nonneg (fun t _ =>
    Finset.sum_nonneg (fun i _ => mul_self_nonneg (δ t i)))

theorem amplitude_dot_self_pos {m T : ℕ} (δ : Potential m T)
    (hδ : δ ≠ (fun _ _ => 0)) :
    0 < amplitudeDotGeneral δ δ := by
  have hex : ∃ t i, δ t i ≠ 0 := by
    by_contra! hzero
    apply hδ
    funext t i
    exact hzero t i
  obtain ⟨t, i, hi⟩ := hex
  have hterm : 0 < δ t i * δ t i := mul_self_pos.mpr hi
  have hinner : δ t i * δ t i ≤ ∑ j, δ t j * δ t j :=
    Finset.single_le_sum (fun j _ => mul_self_nonneg (δ t j))
      (Finset.mem_univ i)
  have houter : (∑ j, δ t j * δ t j) ≤ amplitudeDotGeneral δ δ :=
    Finset.single_le_sum
      (fun s _ => Finset.sum_nonneg (fun j _ => mul_self_nonneg (δ s j)))
      (Finset.mem_univ t)
  exact hterm.trans_le (hinner.trans houter)

/-- A zero forcing profile has exactly zero energy for every nonnegative
tensor. Vanishing cells and disconnected interaction support are allowed. -/
theorem ig_profile_energy_zero_profile {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (B : RealTensor m T)
    (hB : ∀ e, 0 ≤ B e) (c : ℝ) :
    igProfileEnergyGeneral B (fun _ _ => 0) c = 0 := by
  apply le_antisymm
  · unfold igProfileEnergyGeneral
    apply iSup_le
    intro x
    have hgraph := amplitude_graph_nonneg B hB x.1
    have hcoef : 0 ≤ (m : ℝ) / (2 * (T : ℝ)^2) := by positivity
    have htest : igProfileObjectiveGeneral B (fun _ _ => 0) c x.1 ≤ 0 := by
      simp only [igProfileObjectiveGeneral, amplitudeDotGeneral, zero_mul,
        Finset.sum_const_zero, mul_zero, zero_sub]
      exact neg_nonpos.mpr (mul_nonneg hcoef hgraph)
    exact_mod_cast htest
  · exact ig_profile_energy_nonneg hm hT B (fun _ _ => 0) c

/-- A concrete centered test has positive value whenever the centered
forcing profile is nonzero and c is positive. This does not assert finite
energy, a maximizing potential, or an invertible interaction graph. -/
theorem amplitude_energy_positive_test {m T : ℕ}
    (hm : 0 < m) (B : RealTensor m T) (hB : ∀ e, 0 ≤ B e)
    (δ : Potential m T) (hcenter : amplitudeCenteredGeneral δ)
    (hδ : δ ≠ (fun _ _ => 0)) (c : ℝ) (hc : 0 < c) :
    ∃ u : Potential m T, amplitudeCenteredGeneral u ∧
      0 < amplitudeEnergyObjectiveGeneral B δ c u := by
  let S : ℝ := amplitudeDotGeneral δ δ
  let Q : ℝ := amplitudeGraphGeneral B δ
  let a : ℝ := c*S/(Q+1)
  have hS : 0 < S := amplitude_dot_self_pos δ hδ
  have hQ : 0 ≤ Q := amplitude_graph_nonneg B hB δ
  have hden : 0 < Q+1 := by linarith
  have ha : 0 < a := div_pos (mul_pos hc hS) hden
  have hamul : a*(Q+1) = c*S := by
    dsimp [a]
    exact div_mul_cancel₀ (c*S) (ne_of_gt hden)
  let u : Potential m T := fun t i => (-a)*δ t i
  refine ⟨u, amplitude_centered_scale δ hcenter (-a), ?_⟩
  have heval : amplitudeEnergyObjectiveGeneral B δ c u =
      (a*(c*S) - a^2*Q/2)/(m : ℝ) := by
    dsimp [u]
    unfold amplitudeEnergyObjectiveGeneral
    rw [amplitude_dot_scale_right, amplitude_graph_scale]
    change -(c / (m : ℝ)) * (-a*S) - (-a)^2*Q/(2*(m : ℝ)) = _
    ring
  rw [heval]
  apply div_pos _ (by exact_mod_cast hm)
  have haQ : 0 ≤ a^2*Q := mul_nonneg (sq_nonneg a) hQ
  have ha2 : 0 < a^2 := sq_pos_of_pos ha
  nlinarith [congrArg (fun z : ℝ => a*z) hamul]

/-- Strict positivity of the extended IG energy for a nonzero centered
profile. The conclusion includes the possible value +infinity. -/
theorem ig_profile_energy_pos {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (B : RealTensor m T)
    (hB : ∀ e, 0 ≤ B e) (δ : Potential m T)
    (hcenter : amplitudeCenteredGeneral δ) (hδ : δ ≠ (fun _ _ => 0))
    (c : ℝ) (hc : 0 < c) :
    0 < igProfileEnergyGeneral B δ c := by
  obtain ⟨u, hu, hpos⟩ := amplitude_energy_positive_test hm B hB δ hcenter hδ c hc
  rw [ig_profile_energy_eq_amplitude_energy hm hT]
  have hreal : (0 : EReal) < (amplitudeEnergyObjectiveGeneral B δ c u : EReal) := by
    exact_mod_cast hpos
  exact hreal.trans_le (amplitude_energy_test_le B δ c u hu)

/-- Under the explicit physical assumptions, energy vanishes exactly at
the zero centered forcing profile, without any finiteness premise. -/
theorem ig_profile_energy_eq_zero_iff {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (B : RealTensor m T)
    (hB : ∀ e, 0 ≤ B e) (δ : Potential m T)
    (hcenter : amplitudeCenteredGeneral δ) (c : ℝ) (hc : 0 < c) :
    igProfileEnergyGeneral B δ c = 0 ↔ δ = (fun _ _ => 0) := by
  constructor
  · intro he
    by_contra hδ
    have hpos := ig_profile_energy_pos hm hT B hB δ hcenter hδ c hc
    rw [he] at hpos
    exact (lt_irrefl _ hpos)
  · intro hδ
    rw [hδ]
    exact ig_profile_energy_zero_profile hm hT B hB c

end DegreeSix.GeneralTensor

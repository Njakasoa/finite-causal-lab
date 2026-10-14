import DegreeSix.GeneralTensorIGRationalDensity
import DegreeSix.GeneralTensorIGSingularRegularization

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- Rational approximation inside the exact IG fiber transfers any real
upper bound on the extended energy by the factor 1/(1-ε). Every zero cell
is preserved. No connectivity or universal finite-energy claim is used. -/
theorem gh_ig_rational_energy_bound {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (high : Fin T → Fin m → Bool)
    (B : RealTensor m T) (hB : ghIGLimitFeasible m T r high B)
    (δ : Potential m T) (c L : ℝ)
    (henergy : igProfileEnergyGeneral B δ c ≤ (L : EReal))
    (ε : ℝ) (hε0 : 0 < ε) (hε1 : ε < 1) :
    ∃ C : RealTensor m T,
      ghIGLimitFeasible m T r high C ∧ igRationalTensor C ∧
      (∀ e, C e = 0 ↔ B e = 0) ∧
      (∀ e, |C e - B e| ≤ ε * B e) ∧
      igProfileEnergyGeneral C δ c ≤ ((L / (1-ε) : ℝ) : EReal) := by
  obtain ⟨C, hfeas, hrat, hzero, hclose⟩ :=
    gh_ig_rational_density_relative_approx high B hB ε hε0
  refine ⟨C, hfeas, hrat, hzero, hclose, ?_⟩
  apply ig_energy_quadratic_domination_bound hm hT (1-ε) (by linarith)
    B C δ c L _ henergy
  intro x _
  apply amplitude_graph_mono_scaled
  intro e
  have hh := (abs_le.1 (hclose e)).1
  nlinarith only [hh]

/-- For every positive additive energy tolerance, construct a rational
point in the exact fiber below L+τ. The actual zero support is unchanged. -/
theorem gh_ig_rational_energy_additive_approx {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (high : Fin T → Fin m → Bool)
    (B : RealTensor m T) (hB : ghIGLimitFeasible m T r high B)
    (δ : Potential m T) (c L : ℝ)
    (henergy : igProfileEnergyGeneral B δ c ≤ (L : EReal))
    (τ : ℝ) (hτ : 0 < τ) :
    ∃ C : RealTensor m T,
      ghIGLimitFeasible m T r high C ∧ igRationalTensor C ∧
      (∀ e, C e = 0 ↔ B e = 0) ∧
      igProfileEnergyGeneral C δ c ≤ ((L+τ : ℝ) : EReal) := by
  have hL : 0 ≤ L := EReal.coe_le_coe_iff.mp
    ((ig_profile_energy_nonneg hm hT B δ c).trans henergy)
  have hsum : 0 < L+τ := by linarith
  let ε : ℝ := τ / (2*(L+τ))
  have hε0 : 0 < ε := div_pos hτ (mul_pos (by norm_num) hsum)
  have hε1 : ε < 1 := by
    apply (div_lt_iff₀ (mul_pos (by norm_num : (0:ℝ)<2) hsum)).2
    nlinarith only [hL, hτ]
  have hmul : ε * (L+τ) = τ/2 := by
    dsimp [ε]
    field_simp
  have hbound : L/(1-ε) ≤ L+τ := by
    apply (div_le_iff₀ (by linarith : 0 < 1-ε)).2
    nlinarith only [hmul, hτ]
  obtain ⟨C, hfeas, hrat, hzero, _, hC⟩ :=
    gh_ig_rational_energy_bound hm hT high B hB δ c L henergy ε hε0 hε1
  exact ⟨C, hfeas, hrat, hzero, hC.trans (EReal.coe_le_coe_iff.mpr hbound)⟩

/-- Actual tensor convergence together with an asymptotically unit lower
cellwise bound forces convergence of the extended energy. The value +∞ is
included; -∞ is excluded by the existing zero-test lower bound. -/
theorem ig_energy_tendsto_of_cell_domination {α : Type*} {l : Filter α}
    {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (B : RealTensor m T) (C : α → RealTensor m T)
    (δ : Potential m T) (c : ℝ) (η : α → ℝ)
    (hC : Tendsto C l (𝓝 B)) (hη : Tendsto η l (𝓝 0))
    (hη1 : ∀ᶠ n in l, η n < 1)
    (hdom : ∀ᶠ n in l, ∀ e, (1-η n)*B e ≤ C n e) :
    Tendsto (fun n => igProfileEnergyGeneral (C n) δ c) l
      (𝓝 (igProfileEnergyGeneral B δ c)) := by
  generalize he : igProfileEnergyGeneral B δ c = E
  cases E using EReal.rec with
  | bot =>
      have hn := ig_profile_energy_nonneg hm hT B δ c
      rw [he] at hn
      simp at hn
  | coe L =>
      have hquot : Tendsto (fun n => L/(1-η n)) l (𝓝 L) := by
        have hc : ContinuousAt (fun u : ℝ => L/(1-u)) 0 := by
          fun_prop (disch := norm_num)
        convert hc.tendsto.comp hη using 1 <;> simp [Function.comp_def]
      have hupper : Tendsto (fun n => ((L/(1-η n):ℝ):EReal)) l (𝓝 (L:EReal)) :=
        continuous_coe_real_ereal.continuousAt.tendsto.comp hquot
      apply tendsto_order.mpr
      constructor
      · intro a ha
        have hlower := (ig_profile_energy_lowerSemicontinuous δ c) B a
          (show a < igProfileEnergyGeneral B δ c by rw [he]; exact ha)
        exact hC.eventually hlower
      · intro b hb
        have hu := hupper.eventually (gt_mem_nhds hb)
        filter_upwards [hη1, hdom, hu] with n hn hd hnb
        have hbound := ig_energy_quadratic_domination_bound hm hT
          (1-η n) (by linarith) B (C n) δ c L
          (fun x _ => amplitude_graph_mono_scaled (1-η n) B (C n) hd x) he.le
        exact hbound.trans_lt hnb
  | top =>
      apply tendsto_order.mpr
      constructor
      · intro a ha
        have hlower := (ig_profile_energy_lowerSemicontinuous δ c) B a
          (show a < igProfileEnergyGeneral B δ c by rw [he]; exact ha)
        exact hC.eventually hlower
      · intro b hb
        exact False.elim (not_lt_of_ge le_top hb)

/-- Every feasible real IG tensor has rational approximants in its exact
fiber and with its exact zero support, converging BOTH cellwise and in the
extended physical energy, including +∞. The explicit relative tolerance
is 1/(n+2), and no reference tensor or connectivity is assumed. -/
theorem gh_ig_rational_energy_density_sequence {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (high : Fin T → Fin m → Bool)
    (B : RealTensor m T) (hB : ghIGLimitFeasible m T r high B)
    (δ : Potential m T) (c : ℝ) :
    ∃ C : ℕ → RealTensor m T,
      (∀ n, ghIGLimitFeasible m T r high (C n)) ∧
      (∀ n, igRationalTensor (C n)) ∧
      (∀ n e, C n e = 0 ↔ B e = 0) ∧
      (∀ n e, |C n e - B e| ≤ (((n+2 : ℕ) : ℝ)⁻¹) * B e) ∧
      Tendsto C atTop (𝓝 B) ∧
      Tendsto (fun n => igProfileEnergyGeneral (C n) δ c) atTop
        (𝓝 (igProfileEnergyGeneral B δ c)) := by
  classical
  let η : ℕ → ℝ := fun n => ((n+2 : ℕ) : ℝ)⁻¹
  have hη0 (n : ℕ) : 0 < η n := by dsimp [η]; positivity
  have hη1 (n : ℕ) : η n < 1 := by
    dsimp [η]
    apply inv_lt_one_of_one_lt₀
    exact_mod_cast (by omega : 1 < n+2)
  have hη : Tendsto η atTop (𝓝 (0 : ℝ)) :=
    amplitude_inverse_natural_limit (fun n => n+2) (tendsto_add_atTop_nat 2)
  have hex (n : ℕ) := gh_ig_rational_density_relative_approx high B hB (η n) (hη0 n)
  choose C hfeas hrat hzero hclose using hex
  have hC : Tendsto C atTop (𝓝 B) := by
    apply tendsto_pi_nhds.mpr
    intro e
    have hbound : Tendsto (fun n => η n * B e) atTop (𝓝 (0 : ℝ)) := by
      simpa only [zero_mul] using hη.mul_const (B e)
    have habs : Tendsto (fun n => |C n e - B e|) atTop (𝓝 (0 : ℝ)) :=
      squeeze_zero (fun _ => abs_nonneg _) (fun n => hclose n e) hbound
    apply tendsto_iff_dist_tendsto_zero.mpr
    simpa only [Real.dist_eq] using habs
  refine ⟨C, hfeas, hrat, hzero, hclose, hC, ?_⟩
  apply ig_energy_tendsto_of_cell_domination hm hT B C δ c η hC hη
    (Eventually.of_forall hη1)
  exact Eventually.of_forall (fun n e => by
    have hh := (abs_le.1 (hclose n e)).1
    nlinarith only [hh])

end DegreeSix.GeneralTensor

#print axioms DegreeSix.GeneralTensor.gh_ig_rational_energy_bound
#print axioms DegreeSix.GeneralTensor.gh_ig_rational_energy_additive_approx
#print axioms DegreeSix.GeneralTensor.ig_energy_tendsto_of_cell_domination
#print axioms DegreeSix.GeneralTensor.gh_ig_rational_energy_density_sequence

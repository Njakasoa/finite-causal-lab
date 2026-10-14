import DegreeSix.GeneralTensorIGEnergyCoordinates
import DegreeSix.GeneralTensorMarginBalancing

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- The physical graph form is linear in its tensor argument. -/
theorem amplitude_graph_add {m T : ℕ} (B C : RealTensor m T)
    (x : Potential m T) :
    amplitudeGraphGeneral (fun e => B e + C e) x =
      amplitudeGraphGeneral B x + amplitudeGraphGeneral C x := by
  simp only [amplitudeGraphGeneral, add_mul, Finset.sum_add_distrib]
  ring

theorem amplitude_graph_smul {m T : ℕ} (a : ℝ) (B : RealTensor m T)
    (x : Potential m T) :
    amplitudeGraphGeneral (fun e => a * B e) x =
      a * amplitudeGraphGeneral B x := by
  simp only [amplitudeGraphGeneral, mul_assoc, ← Finset.mul_sum]
  ring

theorem amplitude_graph_mix {m T : ℕ} (η : ℝ) (B B₀ : RealTensor m T)
    (x : Potential m T) :
    amplitudeGraphGeneral (mixTensor η B B₀) x =
      (1 - η) * amplitudeGraphGeneral B x + η * amplitudeGraphGeneral B₀ x := by
  simp only [amplitudeGraphGeneral, mixTensor, add_mul, mul_assoc,
    Finset.sum_add_distrib, ← Finset.mul_sum]
  ring

/-- Cellwise domination passes to the graph form because every pair cost is
a sum of squares. No assumption on the signs of B or C is required. -/
theorem amplitude_graph_mono {m T : ℕ} (B C : RealTensor m T)
    (hBC : ∀ e, B e ≤ C e) (x : Potential m T) :
    amplitudeGraphGeneral B x ≤ amplitudeGraphGeneral C x := by
  unfold amplitudeGraphGeneral
  apply div_le_div_of_nonneg_right _ (by norm_num)
  apply Finset.sum_le_sum
  intro e _
  exact mul_le_mul_of_nonneg_right (hBC e)
    (Finset.sum_nonneg (fun i _ => Finset.sum_nonneg
      (fun j _ => sq_nonneg _)))

theorem amplitude_graph_mono_scaled {m T : ℕ} (a : ℝ)
    (B C : RealTensor m T) (hBC : ∀ e, a * B e ≤ C e)
    (x : Potential m T) :
    a * amplitudeGraphGeneral B x ≤ amplitudeGraphGeneral C x := by
  rw [← amplitude_graph_smul a B x]
  exact amplitude_graph_mono _ _ hBC x

/-- A lower quadratic bound on C yields the exact homothetic upper bound on
the physical objective. Centering is unnecessary for this pointwise step. -/
theorem ig_objective_quadratic_domination {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (a : ℝ) (ha : 0 < a)
    (B C : RealTensor m T) (δ : Potential m T) (c : ℝ)
    (x : Potential m T)
    (hgraph : a * amplitudeGraphGeneral B x ≤ amplitudeGraphGeneral C x) :
    igProfileObjectiveGeneral C δ c x ≤
      igProfileObjectiveGeneral B δ c (fun t i => a * x t i) / a := by
  have ha0 : a ≠ 0 := ne_of_gt ha
  have hT0 : (T : ℝ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hT)
  have hcoef : 0 ≤ (m : ℝ) / (2 * (T : ℝ)^2) := by positivity
  have hscaled := mul_le_mul_of_nonneg_left hgraph hcoef
  have hid :
      igProfileObjectiveGeneral B δ c (fun t i => a * x t i) / a =
        -(c / (T : ℝ)) * amplitudeDotGeneral δ x -
          (m : ℝ) / (2 * (T : ℝ)^2) *
            (a * amplitudeGraphGeneral B x) := by
    rw [igProfileObjectiveGeneral, amplitude_dot_scale_right,
      amplitude_graph_scale]
    field_simp [ha0, hT0]
    ring
  rw [hid]
  unfold igProfileObjectiveGeneral
  nlinarith only [hscaled]

/-- A real upper bound on the extended energy of B transfers to C. The
extended supremum itself is never divided by a real scalar. -/
theorem ig_energy_quadratic_domination_bound {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (a : ℝ) (ha : 0 < a)
    (B C : RealTensor m T) (δ : Potential m T) (c L : ℝ)
    (hgraph : ∀ x, amplitudeCenteredGeneral x →
      a * amplitudeGraphGeneral B x ≤ amplitudeGraphGeneral C x)
    (hfinite : igProfileEnergyGeneral B δ c ≤ (L : EReal)) :
    igProfileEnergyGeneral C δ c ≤ ((L / a : ℝ) : EReal) := by
  unfold igProfileEnergyGeneral
  apply iSup_le
  intro u
  have hpoint := ig_objective_quadratic_domination hm hT a ha B C δ c u.1
    (hgraph u.1 u.2)
  have hcenter := amplitude_centered_scale u.1 u.2 a
  have htest := ig_profile_energy_test_le B δ c
    (fun t i => a * u.1 t i) hcenter
  have hreal : igProfileObjectiveGeneral B δ c
      (fun t i => a * u.1 t i) ≤ L :=
    EReal.coe_le_coe_iff.mp (htest.trans hfinite)
  have hdiv : igProfileObjectiveGeneral B δ c
      (fun t i => a * u.1 t i) / a ≤ L / a :=
    div_le_div_of_nonneg_right hreal ha.le
  exact EReal.coe_le_coe_iff.mpr (hpoint.trans hdiv)

/-- Regularization by a nonnegative tensor has a finite real bound whenever
the starting extended energy does. No connectivity or inverse is assumed. -/
theorem ig_energy_mix_bound {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (η : ℝ)
    (hη0 : 0 ≤ η) (hη1 : η < 1)
    (B B₀ : RealTensor m T) (hB₀ : ∀ e, 0 ≤ B₀ e)
    (δ : Potential m T) (c L : ℝ)
    (hfinite : igProfileEnergyGeneral B δ c ≤ (L : EReal)) :
    igProfileEnergyGeneral (mixTensor η B B₀) δ c ≤
      ((L / (1 - η) : ℝ) : EReal) := by
  have ha : 0 < 1 - η := by linarith
  apply ig_energy_quadratic_domination_bound hm hT (1 - η) ha
    B (mixTensor η B B₀) δ c L _ hfinite
  intro x _
  rw [amplitude_graph_mix]
  have hQ₀ := amplitude_graph_nonneg B₀ hB₀ x
  nlinarith [mul_nonneg hη0 hQ₀]

end DegreeSix.GeneralTensor

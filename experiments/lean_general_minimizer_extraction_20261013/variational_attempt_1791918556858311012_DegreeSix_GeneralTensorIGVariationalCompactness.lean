import DegreeSix.GeneralTensorMinimizerExtractionData
import Mathlib.Topology.Semicontinuity.Basic
import Mathlib.Topology.Instances.EReal.Lemmas

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter
open DegreeSix.GeneralPopulation.IG

theorem gh_ig_layer_margin_continuous {m T : ℕ}
    (high : Fin T → Fin m → Bool) (k : ℕ) (t : Fin T) (i : Fin m) :
    Continuous (fun B : RealTensor m T => rowLayerMargin B high k t i) := by
  unfold rowLayerMargin
  apply continuous_finsetSum
  intro e _
  by_cases hk : rowHighCount high e = k
  · by_cases he : e t = i
    · simpa only [hk, he, ite_true] using
        (continuous_apply e : Continuous (fun B : RealTensor m T => B e))
    · simpa only [hk, he, ite_true, ite_false] using
        (continuous_const : Continuous (fun _ : RealTensor m T => (0 : ℝ)))
  · simpa only [hk, ite_false] using
      (continuous_const : Continuous (fun _ : RealTensor m T => (0 : ℝ)))

theorem gh_ig_limit_feasible_closed (m T r : ℕ)
    (high : Fin T → Fin m → Bool) :
    IsClosed {B : RealTensor m T | ghIGLimitFeasible m T r high B} := by
  unfold ghIGLimitFeasible
  simp only [Set.ofPred_and, Set.ofPred_forall]
  refine (isClosed_iInter (fun e => isClosed_le continuous_const
    (continuous_apply e))).inter
    ((isClosed_eq mass_continuous continuous_const).inter ?_)
  refine (isClosed_iInter (fun t => isClosed_iInter (fun i =>
    isClosed_eq (margin_continuous t i) continuous_const))).inter ?_
  refine (isClosed_iInter (fun e => isClosed_iInter (fun _ =>
    isClosed_iInter (fun _ => isClosed_eq (continuous_apply e)
      continuous_const)))).inter ?_
  exact isClosed_iInter (fun t => isClosed_iInter (fun i =>
    isClosed_eq (gh_ig_layer_margin_continuous high (layerIndex m T r) t i)
      continuous_const))

theorem gh_ig_limit_feasible_compact (m T r : ℕ)
    (high : Fin T → Fin m → Bool) :
    IsCompact {B : RealTensor m T | ghIGLimitFeasible m T r high B} := by
  apply (isCompact_Icc (a := (0 : RealTensor m T))
    (b := fun _ => (m : ℝ))).of_isClosed_subset
    (gh_ig_limit_feasible_closed m T r high)
  intro B hB
  refine ⟨hB.1, fun e => ?_⟩
  rw [← hB.2.1]
  exact Finset.single_le_sum (fun j _ => hB.1 j) (Finset.mem_univ e)

/-- For each fixed physical test, the energy objective is continuous jointly
in every tensor cell and every centered-profile coordinate. -/
theorem ig_profile_objective_joint_continuous {m T : ℕ}
    (c : ℝ) (x : Potential m T) :
    Continuous (fun z : RealTensor m T × Potential m T =>
      igProfileObjectiveGeneral z.1 z.2 c x) := by
  unfold igProfileObjectiveGeneral amplitudeDotGeneral amplitudeGraphGeneral
  fun_prop

/-- A supremum of the real continuous test objectives is lower semicontinuous
as an EReal-valued function, including the value +infinity. -/
theorem ig_profile_energy_joint_lowerSemicontinuous {m T : ℕ} (c : ℝ) :
    LowerSemicontinuous (fun z : RealTensor m T × Potential m T =>
      igProfileEnergyGeneral z.1 z.2 c) := by
  unfold igProfileEnergyGeneral
  apply lowerSemicontinuous_iSup
  intro x
  exact (continuous_coe_real_ereal.comp
    (ig_profile_objective_joint_continuous c x.1)).lowerSemicontinuous

theorem ig_profile_energy_lowerSemicontinuous {m T : ℕ}
    (δ : Potential m T) (c : ℝ) :
    LowerSemicontinuous (fun B : RealTensor m T => igProfileEnergyGeneral B δ c) := by
  unfold igProfileEnergyGeneral
  apply lowerSemicontinuous_iSup
  intro x
  have hc : Continuous (fun B : RealTensor m T =>
      igProfileObjectiveGeneral B δ c x.1) :=
    (ig_profile_objective_joint_continuous c x.1).comp
      (continuous_id.prodMk continuous_const)
  exact (continuous_coe_real_ereal.comp hc).lowerSemicontinuous

/-- This minimum exists on every nonempty fixed-orientation feasible set.
It may initially be +infinity; no finite candidate is hidden in the premise. -/
theorem gh_ig_energy_minimizer_exists {m T r : ℕ}
    (high : Fin T → Fin m → Bool) (δ : Potential m T) (c : ℝ)
    (hne : ∃ B : RealTensor m T, ghIGLimitFeasible m T r high B) :
    ∃ B : RealTensor m T, ghIGLimitFeasible m T r high B ∧
      ∀ C : RealTensor m T, ghIGLimitFeasible m T r high C →
        igProfileEnergyGeneral B δ c ≤ igProfileEnergyGeneral C δ c := by
  obtain ⟨B, hB, hmin⟩ :=
    LowerSemicontinuousOn.exists_isMinOn hne
      (gh_ig_limit_feasible_compact m T r high)
      ((ig_profile_energy_lowerSemicontinuous δ c).lowerSemicontinuousOn _)
  exact ⟨B, hB, hmin⟩

/-- One actual finite-energy feasible candidate gives an attained finite
upper bound; singular or disconnected minimizers remain allowed. -/
theorem gh_ig_finite_energy_minimizer {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T)
    (high : Fin T → Fin m → Bool) (δ : Potential m T) (c L : ℝ)
    (C : RealTensor m T) (hC : ghIGLimitFeasible m T r high C)
    (hfinite : igProfileEnergyGeneral C δ c ≤ (L : EReal)) :
    ∃ B : RealTensor m T, ghIGLimitFeasible m T r high B ∧
      0 ≤ igProfileEnergyGeneral B δ c ∧
      igProfileEnergyGeneral B δ c ≤ (L : EReal) ∧
      ∀ D : RealTensor m T, ghIGLimitFeasible m T r high D →
        igProfileEnergyGeneral B δ c ≤ igProfileEnergyGeneral D δ c := by
  obtain ⟨B, hB, hmin⟩ := gh_ig_energy_minimizer_exists high δ c ⟨C, hC⟩
  exact ⟨B, hB, ig_profile_energy_nonneg hm hT B δ c,
    (hmin C hC).trans hfinite, hmin⟩

end DegreeSix.GeneralTensor

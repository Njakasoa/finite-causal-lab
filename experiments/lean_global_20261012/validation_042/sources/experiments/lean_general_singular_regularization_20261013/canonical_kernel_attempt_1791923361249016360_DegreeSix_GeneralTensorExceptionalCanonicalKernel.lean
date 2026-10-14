import DegreeSix.GeneralTensorExceptionalKernelCounterexample
import DegreeSix.GeneralTensorIGRationalRecovery

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor.ExceptionalKernel
open scoped BigOperators
open DegreeSix.GeneralTensor
open DegreeSix.GeneralPopulation.IG

/-- The mode-independent high set underlying the exceptional witness. -/
def high0 : Fin 4 → Bool := high 0

def canonicalReference : RealTensor 4 2 :=
  igCanonicalReference (T := 2) 2 high0

private theorem canonical_layer_card :
    (layerCells (T := 2) high0 1).card = 8 := by decide

private theorem canonical_count (e : Cell 4 2) :
    highCount high0 e = rowHighCount high e := by
  change highCount high0 e = rowHighCount (fun _ => high0) e
  exact (ig_row_high_count_constant high0 e).symm

/-- Four units spread uniformly over eight cross cells. -/
theorem canonical_reference_cell (e : Cell 4 2) :
    canonicalReference e =
      if rowHighCount high e = 1 then (1/2 : ℝ) else 0 := by
  have hc := canonical_layer_card
  have he := canonical_count e
  simp [canonicalReference, igCanonicalReference, constantTwoLayer,
    constantLayer, layerIndex, layerRemainder, hc, ← he]
  split_ifs <;> norm_num

theorem canonical_reference_feasible :
    ghIGLimitFeasible 4 2 2 high canonicalReference := by
  have hh : highSize high0 = 2 := by
    simpa [high0] using high_size (0 : Fin 2)
  obtain ⟨hnonneg, hsupport, hmass, hmargin, hdegree⟩ :=
    ig_canonical_reference_data (m := 4) (T := 2) (r := 2)
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) high0 hh
  have hfun : (fun _ : Fin 2 => high0) = high := by
    funext t i
    rfl
  rw [hfun] at hsupport hdegree
  exact ⟨hnonneg, hmass, hmargin, (by simpa [canonicalReference] using hsupport),
    (by simpa [canonicalReference] using hdegree)⟩

private theorem fin2_univ : (Finset.univ : Finset (Fin 2)) = {0, 1} := by decide

private theorem cell_eta (e : Cell 4 2) : e = cell (e 0) (e 1) := by
  funext t
  fin_cases t <;> simp [cell]

private theorem component_pair_cell (i j : Fin 4)
    (h : rowHighCount high (cell i j) = 1) :
    orderedPairEnergy (fun t => componentKernel t (cell i j t)) = 0 := by
  have hc : rowHighCount high (cell i j) =
      (if high 0 i = true then 1 else 0) +
        (if high 1 j = true then 1 else 0) := by
    simp [rowHighCount, fin2_univ, cell]
  rw [hc] at h
  by_cases hi : high 0 i = true <;> by_cases hj : high 1 j = true <;>
    simp [hi, hj] at h ⊢
  all_goals norm_num [componentKernel, orderedPairEnergy, fin2_univ, cell, hi, hj]

private theorem contrast_pair_cell (i j : Fin 4)
    (h : rowHighCount high (cell i j) = 1) :
    orderedPairEnergy (fun t => uniformHighContrast t (cell i j t)) = 2 := by
  have hc : rowHighCount high (cell i j) =
      (if high 0 i = true then 1 else 0) +
        (if high 1 j = true then 1 else 0) := by
    simp [rowHighCount, fin2_univ, cell]
  rw [hc] at h
  by_cases hi : high 0 i = true <;> by_cases hj : high 1 j = true <;>
    simp [hi, hj] at h ⊢
  all_goals norm_num [uniformHighContrast, orderedPairEnergy, fin2_univ, cell, hi, hj]

private theorem component_pair_cross (e : Cell 4 2)
    (h : rowHighCount high e = 1) :
    orderedPairEnergy (fun t => componentKernel t (e t)) = 0 := by
  have he : rowHighCount high (cell (e 0) (e 1)) = 1 := by
    rw [← cell_eta e]
    exact h
  have hv := component_pair_cell (e 0) (e 1) he
  simpa only [← cell_eta e] using hv

private theorem contrast_pair_cross (e : Cell 4 2)
    (h : rowHighCount high e = 1) :
    orderedPairEnergy (fun t => uniformHighContrast t (e t)) = 2 := by
  have he : rowHighCount high (cell (e 0) (e 1)) = 1 := by
    rw [← cell_eta e]
    exact h
  have hv := contrast_pair_cell (e 0) (e 1) he
  simpa only [← cell_eta e] using hv

theorem canonical_component_kernel_zero :
    amplitudeGraphGeneral canonicalReference componentKernel = 0 := by
  unfold amplitudeGraphGeneral
  have hz (e : Cell 4 2) :
      canonicalReference e * orderedPairEnergy
        (fun t => componentKernel t (e t)) = 0 := by
    rw [canonical_reference_cell]
    by_cases h : rowHighCount high e = 1
    · simp [h, component_pair_cross e h]
    · simp [h]
  simp [hz]

theorem canonical_uniform_contrast_energy :
    amplitudeGraphGeneral canonicalReference uniformHighContrast = 4 := by
  have hm : mass canonicalReference = 4 := canonical_reference_feasible.2.1
  unfold amplitudeGraphGeneral
  have hs : (∑ e, canonicalReference e * orderedPairEnergy
      (fun t => uniformHighContrast t (e t))) =
      ∑ e, canonicalReference e * 2 := by
    apply Finset.sum_congr rfl
    intro e _
    rw [canonical_reference_cell]
    by_cases h : rowHighCount high e = 1
    · simp [h, contrast_pair_cross e h]
    · simp [h]
  rw [hs, ← Finset.sum_mul]
  change mass canonicalReference * 2 / 2 = 4
  rw [hm]
  ring

/-- The canonical full cross-layer reference and the sparse singular coupling
are distinct objects in the exceptional example.  The natural tensor is an
actual GH-structured seed at `q = 16`; no minimizing claim is made for it. -/
theorem canonical_exceptional_kernel_witness :
    (∀ e : Cell 4 2, canonicalReference e =
      if rowHighCount high e = 1 then (1/2 : ℝ) else 0) ∧
    ghIGLimitFeasible 4 2 2 high canonicalReference ∧
    amplitudeGraphGeneral canonicalReference componentKernel = 0 ∧
    amplitudeGraphGeneral canonicalReference uniformHighContrast = 4 ∧
    amplitudeDotGeneral δ componentKernel = 0 ∧
    (∃ A : IntegerTensor 4 2,
      A ∈ integerDomain 4 2 16 2 ∧
      ghMinimizerStructure 4 2 2 16 A high ∧
      ∀ t i, centeredLayerDeviation 2 16 A high t i = δ t i) ∧
    ghIGLimitFeasible 4 2 2 high B ∧
    igProfileEnergyGeneral B δ (scalarRootSlope 4 2 2) = ⊤ := by
  refine ⟨canonical_reference_cell, canonical_reference_feasible,
    canonical_component_kernel_zero, canonical_uniform_contrast_energy,
    delta_dot_component_kernel_zero, ?_, B_ig_feasible,
    energy_top_actual_slope⟩
  exact ⟨A16, A16_domain, A16_structure, A16_profile⟩

end DegreeSix.GeneralTensor.ExceptionalKernel

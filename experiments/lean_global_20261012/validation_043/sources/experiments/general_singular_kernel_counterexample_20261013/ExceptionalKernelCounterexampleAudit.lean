import DegreeSix.GeneralTensorIGEnergyCoordinates
import DegreeSix.GeneralTensorMinimizerExtractionData

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor.ExceptionalKernel
open scoped BigOperators
open DegreeSix.GeneralTensor
open DegreeSix.GeneralPopulation.IG

def cell (i j : Fin 4) : Cell 4 2 := fun t => if t = 0 then i else j

def high (_t : Fin 2) (i : Fin 4) : Bool := decide (i.val < 2)

def B : RealTensor 4 2 := fun e =>
  (if e = cell 0 2 then 1 else 0) +
  (if e = cell 1 3 then 1 else 0) +
  (if e = cell 2 0 then 1 else 0) +
  (if e = cell 3 1 then 1 else 0)

def δ : Potential 4 2 := fun _ i =>
  if i = 0 then 1 else if i = 1 then -1 else 0

def x : Potential 4 2 := fun t i =>
  if t = 0 then
    (if i = 0 then -1 else if i = 1 then 1 else 0)
  else
    (if i = 2 then -1 else if i = 3 then 1 else 0)

def uniformHighContrast : Potential 4 2 := fun t i =>
  if high t i = true then (1/2 : ℝ) else -(1/2 : ℝ)

/-- The actual two-component direction of the full-layer reference B0. -/
def componentKernel : Potential 4 2 := fun t i =>
  if t = 0 then
    (if high t i = true then (1 : ℝ) else -1)
  else
    (if high t i = true then (-1 : ℝ) else 1)

private theorem fin2_univ : (Finset.univ : Finset (Fin 2)) = {0, 1} := by decide
private theorem fin4_univ : (Finset.univ : Finset (Fin 4)) = {0, 1, 2, 3} := by decide

theorem x_centered : amplitudeCenteredGeneral x := by
  intro t
  fin_cases t <;>
    norm_num [x, fin4_univ]

theorem δ_centered : amplitudeCenteredGeneral δ := by
  intro t
  norm_num [δ, fin4_univ]

theorem B_nonneg : ∀ e, 0 ≤ B e := by
  intro e
  unfold B
  split_ifs <;> norm_num

private theorem sum_B (f : Cell 4 2 → ℝ) :
    (∑ e, B e * f e) =
      f (cell 0 2) + f (cell 1 3) + f (cell 2 0) + f (cell 3 1) := by
  simp [B, add_mul, Finset.sum_add_distrib]

theorem B_mass : mass B = 4 := by
  have h := sum_B (fun _ => (1 : ℝ))
  norm_num at h
  simpa [mass] using h

theorem B_margins (t : Fin 2) (i : Fin 4) : margin B t i = 1 := by
  have h : margin B t i = ∑ e, B e * (if e t = i then 1 else 0) := by
    unfold margin
    apply Finset.sum_congr rfl
    intro e _
    by_cases he : e t = i <;> simp [he]
  rw [h, sum_B]
  fin_cases t <;> fin_cases i <;> norm_num [cell]

private theorem atom_counts :
    rowHighCount high (cell 0 2) = 1 ∧
    rowHighCount high (cell 1 3) = 1 ∧
    rowHighCount high (cell 2 0) = 1 ∧
    rowHighCount high (cell 3 1) = 1 := by decide

theorem B_lower_degrees (t : Fin 2) (i : Fin 4) :
    rowLayerMargin B high 1 t i = 1 := by
  have h : rowLayerMargin B high 1 t i =
      ∑ e, B e * (if rowHighCount high e = 1 then
        (if e t = i then 1 else 0) else 0) := by
    unfold rowLayerMargin
    apply Finset.sum_congr rfl
    intro e _
    by_cases hc : rowHighCount high e = 1 <;>
      by_cases he : e t = i <;> simp [hc, he]
  rw [h, sum_B]
  rcases atom_counts with ⟨h02, h13, h20, h31⟩
  simp only [h02, h13, h20, h31, ite_true]
  fin_cases t <;> fin_cases i <;> norm_num [cell]

theorem B_support (e : Cell 4 2)
    (h0 : rowHighCount high e ≠ layerIndex 4 2 2)
    (_h1 : rowHighCount high e ≠ layerIndex 4 2 2 + 1) : B e = 0 := by
  have hcount : rowHighCount high e ≠ 1 := by
    simpa [layerIndex] using h0
  rcases atom_counts with ⟨h02, h13, h20, h31⟩
  have he02 : e ≠ cell 0 2 := by
    intro he; subst e; exact hcount h02
  have he13 : e ≠ cell 1 3 := by
    intro he; subst e; exact hcount h13
  have he20 : e ≠ cell 2 0 := by
    intro he; subst e; exact hcount h20
  have he31 : e ≠ cell 3 1 := by
    intro he; subst e; exact hcount h31
  simp [B, he02, he13, he20, he31]

theorem B_ig_feasible : ghIGLimitFeasible 4 2 2 high B := by
  refine ⟨B_nonneg, B_mass, B_margins, B_support, ?_⟩
  intro t i
  rw [show layerIndex 4 2 2 = 1 by norm_num [layerIndex], B_lower_degrees]
  fin_cases i <;> norm_num [igLowerDegreeSlope, layerIndex, layerRemainder, high]

/-- One natural GH-structured witness at q=16; no minimizer claim is made. -/
def A16 : IntegerTensor 4 2 := fun e =>
  (if e = cell 0 2 then 16 else 0) +
  (if e = cell 0 3 then 1 else 0) +
  (if e = cell 1 1 then 2 else 0) +
  (if e = cell 1 3 then 15 else 0) +
  (if e = cell 2 0 then 16 else 0) +
  (if e = cell 3 0 then 1 else 0) +
  (if e = cell 3 1 then 15 else 0)

private theorem sum_A16 (f : Cell 4 2 → ℕ) :
    (∑ e, A16 e * f e) =
      16*f (cell 0 2) + f (cell 0 3) + 2*f (cell 1 1) +
      15*f (cell 1 3) + 16*f (cell 2 0) + f (cell 3 0) +
      15*f (cell 3 1) := by
  simp [A16, add_mul, Finset.sum_add_distrib]

theorem A16_domain : A16 ∈ integerDomain 4 2 16 2 := by
  change (∑ e, A16 e) = 4*16+2
  have h := sum_A16 (fun _ => 1)
  norm_num at h ⊢
  exact h

theorem A16_margins (t : Fin 2) (i : Fin 4) :
    naturalMargin A16 t i = if high t i = true then 17 else 16 := by
  have h : naturalMargin A16 t i =
      ∑ e, A16 e * (if e t = i then 1 else 0) := by
    unfold naturalMargin
    apply Finset.sum_congr rfl
    intro e _
    by_cases he : e t = i <;> simp [he]
  rw [h, sum_A16]
  fin_cases t <;> fin_cases i <;> norm_num [cell, high]

private theorem A16_atom_counts :
    rowHighCount high (cell 0 2) = 1 ∧
    rowHighCount high (cell 0 3) = 1 ∧
    rowHighCount high (cell 1 1) = 2 ∧
    rowHighCount high (cell 1 3) = 1 ∧
    rowHighCount high (cell 2 0) = 1 ∧
    rowHighCount high (cell 3 0) = 1 ∧
    rowHighCount high (cell 3 1) = 1 := by decide

theorem A16_lower_degrees (t : Fin 2) (i : Fin 4) :
    naturalRowLayerMargin A16 high 1 t i =
      if i = 0 then 17 else if i = 1 then 15 else 16 := by
  have h : naturalRowLayerMargin A16 high 1 t i =
      ∑ e, A16 e * (if rowHighCount high e = 1 then
        (if e t = i then 1 else 0) else 0) := by
    unfold naturalRowLayerMargin
    apply Finset.sum_congr rfl
    intro e _
    by_cases hc : rowHighCount high e = 1 <;>
      by_cases he : e t = i <;> simp [hc, he]
  rw [h, sum_A16]
  rcases A16_atom_counts with ⟨h02, h03, h11, h13, h20, h30, h31⟩
  simp only [h02, h03, h13, h20, h30, h31, h11, ite_true]
  fin_cases t <;> fin_cases i <;> norm_num [cell]

theorem high_size (t : Fin 2) : highSize (high t) = 2 := by
  fin_cases t <;> decide

theorem A16_support (e : Cell 4 2)
    (h0 : rowHighCount high e ≠ finiteGHK 4 2 2 16)
    (h1 : rowHighCount high e ≠ finiteGHK 4 2 2 16 + 1) :
    A16 e = 0 := by
  have hk : finiteGHK 4 2 2 16 = 1 := by decide
  rw [hk] at h0 h1
  rcases A16_atom_counts with ⟨h02, h03, h11, h13, h20, h30, h31⟩
  have he02 : e ≠ cell 0 2 := by intro he; subst e; exact h0 h02
  have he03 : e ≠ cell 0 3 := by intro he; subst e; exact h0 h03
  have he11 : e ≠ cell 1 1 := by intro he; subst e; exact h1 h11
  have he13 : e ≠ cell 1 3 := by intro he; subst e; exact h0 h13
  have he20 : e ≠ cell 2 0 := by intro he; subst e; exact h0 h20
  have he30 : e ≠ cell 3 0 := by intro he; subst e; exact h0 h30
  have he31 : e ≠ cell 3 1 := by intro he; subst e; exact h0 h31
  simp [A16, he02, he03, he11, he13, he20, he30, he31]

theorem A16_structure : ghMinimizerStructure 4 2 2 16 A16 high := by
  refine ⟨high_size, ?_, A16_support⟩
  intro t i
  simpa [high] using A16_margins t i

theorem A16_profile (t : Fin 2) (i : Fin 4) :
    centeredLayerDeviation 2 16 A16 high t i = δ t i := by
  have hk : finiteGHK 4 2 2 16 = 1 := by decide
  have ha : finiteGHA 4 2 2 16 = 64 := by decide
  unfold centeredLayerDeviation
  rw [integer_to_real_row_layer_margin, hk, A16_lower_degrees]
  fin_cases i <;>
    norm_num [ghLowerLayerDegree, hk, ha, δ, high]

theorem delta_dot_x : amplitudeDotGeneral δ x = -2 := by
  norm_num [amplitudeDotGeneral, δ, x, fin2_univ, fin4_univ]

theorem delta_dot_uniform_contrast_zero :
    amplitudeDotGeneral δ uniformHighContrast = 0 := by
  norm_num [amplitudeDotGeneral, δ, uniformHighContrast, high,
    fin2_univ, fin4_univ]

theorem component_kernel_centered : amplitudeCenteredGeneral componentKernel := by
  intro t
  fin_cases t <;> norm_num [componentKernel, high, fin4_univ]

theorem delta_dot_component_kernel_zero :
    amplitudeDotGeneral δ componentKernel = 0 := by
  norm_num [amplitudeDotGeneral, δ, componentKernel, high,
    fin2_univ, fin4_univ]

theorem graph_B_component_kernel_zero :
    amplitudeGraphGeneral B componentKernel = 0 := by
  unfold amplitudeGraphGeneral
  rw [sum_B]
  norm_num [orderedPairEnergy, componentKernel, high, cell, fin2_univ]

theorem scalar_root_slope : scalarRootSlope 4 2 2 = 1/2 := by
  norm_num [scalarRootSlope, scalarFirstDerivative, scalarVariance,
    scalarVarianceNumerator, layerIndex, layerRemainder]

theorem graph_B_x_zero : amplitudeGraphGeneral B x = 0 := by
  unfold amplitudeGraphGeneral
  have hz (e : Cell 4 2) : B e * orderedPairEnergy (fun t => x t (e t)) = 0 := by
    by_cases h02 : e = cell 0 2
    · subst e
      norm_num [B, orderedPairEnergy, x, cell, fin2_univ]
    by_cases h13 : e = cell 1 3
    · subst e
      norm_num [B, orderedPairEnergy, x, cell, fin2_univ]
    by_cases h20 : e = cell 2 0
    · subst e
      norm_num [B, orderedPairEnergy, x, cell, fin2_univ]
    by_cases h31 : e = cell 3 1
    · subst e
      norm_num [B, orderedPairEnergy, x, cell, fin2_univ]
    simp [B, h02, h13, h20, h31]
  simp [hz]

theorem objective_scale (a : ℝ) :
    igProfileObjectiveGeneral B δ (1/2) (fun t i => a * x t i) =
      a/2 := by
  rw [igProfileObjectiveGeneral, amplitude_dot_scale_right,
    amplitude_graph_scale, delta_dot_x, graph_B_x_zero]
  ring

theorem energy_top : igProfileEnergyGeneral B δ (1/2) = ⊤ := by
  rw [EReal.eq_top_iff_forall_lt]
  intro y
  let a : ℝ := 2 * (y + 1)
  have hcenter : amplitudeCenteredGeneral (fun t i => a * x t i) :=
    amplitude_centered_scale x x_centered a
  have htest := ig_profile_energy_test_le B δ (1/2)
    (fun t i => a * x t i) hcenter
  rw [objective_scale] at htest
  have ha : a / 2 = y + 1 := by dsimp [a]; ring
  rw [ha] at htest
  exact lt_of_lt_of_le (EReal.coe_lt_coe_iff.mpr (by linarith)) htest

theorem energy_top_actual_slope :
    igProfileEnergyGeneral B δ (scalarRootSlope 4 2 2) = ⊤ := by
  rw [scalar_root_slope]
  exact energy_top

/-- A genuine natural GH seed profile and an IG-feasible singular coupling
whose physical extended energy is infinite. The seed is not asserted to
minimize the tensor norm. -/
theorem exceptional_finiteness_counterexample :
    ∃ (A : IntegerTensor 4 2) (C : RealTensor 4 2) (profile : Potential 4 2),
      A ∈ integerDomain 4 2 16 2 ∧
      ghMinimizerStructure 4 2 2 16 A high ∧
      (∀ t i, centeredLayerDeviation 2 16 A high t i = profile t i) ∧
      ghIGLimitFeasible 4 2 2 high C ∧
      amplitudeCenteredGeneral profile ∧
      igProfileEnergyGeneral C profile (scalarRootSlope 4 2 2) = ⊤ := by
  exact ⟨A16, B, δ, A16_domain, A16_structure, A16_profile,
    B_ig_feasible, δ_centered, energy_top_actual_slope⟩

end DegreeSix.GeneralTensor.ExceptionalKernel

#print axioms DegreeSix.GeneralTensor.ExceptionalKernel.B_ig_feasible
#print axioms DegreeSix.GeneralTensor.ExceptionalKernel.A16_structure
#print axioms DegreeSix.GeneralTensor.ExceptionalKernel.A16_profile
#print axioms DegreeSix.GeneralTensor.ExceptionalKernel.delta_dot_component_kernel_zero
#print axioms DegreeSix.GeneralTensor.ExceptionalKernel.scalar_root_slope
#print axioms DegreeSix.GeneralTensor.ExceptionalKernel.objective_scale
#print axioms DegreeSix.GeneralTensor.ExceptionalKernel.energy_top_actual_slope
#print axioms DegreeSix.GeneralTensor.ExceptionalKernel.exceptional_finiteness_counterexample

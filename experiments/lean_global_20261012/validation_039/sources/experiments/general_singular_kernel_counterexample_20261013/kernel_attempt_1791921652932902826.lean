import DegreeSix.GeneralTensorIGEnergyCoordinates
import DegreeSix.GeneralTensorMinimizerExtractionData

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor.ExceptionalKernel
open scoped BigOperators
open DegreeSix.GeneralTensor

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

theorem x_centered : amplitudeCenteredGeneral x := by
  intro t
  fin_cases t <;>
    norm_num [x, Fin.sum_univ_succ]

theorem δ_centered : amplitudeCenteredGeneral δ := by
  intro t
  norm_num [δ, Fin.sum_univ_succ]

theorem B_nonneg : ∀ e, 0 ≤ B e := by
  intro e
  unfold B
  split_ifs <;> norm_num

theorem delta_dot_x : amplitudeDotGeneral δ x = -2 := by
  norm_num [amplitudeDotGeneral, δ, x, Fin.sum_univ_succ]

theorem graph_B_x_zero : amplitudeGraphGeneral B x = 0 := by
  simp [amplitudeGraphGeneral, B, Finset.sum_add_distrib,
    Finset.sum_ite_eq', cell, orderedPairEnergy, x, Fin.sum_univ_succ]

theorem objective_scale (n : ℕ) :
    igProfileObjectiveGeneral B δ (1/2) (fun t i => (n : ℝ) * x t i) =
      (n : ℝ)/2 := by
  rw [igProfileObjectiveGeneral, amplitude_dot_scale_right,
    amplitude_graph_scale, delta_dot_x, graph_B_x_zero]
  ring

end DegreeSix.GeneralTensor.ExceptionalKernel

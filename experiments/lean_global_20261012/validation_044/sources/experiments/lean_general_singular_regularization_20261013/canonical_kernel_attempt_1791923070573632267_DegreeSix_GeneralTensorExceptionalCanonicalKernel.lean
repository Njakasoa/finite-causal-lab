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

end DegreeSix.GeneralTensor.ExceptionalKernel

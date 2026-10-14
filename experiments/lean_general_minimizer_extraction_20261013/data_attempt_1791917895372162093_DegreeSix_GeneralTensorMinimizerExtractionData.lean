import DegreeSix.GeneralTensorFiniteLayerProfiles
import DegreeSix.GeneralTensorGHLimitLayerData
import DegreeSix.GeneralTensorGHSingularIGLiminf

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter
open DegreeSix.GeneralPopulation.IG

/-- Exact eventual structure, with independently oriented high labels in
all modes. The orientation is a datum, not a symmetry premise on A. -/
def ghMinimizerStructure (m T r q : ℕ) (A : IntegerTensor m T)
    (high : Fin T → Fin m → Bool) : Prop :=
  (∀ t, highSize (high t) = r) ∧
  (∀ t i, naturalMargin A t i = if high t i = true then q+1 else q) ∧
  (∀ e, rowHighCount high e ≠ finiteGHK m T r q →
    rowHighCount high e ≠ finiteGHK m T r q+1 → A e = 0)

def ghNormalizedIntegerTensor {m T : ℕ} (q : ℕ)
    (A : IntegerTensor m T) : RealTensor m T :=
  fun e => (A e : ℝ)/(q : ℝ)

def ghScaledIntegerGap (m T r q : ℕ) : ℝ :=
  (q : ℝ)^3 * (integerMinimum m T q r - relaxedMinimum m T q r)

/-- All closed IG constraints, including zero cells and disconnected support. -/
def ghIGLimitFeasible (m T r : ℕ) (high : Fin T → Fin m → Bool)
    (B : RealTensor m T) : Prop :=
  (∀ e, 0 ≤ B e) ∧ mass B = (m : ℝ) ∧
  (∀ t i, margin B t i = 1) ∧
  (∀ e, rowHighCount high e ≠ layerIndex m T r →
    rowHighCount high e ≠ layerIndex m T r+1 → B e = 0) ∧
  (∀ t i, rowLayerMargin B high (layerIndex m T r) t i =
    igLowerDegreeSlope m T r high t i)

end DegreeSix.GeneralTensor

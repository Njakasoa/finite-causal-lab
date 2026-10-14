import DegreeSix.GeneralCPProfiles
import DegreeSix.GeneralPopulationLabeled
import DegreeSix.GeneralPopulationExchange

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.PBFeasible
open scoped BigOperators
open DegreeSix.GeneralPopulation.IG
open DegreeSix.GeneralPopulation.Labeled
open DegreeSix.GeneralCP

/-- The actual two central layers: the lower layer has k high labels and
the upper layer has k+1 high labels. -/
def igAllowed (m T r : ℕ) (z : Fin 2 × (Fin T → Fin 2)) : Prop :=
  (∑ t, (z.2 t).val) = layerIndex m T r + z.1.val

theorem ig_allowed_mode_permutation {m T r : ℕ}
    (π : Equiv.Perm (Fin T)) (z : Fin 2 × (Fin T → Fin 2)) :
    igAllowed m T r (cellPermutation π z) ↔ igAllowed m T r z := by
  have hs : (∑ t, ((z.2 (π t)).val)) = ∑ t, (z.2 t).val :=
    Equiv.sum_comp π (fun t => (z.2 t).val)
  simpa only [igAllowed, cellPermutation, Equiv.coe_fn_mk] using
    (show (∑ t, ((z.2 (π t)).val)) = layerIndex m T r + z.1.val ↔
      (∑ t, (z.2 t).val) = layerIndex m T r + z.1.val by rw [hs])

end DegreeSix.GeneralPopulation.PBFeasible

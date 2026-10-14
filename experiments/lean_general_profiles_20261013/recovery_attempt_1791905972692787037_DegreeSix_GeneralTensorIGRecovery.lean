import DegreeSix.GeneralTensorFiniteLayerProfiles
import DegreeSix.GeneralTensorGHStabilization

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter
open DegreeSix.GeneralPopulation.IG

/-- The entire residue class starting at `q₀` with period `P₀`. -/
def igRecoveryIndex (q₀ P₀ n : ℕ) : ℕ := q₀ + P₀*n

/-- The IV.16/IG.16 Euclidean decomposition, at every member of the
residue class. The increments are genuine natural tensors. -/
def igRecoveryTensor {m T : ℕ} (A₀ H K : IntegerTensor m T)
    (M n : ℕ) : IntegerTensor m T :=
  fun e => A₀ e + (n % M)*H e + (n / M)*K e

theorem ig_recovery_index_split (q₀ P₀ M n : ℕ) :
    igRecoveryIndex q₀ P₀ n =
      q₀ + (n % M)*P₀ + (n / M)*(P₀*M) := by
  unfold igRecoveryIndex
  have h := Nat.mod_add_div n M
  calc
    q₀ + P₀*n = q₀ + P₀*((n % M)+M*(n / M)) := by rw [h]
    _ = _ := by ring

/-- Exact natural total mass of the recovered tensor. -/
theorem ig_recovery_mass {m T : ℕ} (A₀ H K : IntegerTensor m T)
    (M n : ℕ) :
    (∑ e, igRecoveryTensor A₀ H K M n e) =
      (∑ e, A₀ e) + (n % M)*(∑ e, H e) +
        (n / M)*(∑ e, K e) := by
  simp only [igRecoveryTensor, Finset.sum_add_distrib, ← Finset.mul_sum]

/-- Each one-index natural margin obeys the same exact Euclidean
decomposition. -/
theorem ig_recovery_margin {m T : ℕ} (A₀ H K : IntegerTensor m T)
    (M n : ℕ) (t : Fin T) (i : Fin m) :
    naturalMargin (igRecoveryTensor A₀ H K M n) t i =
      naturalMargin A₀ t i + (n % M)*naturalMargin H t i +
        (n / M)*naturalMargin K t i := by
  unfold naturalMargin igRecoveryTensor
  simp only [ite_add, ite_mul, Finset.sum_add_distrib, ← Finset.mul_sum]

/-- Exact additivity of each natural lower-layer degree. -/
theorem ig_recovery_layer_margin {m T : ℕ} (A₀ H K : IntegerTensor m T)
    (high : Fin T → Fin m → Bool) (k M n : ℕ)
    (t : Fin T) (i : Fin m) :
    naturalRowLayerMargin (igRecoveryTensor A₀ H K M n) high k t i =
      naturalRowLayerMargin A₀ high k t i +
        (n % M)*naturalRowLayerMargin H high k t i +
        (n / M)*naturalRowLayerMargin K high k t i := by
  unfold naturalRowLayerMargin igRecoveryTensor
  simp only [ite_add, ite_mul, Finset.sum_add_distrib, ← Finset.mul_sum]

end DegreeSix.GeneralTensor

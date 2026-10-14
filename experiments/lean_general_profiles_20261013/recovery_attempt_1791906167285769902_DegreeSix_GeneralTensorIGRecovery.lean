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

/-- Every fixed cell mask commutes with the natural recovery sum. -/
theorem ig_recovery_masked_sum {m T : ℕ} (A₀ H K : IntegerTensor m T)
    (M n : ℕ) (mask : Cell m T → Prop) [DecidablePred mask] :
    (∑ e, if mask e then igRecoveryTensor A₀ H K M n e else 0) =
      (∑ e, if mask e then A₀ e else 0) +
        (n % M)*(∑ e, if mask e then H e else 0) +
        (n / M)*(∑ e, if mask e then K e else 0) := by
  calc
    _ = ∑ e, ((if mask e then A₀ e else 0) +
        (n % M)*(if mask e then H e else 0) +
        (n / M)*(if mask e then K e else 0)) := by
      apply Finset.sum_congr rfl
      intro e _
      by_cases he : mask e <;> simp [igRecoveryTensor, he]
    _ = _ := by
      simp only [Finset.sum_add_distrib, ← Finset.mul_sum]

/-- Each one-index natural margin obeys the same exact Euclidean
decomposition. -/
theorem ig_recovery_margin {m T : ℕ} (A₀ H K : IntegerTensor m T)
    (M n : ℕ) (t : Fin T) (i : Fin m) :
    naturalMargin (igRecoveryTensor A₀ H K M n) t i =
      naturalMargin A₀ t i + (n % M)*naturalMargin H t i +
        (n / M)*naturalMargin K t i := by
  exact ig_recovery_masked_sum A₀ H K M n (fun e => e t = i)

/-- Exact additivity of each natural lower-layer degree. -/
theorem ig_recovery_layer_margin {m T : ℕ} (A₀ H K : IntegerTensor m T)
    (high : Fin T → Fin m → Bool) (k M n : ℕ)
    (t : Fin T) (i : Fin m) :
    naturalRowLayerMargin (igRecoveryTensor A₀ H K M n) high k t i =
      naturalRowLayerMargin A₀ high k t i +
        (n % M)*naturalRowLayerMargin H high k t i +
        (n / M)*naturalRowLayerMargin K high k t i := by
  simpa only [naturalRowLayerMargin, ite_and] using
    (ig_recovery_masked_sum A₀ H K M n
      (fun e => rowHighCount high e = k ∧ e t = i))

/-- The stabilized affine slope of each GH lower-layer degree. -/
def igLowerDegreeSlope (m T r : ℕ)
    (high : Fin T → Fin m → Bool) (t : Fin T) (i : Fin m) : ℝ :=
  if high t i = true then
    (layerIndex m T r : ℝ) *
      ((m : ℝ)-(layerRemainder m T r : ℝ)) /
      ((T : ℝ)*(r : ℝ))
  else
    ((T-layerIndex m T r : ℕ) : ℝ) *
      ((m : ℝ)-(layerRemainder m T r : ℝ)) /
      ((T : ℝ)*((m-r : ℕ) : ℝ))

/-- The genuine finite GH lower mass is affine along every sufficiently
large period ray, including zero layer remainder. -/
theorem finite_gh_lower_mass_recovery_affine {m T r q₀ P₀ n : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq₀ : 2*m*T ≤ q₀) :
    (finiteGHA m T r (igRecoveryIndex q₀ P₀ n) : ℝ) =
      (finiteGHA m T r q₀ : ℝ) +
        ((m : ℝ)-(layerRemainder m T r : ℝ))*(P₀*n : ℝ) := by
  have hqn : 2*m*T ≤ igRecoveryIndex q₀ P₀ n := by
    unfold igRecoveryIndex
    omega
  have hbase : 0 < 2*m*T :=
    Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega)
  have hq₀pos : 0 < q₀ := lt_of_lt_of_le hbase hq₀
  have hqnpos : 0 < igRecoveryIndex q₀ P₀ n := lt_of_lt_of_le hbase hqn
  have h0 := finite_gh_mass_sum (T := T) (r := r)
    (by omega : 0 < m) hq₀pos
  have hn := finite_gh_mass_sum (T := T) (r := r)
    (by omega : 0 < m) hqnpos
  rw [finite_gh_upper_mass_stabilizes hm hT hr hrm hq₀] at h0
  rw [finite_gh_upper_mass_stabilizes hm hT hr hrm hqn] at hn
  have h0r := congrArg (fun v : ℕ => (v : ℝ)) h0
  have hnr := congrArg (fun v : ℕ => (v : ℝ)) hn
  simp only [finiteGHN, Nat.cast_add, Nat.cast_mul] at h0r hnr
  have hqr : (igRecoveryIndex q₀ P₀ n : ℝ) =
      (q₀ : ℝ)+(P₀*n : ℝ) := by
    simp [igRecoveryIndex]
  rw [hqr] at hnr
  nlinarith [h0r, hnr]

/-- On the same ray, the actual four GH formulas give a fixed slope
for each separately oriented vertex. -/
theorem gh_lower_layer_degree_recovery_affine {m T r q₀ P₀ n : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq₀ : 2*m*T ≤ q₀)
    (high : Fin T → Fin m → Bool) (t : Fin T) (i : Fin m) :
    ghLowerLayerDegree m T r (igRecoveryIndex q₀ P₀ n) high t i =
      ghLowerLayerDegree m T r q₀ high t i +
        (P₀*n : ℝ)*igLowerDegreeSlope m T r high t i := by
  have hqn : 2*m*T ≤ igRecoveryIndex q₀ P₀ n := by
    unfold igRecoveryIndex
    omega
  have hk₀ := finite_gh_index_stabilizes hm hT hr hrm hq₀
  have hkn := finite_gh_index_stabilizes hm hT hr hrm hqn
  have ha := finite_gh_lower_mass_recovery_affine hm hT hr hrm hq₀
    (P₀ := P₀) (n := n)
  by_cases hi : high t i = true
  · simp only [ghLowerLayerDegree, igLowerDegreeSlope, hi, ite_true]
    rw [hk₀, hkn, ha]
    ring
  · simp only [ghLowerLayerDegree, igLowerDegreeSlope, hi]
    simp only [Bool.false_eq_true, ite_false]
    rw [hk₀, hkn, ha]
    ring

end DegreeSix.GeneralTensor

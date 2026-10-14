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

/-- Every recovered index stays in the prescribed congruence class. -/
theorem ig_recovery_index_mod (q₀ P₀ n : ℕ) :
    igRecoveryIndex q₀ P₀ n % P₀ = q₀ % P₀ := by
  simp [igRecoveryIndex, Nat.add_mod]

/-- A sufficiently large member of the congruence class has a unique
nonnegative ray coordinate (existence is all that recovery uses). -/
theorem ig_recovery_index_of_congruence {q₀ P₀ q : ℕ}
    (hP₀ : 0 < P₀) (hq : q₀ ≤ q) (hmod : q % P₀ = q₀ % P₀) :
    ∃ n : ℕ, q = igRecoveryIndex q₀ P₀ n := by
  have hdiv : q₀ / P₀ ≤ q / P₀ := Nat.div_le_div_right hq
  refine ⟨q / P₀ - q₀ / P₀, ?_⟩
  have hqsplit := Nat.mod_add_div q P₀
  have hq₀split := Nat.mod_add_div q₀ P₀
  unfold igRecoveryIndex
  rw [← Nat.add_sub_of_le hdiv] at hqsplit
  rw [mul_add] at hqsplit
  omega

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

/-- Genuine natural-cell membership follows from the mass of the seed and
the two integer increments. -/
theorem ig_recovery_integer_domain {m T q₀ r P₀ M n : ℕ}
    (A₀ H K : IntegerTensor m T)
    (hA₀ : A₀ ∈ integerDomain m T q₀ r)
    (hH : (∑ e, H e) = m*P₀)
    (hK : (∑ e, K e) = m*(P₀*M)) :
    igRecoveryTensor A₀ H K M n ∈
      integerDomain m T (igRecoveryIndex q₀ P₀ n) r := by
  change (∑ e, igRecoveryTensor A₀ H K M n e) =
    m*igRecoveryIndex q₀ P₀ n+r
  change (∑ e, A₀ e) = m*q₀+r at hA₀
  rw [ig_recovery_mass, hA₀, hH, hK,
    ig_recovery_index_split q₀ P₀ M n]
  ring

/-- Every high group keeps the +1 offset; each increment contributes the
same amount to every individual margin. -/
theorem ig_recovery_natural_margins {m T q₀ P₀ M n : ℕ}
    (A₀ H K : IntegerTensor m T)
    (high : Fin T → Fin m → Bool)
    (hA₀ : ∀ t i, naturalMargin A₀ t i =
      if high t i = true then q₀+1 else q₀)
    (hH : ∀ t i, naturalMargin H t i = P₀)
    (hK : ∀ t i, naturalMargin K t i = P₀*M)
    (t : Fin T) (i : Fin m) :
    naturalMargin (igRecoveryTensor A₀ H K M n) t i =
      if high t i = true then igRecoveryIndex q₀ P₀ n+1
      else igRecoveryIndex q₀ P₀ n := by
  rw [ig_recovery_margin, hA₀, hH, hK,
    ig_recovery_index_split q₀ P₀ M n]
  by_cases hi : high t i = true
  · simp [hi]
    omega
  · simp [hi]

/-- A central seed and central nonnegative increments remain supported in
the same two layers at every member of the residue class. -/
theorem ig_recovery_two_layer_support {m T : ℕ}
    (A₀ H K : IntegerTensor m T)
    (high : Fin T → Fin m → Bool) (k M n : ℕ)
    (hA₀ : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k+1 → A₀ e = 0)
    (hH : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k+1 → H e = 0)
    (hK : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k+1 → K e = 0) :
    ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k+1 →
      igRecoveryTensor A₀ H K M n e = 0 := by
  intro e hk hk1
  simp [igRecoveryTensor, hA₀ e hk hk1, hH e hk hk1, hK e hk hk1]

/-- If the limiting upper layer vanishes, neither increment adds a
q-proportional upper-layer cell: its value remains the seed's value. -/
theorem ig_recovery_upper_seed_only {m T : ℕ}
    (A₀ H K : IntegerTensor m T)
    (high : Fin T → Fin m → Bool) (k M n : ℕ)
    (hH : ∀ e, rowHighCount high e = k+1 → H e = 0)
    (hK : ∀ e, rowHighCount high e = k+1 → K e = 0)
    (e : Cell m T) (he : rowHighCount high e = k+1) :
    igRecoveryTensor A₀ H K M n e = A₀ e := by
  simp [igRecoveryTensor, hH e he, hK e he]

/-- The lower-layer deviations of IV.16 are exactly the seed deviations.
The only profile assumptions on H and K are their concrete natural
lower-layer degrees, equal to P₀ and D=P₀M times the GH slope. -/
theorem ig_recovery_centered_deviation {m T r q₀ P₀ M n : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq₀ : 2*m*T ≤ q₀)
    (A₀ H K : IntegerTensor m T)
    (high : Fin T → Fin m → Bool)
    (hH : ∀ t i,
      (naturalRowLayerMargin H high (layerIndex m T r) t i : ℝ) =
        (P₀ : ℝ)*igLowerDegreeSlope m T r high t i)
    (hK : ∀ t i,
      (naturalRowLayerMargin K high (layerIndex m T r) t i : ℝ) =
        (P₀*M : ℝ)*igLowerDegreeSlope m T r high t i)
    (t : Fin T) (i : Fin m) :
    centeredLayerDeviation r (igRecoveryIndex q₀ P₀ n)
        (igRecoveryTensor A₀ H K M n) high t i =
      centeredLayerDeviation r q₀ A₀ high t i := by
  have hqn : 2*m*T ≤ igRecoveryIndex q₀ P₀ n := by
    unfold igRecoveryIndex
    omega
  have hk₀ := finite_gh_index_stabilizes hm hT hr hrm hq₀
  have hkn := finite_gh_index_stabilizes hm hT hr hrm hqn
  have hdegn := ig_recovery_layer_margin A₀ H K high
    (layerIndex m T r) M n t i
  have hdegnr := congrArg (fun v : ℕ => (v : ℝ)) hdegn
  simp only [Nat.cast_add, Nat.cast_mul] at hdegnr
  rw [hH t i, hK t i] at hdegnr
  have hsplit : ((P₀*n : ℕ) : ℝ) =
      ((n % M : ℕ) : ℝ)*(P₀ : ℝ) +
        ((n / M : ℕ) : ℝ)*((P₀*M : ℕ) : ℝ) := by
    have h : P₀*n = (n % M)*P₀ + (n / M)*(P₀*M) := by
      calc
        P₀*n = P₀*((n % M)+M*(n / M)) := by rw [Nat.mod_add_div]
        _ = _ := by ring
    exact_mod_cast h
  have hdegree :
      (naturalRowLayerMargin (igRecoveryTensor A₀ H K M n) high
        (layerIndex m T r) t i : ℝ) =
        (naturalRowLayerMargin A₀ high (layerIndex m T r) t i : ℝ) +
          ((P₀*n : ℕ) : ℝ)*igLowerDegreeSlope m T r high t i := by
    rw [hdegnr, hsplit]
    norm_num only [Nat.cast_mul]
    ring
  have hgh := gh_lower_layer_degree_recovery_affine hm hT hr hrm hq₀
    (P₀ := P₀) (n := n) high t i
  unfold centeredLayerDeviation
  rw [integer_to_real_row_layer_margin,
    integer_to_real_row_layer_margin]
  rw [hk₀, hkn]
  rw [hdegree, hgh]
  norm_num only [Nat.cast_mul]
  ring

/-- Exact IV.16 offset identity, valid for every residue-class member.
It gives `Aₙ = qₙ B + O(1)` with an explicitly finite remainder set. -/
theorem ig_recovery_cell_offset {m T q₀ P₀ M n : ℕ}
    (A₀ H K : IntegerTensor m T) (B₀ B : RealTensor m T)
    (hH : ∀ e, (H e : ℝ) = (P₀ : ℝ)*B₀ e)
    (hK : ∀ e, (K e : ℝ) = ((P₀*M : ℕ) : ℝ)*B e)
    (e : Cell m T) :
    (igRecoveryTensor A₀ H K M n e : ℝ) -
        (igRecoveryIndex q₀ P₀ n : ℝ)*B e =
      ((A₀ e : ℝ)-(q₀ : ℝ)*B e) +
        ((n % M : ℕ) : ℝ)*(P₀ : ℝ)*(B₀ e-B e) := by
  rw [ig_recovery_index_split q₀ P₀ M n]
  simp only [igRecoveryTensor, Nat.cast_add, Nat.cast_mul]
  rw [hH e, hK e]
  norm_num only [Nat.cast_mul]
  ring

/-- A zero limiting upper layer contributes no new upper cell; the
possibly nonzero constant upper layer of the seed is kept exactly. -/
theorem ig_recovery_zero_upper_layer {m T r P₀ M n : ℕ}
    (A₀ H K : IntegerTensor m T) (B₀ B : RealTensor m T)
    (high : Fin T → Fin m → Bool)
    (hzero : layerRemainder m T r = 0)
    (hB₀ : ∀ e, layerRemainder m T r = 0 →
      rowHighCount high e = layerIndex m T r + 1 → B₀ e = 0)
    (hB : ∀ e, layerRemainder m T r = 0 →
      rowHighCount high e = layerIndex m T r + 1 → B e = 0)
    (hH : ∀ e, (H e : ℝ) = (P₀ : ℝ)*B₀ e)
    (hK : ∀ e, (K e : ℝ) = ((P₀*M : ℕ) : ℝ)*B e)
    (e : Cell m T)
    (he : rowHighCount high e = layerIndex m T r + 1) :
    igRecoveryTensor A₀ H K M n e = A₀ e := by
  have hH0 : H e = 0 := by
    have h := hH e
    rw [hB₀ e hzero he] at h
    norm_num at h
    exact_mod_cast h
  have hK0 : K e = 0 := by
    have h := hK e
    rw [hB e hzero he] at h
    norm_num at h
    exact_mod_cast h
  simp [igRecoveryTensor, hH0, hK0]

theorem ig_recovery_index_tendsto (q₀ P₀ : ℕ) (hP₀ : 0 < P₀) :
    Tendsto (igRecoveryIndex q₀ P₀) atTop atTop := by
  apply tendsto_atTop.2
  intro b
  filter_upwards [eventually_ge_atTop b] with n hn
  have hmul : n ≤ P₀*n := by
    simpa only [Nat.one_mul] using Nat.mul_le_mul_right n hP₀
  unfold igRecoveryIndex
  omega

/-- The IV.16 cell offset has a uniform explicit bound; only the finite
remainder `n % M` appears. -/
theorem ig_recovery_cell_offset_bound {m T q₀ P₀ M n : ℕ}
    (hM : 0 < M)
    (A₀ H K : IntegerTensor m T) (B₀ B : RealTensor m T)
    (hH : ∀ e, (H e : ℝ) = (P₀ : ℝ)*B₀ e)
    (hK : ∀ e, (K e : ℝ) = ((P₀*M : ℕ) : ℝ)*B e)
    (e : Cell m T) :
    |(igRecoveryTensor A₀ H K M n e : ℝ) -
        (igRecoveryIndex q₀ P₀ n : ℝ)*B e| ≤
      |(A₀ e : ℝ)-(q₀ : ℝ)*B e| +
        (M : ℝ)*(P₀ : ℝ)*|B₀ e-B e| := by
  rw [ig_recovery_cell_offset A₀ H K B₀ B hH hK e]
  have hrem : ((n % M : ℕ) : ℝ) ≤ (M : ℝ) := by
    exact_mod_cast (Nat.mod_lt n hM).le
  have hrem0 : 0 ≤ ((n % M : ℕ) : ℝ) := Nat.cast_nonneg _
  have hP₀0 : 0 ≤ (P₀ : ℝ) := Nat.cast_nonneg _
  have hterm :
      |((n % M : ℕ) : ℝ)*(P₀ : ℝ)*(B₀ e-B e)| ≤
        (M : ℝ)*(P₀ : ℝ)*|B₀ e-B e| := by
    calc
      _ = ((n % M : ℕ) : ℝ)*(P₀ : ℝ)*|B₀ e-B e| := by
        simp only [abs_mul, abs_of_nonneg hrem0, abs_of_nonneg hP₀0]
      _ ≤ _ := by
        exact mul_le_mul_of_nonneg_right
          (mul_le_mul_of_nonneg_right hrem hP₀0) (abs_nonneg _)
  exact (abs_add_le _ _).trans (add_le_add_right hterm _)

/-- Pointwise convergence of the entire recovered residue class. This
does not assume positivity of B or B₀ on an outer layer. -/
theorem ig_recovery_cell_limit {m T q₀ P₀ M : ℕ}
    (hq₀ : 0 < q₀) (hP₀ : 0 < P₀) (hM : 0 < M)
    (A₀ H K : IntegerTensor m T) (B₀ B : RealTensor m T)
    (hH : ∀ e, (H e : ℝ) = (P₀ : ℝ)*B₀ e)
    (hK : ∀ e, (K e : ℝ) = ((P₀*M : ℕ) : ℝ)*B e)
    (e : Cell m T) :
    Tendsto (fun n : ℕ =>
      (igRecoveryTensor A₀ H K M n e : ℝ) /
        (igRecoveryIndex q₀ P₀ n : ℝ)) atTop (𝓝 (B e)) := by
  let C : ℝ := |(A₀ e : ℝ)-(q₀ : ℝ)*B e| +
    (M : ℝ)*(P₀ : ℝ)*|B₀ e-B e|
  have hqnat := ig_recovery_index_tendsto q₀ P₀ hP₀
  have hqreal : Tendsto (fun n : ℕ =>
      (igRecoveryIndex q₀ P₀ n : ℝ)) atTop atTop :=
    tendsto_natCast_atTop_atTop.comp hqnat
  have hinv : Tendsto (fun n : ℕ =>
      (igRecoveryIndex q₀ P₀ n : ℝ)⁻¹) atTop (𝓝 (0 : ℝ)) :=
    tendsto_inv_atTop_zero.comp hqreal
  have hupper : Tendsto (fun n : ℕ =>
      C/(igRecoveryIndex q₀ P₀ n : ℝ)) atTop (𝓝 (0 : ℝ)) := by
    simpa only [div_eq_mul_inv, mul_zero] using
      (tendsto_const_nhds.mul hinv : Tendsto
        (fun n : ℕ => C*(igRecoveryIndex q₀ P₀ n : ℝ)⁻¹)
        atTop (𝓝 (C*0)))
  have hlower : Tendsto (fun n : ℕ =>
      -C/(igRecoveryIndex q₀ P₀ n : ℝ)) atTop (𝓝 (0 : ℝ)) := by
    simpa only [div_eq_mul_inv, mul_zero] using
      (tendsto_const_nhds.mul hinv : Tendsto
        (fun n : ℕ => (-C)*(igRecoveryIndex q₀ P₀ n : ℝ)⁻¹)
        atTop (𝓝 ((-C)*0)))
  have hquotient (n : ℕ) :
      |(igRecoveryTensor A₀ H K M n e : ℝ) /
          (igRecoveryIndex q₀ P₀ n : ℝ) - B e| ≤
        C/(igRecoveryIndex q₀ P₀ n : ℝ) := by
    have hqpos : 0 < (igRecoveryIndex q₀ P₀ n : ℝ) := by
      have hqn : 0 < igRecoveryIndex q₀ P₀ n := by
        unfold igRecoveryIndex
        omega
      exact_mod_cast hqn
    have hdiff :
        (igRecoveryTensor A₀ H K M n e : ℝ) /
            (igRecoveryIndex q₀ P₀ n : ℝ) - B e =
          ((igRecoveryTensor A₀ H K M n e : ℝ) -
            (igRecoveryIndex q₀ P₀ n : ℝ)*B e) /
              (igRecoveryIndex q₀ P₀ n : ℝ) := by
      field_simp
    rw [hdiff, abs_div, abs_of_pos hqpos]
    exact (div_le_div_iff_of_pos_right hqpos).mpr
      (ig_recovery_cell_offset_bound hM A₀ H K B₀ B hH hK e)
  have hdiff0 : Tendsto (fun n : ℕ =>
      (igRecoveryTensor A₀ H K M n e : ℝ) /
        (igRecoveryIndex q₀ P₀ n : ℝ) - B e)
      atTop (𝓝 (0 : ℝ)) := by
    apply hlower.squeeze' hupper
    · exact Filter.Eventually.of_forall (fun n =>
        (by simpa only [neg_div] using (abs_le.mp (hquotient n)).1))
    · exact Filter.Eventually.of_forall (fun n =>
        (abs_le.mp (hquotient n)).2)
  simpa only [sub_add_cancel, zero_add] using
    (hdiff0.add (tendsto_const_nhds : Tendsto
      (fun _ : ℕ => B e) atTop (𝓝 (B e))))

/-- Conditional IG.16/IV.16 recovery on the full residue class. The seed,
both natural increments, their masses/margins/layer degrees, and the two
scaling identities are explicit premises; no canonical period or increment
is silently constructed here. -/
theorem ig_recovery_full_residue_class {m T r q₀ P₀ M : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq₀ : 2*m*T ≤ q₀) (hP₀ : 0 < P₀) (hM : 0 < M)
    (A₀ H K : IntegerTensor m T) (B₀ B : RealTensor m T)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (hA₀domain : A₀ ∈ integerDomain m T q₀ r)
    (hA₀margin : ∀ t i, naturalMargin A₀ t i =
      if high t i = true then q₀+1 else q₀)
    (hA₀support : ∀ e, rowHighCount high e ≠ layerIndex m T r →
      rowHighCount high e ≠ layerIndex m T r+1 → A₀ e = 0)
    (hHmass : (∑ e, H e) = m*P₀)
    (hKmass : (∑ e, K e) = m*(P₀*M))
    (hHmargin : ∀ t i, naturalMargin H t i = P₀)
    (hKmargin : ∀ t i, naturalMargin K t i = P₀*M)
    (hHsupport : ∀ e, rowHighCount high e ≠ layerIndex m T r →
      rowHighCount high e ≠ layerIndex m T r+1 → H e = 0)
    (hKsupport : ∀ e, rowHighCount high e ≠ layerIndex m T r →
      rowHighCount high e ≠ layerIndex m T r+1 → K e = 0)
    (hHdegree : ∀ t i,
      (naturalRowLayerMargin H high (layerIndex m T r) t i : ℝ) =
        (P₀ : ℝ)*igLowerDegreeSlope m T r high t i)
    (hKdegree : ∀ t i,
      (naturalRowLayerMargin K high (layerIndex m T r) t i : ℝ) =
        ((P₀*M : ℕ) : ℝ)*igLowerDegreeSlope m T r high t i)
    (hHcast : ∀ e, (H e : ℝ) = (P₀ : ℝ)*B₀ e)
    (hKcast : ∀ e, (K e : ℝ) = ((P₀*M : ℕ) : ℝ)*B e) :
    (∀ t, highSize (high t) = r) ∧
    (∀ n : ℕ,
      igRecoveryTensor A₀ H K M n ∈
        integerDomain m T (igRecoveryIndex q₀ P₀ n) r ∧
      (∀ t i, naturalMargin (igRecoveryTensor A₀ H K M n) t i =
        if high t i = true then igRecoveryIndex q₀ P₀ n+1
        else igRecoveryIndex q₀ P₀ n) ∧
      (∀ e, rowHighCount high e ≠ layerIndex m T r →
        rowHighCount high e ≠ layerIndex m T r+1 →
        igRecoveryTensor A₀ H K M n e = 0) ∧
      (∀ t i, centeredLayerDeviation r (igRecoveryIndex q₀ P₀ n)
        (igRecoveryTensor A₀ H K M n) high t i =
          centeredLayerDeviation r q₀ A₀ high t i)) ∧
    (∀ e, Tendsto (fun n : ℕ =>
      (igRecoveryTensor A₀ H K M n e : ℝ) /
        (igRecoveryIndex q₀ P₀ n : ℝ)) atTop (𝓝 (B e))) := by
  refine ⟨hh, ?_, ?_⟩
  · intro n
    refine ⟨ig_recovery_integer_domain A₀ H K hA₀domain hHmass hKmass,
      ?_, ?_, ?_⟩
    · exact ig_recovery_natural_margins A₀ H K high hA₀margin
        hHmargin hKmargin
    · exact ig_recovery_two_layer_support A₀ H K high
        (layerIndex m T r) M n hA₀support hHsupport hKsupport
    · exact ig_recovery_centered_deviation hm hT hr hrm hq₀ A₀ H K
        high hHdegree (by
          intro t i
          simpa only [Nat.cast_mul] using hKdegree t i)
  · intro e
    have hq₀pos : 0 < q₀ := by
      have hbase : 0 < 2*m*T :=
        Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega)
      exact lt_of_lt_of_le hbase hq₀
    exact ig_recovery_cell_limit hq₀pos hP₀ hM A₀ H K B₀ B hHcast hKcast e

end DegreeSix.GeneralTensor

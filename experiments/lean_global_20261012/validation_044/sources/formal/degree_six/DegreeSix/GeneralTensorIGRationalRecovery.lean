import DegreeSix.GeneralTensorIGCanonicalIncrement
import DegreeSix.PopulationDenominators

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter
open DegreeSix.GeneralPopulation.IG

/-- Cellwise rationality; no common denominator is supplied as a premise. -/
def igRationalTensor {m T : ℕ} (B : RealTensor m T) : Prop :=
  ∀ e, ∃ x : ℚ, (x : ℝ) = B e

/-- Clear all denominators by a positive multiple of any prescribed period.
The result is a genuine natural tensor, also for singular supports. -/
theorem ig_clear_rational_tensor {m T : ℕ} (P : ℕ) (B : RealTensor m T)
    (hrat : igRationalTensor B) (hB : ∀ e, 0 ≤ B e) :
    ∃ M : ℕ, 0 < M ∧ ∃ K : IntegerTensor m T,
      ∀ e, (K e : ℝ) = ((P * M : ℕ) : ℝ) * B e := by
  classical
  choose x hx using hrat
  let M : ℕ := ∏ e : Cell m T, (x e).den
  have hM : 0 < M := Finset.prod_pos (fun e _ => (x e).den_pos)
  have hK : ∀ e, ∃ k : ℕ, (k : ℝ) = ((P * M : ℕ) : ℝ) * B e := by
    intro e
    have hxn : 0 ≤ x e := by
      have he : 0 ≤ (x e : ℝ) := by rw [hx]; exact hB e
      exact_mod_cast he
    have hd : (x e).den ∣ M :=
      Finset.dvd_prod_of_mem (fun e : Cell m T => (x e).den) (Finset.mem_univ e)
    have hdP : (x e).den ∣ P * M := hd.trans (dvd_mul_left M P)
    simpa only [hx] using DegreeSix.Populations.rational_multiple_integral (x e) hxn hdP
  choose K hK using hK
  exact ⟨M, hM, K, hK⟩

/-- The mass follows from the individual unit margins and one actual mode. -/
theorem ig_unit_margins_mass {m T : ℕ} (hT : 0 < T) (B : RealTensor m T)
    (hmargin : ∀ t i, margin B t i = 1) : mass B = (m : ℝ) := by
  have h := sum_margins B ⟨0, hT⟩
  simpa only [hmargin, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    nsmul_eq_mul, mul_one] using h.symm

/-- A rational feasible normalized coupling supplies the second natural
increment; mass, every margin, central support and degrees are derived. -/
theorem ig_rational_increment_exists {m T r : ℕ}
    (hT : 0 < T) (P : ℕ) (B : RealTensor m T)
    (high : Fin T → Fin m → Bool)
    (hrat : igRationalTensor B) (hB : ∀ e, 0 ≤ B e)
    (hmargin : ∀ t i, margin B t i = 1)
    (hsupport : ∀ e, rowHighCount high e ≠ layerIndex m T r →
      rowHighCount high e ≠ layerIndex m T r + 1 → B e = 0)
    (hdegree : ∀ t i, rowLayerMargin B high (layerIndex m T r) t i =
      igLowerDegreeSlope m T r high t i) :
    ∃ M : ℕ, 0 < M ∧ ∃ K : IntegerTensor m T,
      (∀ e, (K e : ℝ) = ((P * M : ℕ) : ℝ) * B e) ∧
      (∑ e, K e) = m * (P * M) ∧
      (∀ t i, naturalMargin K t i = P * M) ∧
      (∀ e, rowHighCount high e ≠ layerIndex m T r →
        rowHighCount high e ≠ layerIndex m T r + 1 → K e = 0) ∧
      (∀ t i, (naturalRowLayerMargin K high (layerIndex m T r) t i : ℝ) =
        ((P * M : ℕ) : ℝ) * igLowerDegreeSlope m T r high t i) := by
  obtain ⟨M, hM, K, hK⟩ := ig_clear_rational_tensor P B hrat hB
  exact ⟨M, hM, K, hK, ig_scaled_natural_increment_data K B high hK
    (ig_unit_margins_mass hT B hmargin) hmargin hsupport hdegree⟩

/-- On every member of the full arithmetic ray the recovery is natural,
feasible, has the exact seed profile, and converges cellwise to B. Only the
seed and rational feasible B remain premises: P,H,K are constructed here.
No lower bound on the nonzero entries of B or connectivity is required. -/
theorem ig_recovery_from_rational_reference {m T r q₀ : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq₀ : 2*m*T ≤ q₀)
    (high : Fin m → Bool) (hh : highSize high = r)
    (A₀ : IntegerTensor m T) (B : RealTensor m T)
    (hA₀domain : A₀ ∈ integerDomain m T q₀ r)
    (hA₀margin : ∀ t i, naturalMargin A₀ t i =
      if high i = true then q₀+1 else q₀)
    (hA₀support : ∀ e, rowHighCount (fun _ => high) e ≠ layerIndex m T r →
      rowHighCount (fun _ => high) e ≠ layerIndex m T r+1 → A₀ e = 0)
    (hrat : igRationalTensor B) (hB : ∀ e, 0 ≤ B e)
    (hmargin : ∀ t i, margin B t i = 1)
    (hsupport : ∀ e, rowHighCount (fun _ => high) e ≠ layerIndex m T r →
      rowHighCount (fun _ => high) e ≠ layerIndex m T r+1 → B e = 0)
    (hdegree : ∀ t i, rowLayerMargin B (fun _ => high) (layerIndex m T r) t i =
      igLowerDegreeSlope m T r (fun _ => high) t i) :
    ∃ M : ℕ, 0 < M ∧ ∃ K : IntegerTensor m T,
      (∀ e, (K e : ℝ) = ((igCanonicalPeriod (T := T) r high * M : ℕ) : ℝ) * B e) ∧
      (∀ n : ℕ,
        igRecoveryTensor A₀ (igCanonicalIncrement (T := T) r high) K M n ∈
          integerDomain m T (igRecoveryIndex q₀ (igCanonicalPeriod (T := T) r high) n) r ∧
        (∀ t i, naturalMargin (igRecoveryTensor A₀ (igCanonicalIncrement (T := T) r high) K M n) t i =
          if high i = true then igRecoveryIndex q₀ (igCanonicalPeriod (T := T) r high) n+1
          else igRecoveryIndex q₀ (igCanonicalPeriod (T := T) r high) n) ∧
        (∀ e, rowHighCount (fun _ => high) e ≠ layerIndex m T r →
          rowHighCount (fun _ => high) e ≠ layerIndex m T r+1 →
          igRecoveryTensor A₀ (igCanonicalIncrement (T := T) r high) K M n e = 0) ∧
        (∀ t i, centeredLayerDeviation r
          (igRecoveryIndex q₀ (igCanonicalPeriod (T := T) r high) n)
          (igRecoveryTensor A₀ (igCanonicalIncrement (T := T) r high) K M n)
          (fun _ => high) t i = centeredLayerDeviation r q₀ A₀ (fun _ => high) t i)) ∧
      (∀ e, Tendsto (fun n : ℕ =>
        (igRecoveryTensor A₀ (igCanonicalIncrement (T := T) r high) K M n e : ℝ) /
          (igRecoveryIndex q₀ (igCanonicalPeriod (T := T) r high) n : ℝ))
        atTop (𝓝 (B e))) := by
  obtain ⟨hP, hHmass, hHmargin, hHsupport, hHdegree⟩ :=
    ig_canonical_increment_data hm hT hr hrm high hh
  obtain ⟨M, hM, K, hKcast, hKmass, hKmargin, hKsupport, hKdegree⟩ :=
    ig_rational_increment_exists (r := r) (by omega : 0 < T)
      (igCanonicalPeriod (T := T) r high) B (fun _ => high)
      hrat hB hmargin hsupport hdegree
  have hall := ig_recovery_full_residue_class hm hT hr hrm hq₀ hP hM
    A₀ (igCanonicalIncrement (T := T) r high) K (igCanonicalReference (T := T) r high) B
    (fun _ => high) (fun _ => hh) hA₀domain hA₀margin hA₀support hHmass hKmass
    hHmargin hKmargin hHsupport hKsupport hHdegree hKdegree
    (ig_canonical_increment_cast hm hT hr hrm high hh) hKcast
  exact ⟨M, hM, K, hKcast, hall.2⟩

/-- The literal constant layer reference is rational, without a denominator
or positivity assumption in this algebraic assertion. -/
theorem ig_canonical_reference_rational {m T : ℕ} (r : ℕ) (high : Fin m → Bool) :
    igRationalTensor (igCanonicalReference (T := T) r high) := by
  intro e
  refine ⟨(if highCount high e = layerIndex m T r then
    ((m - layerRemainder m T r : ℕ) : ℚ) /
      ((layerCells (T := T) high (layerIndex m T r)).card : ℚ) else 0) +
    (if highCount high e = layerIndex m T r + 1 then
      ((layerRemainder m T r : ℕ) : ℚ) /
        ((layerCells (T := T) high (layerIndex m T r + 1)).card : ℚ) else 0), ?_⟩
  by_cases h0 : highCount high e = layerIndex m T r <;>
    by_cases h1 : highCount high e = layerIndex m T r + 1 <;>
    simp [igCanonicalReference, constantTwoLayer, constantLayer, h0, h1]

/-- Every given central balanced natural seed extends over the entire
canonical period ray. This special case needs no rational coupling premise. -/
theorem ig_canonical_seed_ray {m T r q₀ : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq₀ : 2*m*T ≤ q₀)
    (high : Fin m → Bool) (hh : highSize high = r)
    (A₀ : IntegerTensor m T)
    (hA₀domain : A₀ ∈ integerDomain m T q₀ r)
    (hA₀margin : ∀ t i, naturalMargin A₀ t i =
      if high i = true then q₀+1 else q₀)
    (hA₀support : ∀ e, rowHighCount (fun _ => high) e ≠ layerIndex m T r →
      rowHighCount (fun _ => high) e ≠ layerIndex m T r+1 → A₀ e = 0) :
    (∀ n : ℕ,
      (fun e => A₀ e + n * igCanonicalIncrement (T := T) r high e) ∈
        integerDomain m T (igRecoveryIndex q₀ (igCanonicalPeriod (T := T) r high) n) r ∧
      (∀ t i, naturalMargin (fun e => A₀ e + n * igCanonicalIncrement (T := T) r high e) t i =
        if high i = true then igRecoveryIndex q₀ (igCanonicalPeriod (T := T) r high) n+1
        else igRecoveryIndex q₀ (igCanonicalPeriod (T := T) r high) n) ∧
      (∀ e, rowHighCount (fun _ => high) e ≠ layerIndex m T r →
        rowHighCount (fun _ => high) e ≠ layerIndex m T r+1 →
        A₀ e + n * igCanonicalIncrement (T := T) r high e = 0) ∧
      (∀ t i, centeredLayerDeviation r
        (igRecoveryIndex q₀ (igCanonicalPeriod (T := T) r high) n)
        (fun e => A₀ e + n * igCanonicalIncrement (T := T) r high e)
        (fun _ => high) t i = centeredLayerDeviation r q₀ A₀ (fun _ => high) t i)) ∧
    (∀ e, Tendsto (fun n : ℕ =>
      ((A₀ e + n * igCanonicalIncrement (T := T) r high e : ℕ) : ℝ) /
        (igRecoveryIndex q₀ (igCanonicalPeriod (T := T) r high) n : ℝ))
      atTop (𝓝 (igCanonicalReference (T := T) r high e))) := by
  obtain ⟨hP, hHmass, hHmargin, hHsupport, hHdegree⟩ :=
    ig_canonical_increment_data hm hT hr hrm high hh
  have hKmass : (∑ e, igCanonicalIncrement (T := T) r high e) =
      m * (igCanonicalPeriod (T := T) r high * 1) := by simpa using hHmass
  have hKmargin : ∀ t i, naturalMargin (igCanonicalIncrement (T := T) r high) t i =
      igCanonicalPeriod (T := T) r high * 1 := by simpa using hHmargin
  have hKdegree : ∀ t i,
      (naturalRowLayerMargin (igCanonicalIncrement (T := T) r high)
        (fun _ => high) (layerIndex m T r) t i : ℝ) =
      ((igCanonicalPeriod (T := T) r high * 1 : ℕ) : ℝ) *
        igLowerDegreeSlope m T r (fun _ => high) t i := by simpa using hHdegree
  have hKcast : ∀ e, (igCanonicalIncrement (T := T) r high e : ℝ) =
      ((igCanonicalPeriod (T := T) r high * 1 : ℕ) : ℝ) *
        igCanonicalReference (T := T) r high e := by
    simpa using ig_canonical_increment_cast hm hT hr hrm high hh
  have hall := ig_recovery_full_residue_class hm hT hr hrm hq₀ hP (by norm_num : 0 < 1)
    A₀ (igCanonicalIncrement (T := T) r high) (igCanonicalIncrement (T := T) r high)
    (igCanonicalReference (T := T) r high) (igCanonicalReference (T := T) r high)
    (fun _ => high) (fun _ => hh) hA₀domain hA₀margin hA₀support hHmass hKmass
    hHmargin hKmargin hHsupport hHsupport hHdegree hKdegree
    (ig_canonical_increment_cast hm hT hr hrm high hh) hKcast
  have hray (n : ℕ) :
      igRecoveryTensor A₀ (igCanonicalIncrement (T := T) r high)
        (igCanonicalIncrement (T := T) r high) 1 n =
        (fun e => A₀ e + n * igCanonicalIncrement (T := T) r high e) := by
    funext e
    simp only [igRecoveryTensor, Nat.mod_one, Nat.div_one, zero_mul, add_zero]
  simpa only [hray] using hall.2

end DegreeSix.GeneralTensor

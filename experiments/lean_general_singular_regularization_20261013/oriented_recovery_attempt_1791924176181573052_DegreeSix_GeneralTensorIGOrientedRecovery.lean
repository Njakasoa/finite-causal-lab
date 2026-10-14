import DegreeSix.GeneralTensorIGOrientedIncrement

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter
open DegreeSix.GeneralPopulation.IG

/-- Recovery from an actual natural increment and a rational feasible target.
The bounded offset is derived uniformly over every cell and every ray index. -/
theorem ig_oriented_recovery_from_increment {m T r q₀ P : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq₀ : 2*m*T ≤ q₀) (hP : 0 < P)
    (high : Fin T → Fin m → Bool) (A₀ : IntegerTensor m T)
    (hA₀ : A₀ ∈ integerDomain m T q₀ r)
    (hstructure : ghMinimizerStructure m T r q₀ A₀ high)
    (B₀ B : RealTensor m T) (H : IntegerTensor m T)
    (hB₀ : ghIGLimitFeasible m T r high B₀)
    (hH : ∀ e, (H e : ℝ) = (P : ℝ)*B₀ e)
    (hB : ghIGLimitFeasible m T r high B) (hrat : igRationalTensor B) :
    ∃ (R : ℕ → IntegerTensor m T) (C : ℝ), 0 ≤ C ∧
      (∀ n : ℕ,
        R n ∈ integerDomain m T (igRecoveryIndex q₀ P n) r ∧
        ghMinimizerStructure m T r (igRecoveryIndex q₀ P n) (R n) high ∧
        (∀ t i, centeredLayerDeviation r (igRecoveryIndex q₀ P n) (R n) high t i =
          centeredLayerDeviation r q₀ A₀ high t i)) ∧
      (∀ e, Tendsto (fun n : ℕ =>
        (R n e : ℝ)/(igRecoveryIndex q₀ P n : ℝ)) atTop (𝓝 (B e))) ∧
      (∀ n e, |(R n e : ℝ)-(igRecoveryIndex q₀ P n : ℝ)*B e| ≤ C) := by
  obtain ⟨hHmass, hHmargin, hHsupport, hHdegree⟩ :=
    ig_scaled_natural_increment_data H B₀ high hH
      hB₀.2.1 hB₀.2.2.1 hB₀.2.2.2.1 hB₀.2.2.2.2
  obtain ⟨M, hM, K, hK, hKmass, hKmargin, hKsupport, hKdegree⟩ :=
    ig_rational_increment_exists (r := r) (by omega : 0 < T) P B high
      hrat hB.1 hB.2.2.1 hB.2.2.2.1 hB.2.2.2.2
  have hk₀ := finite_gh_index_stabilizes hm hT hr hrm hq₀
  have hA₀support : ∀ e, rowHighCount high e ≠ layerIndex m T r →
      rowHighCount high e ≠ layerIndex m T r+1 → A₀ e = 0 := by
    simpa only [hk₀] using hstructure.2.2
  have hfull := ig_recovery_full_residue_class hm hT hr hrm hq₀ hP hM
    A₀ H K B₀ B high hstructure.1 hA₀ hstructure.2.1 hA₀support
    hHmass hKmass hHmargin hKmargin hHsupport hKsupport hHdegree hKdegree hH hK
  let R : ℕ → IntegerTensor m T := fun n => igRecoveryTensor A₀ H K M n
  let D : Cell m T → ℝ := fun e => |(A₀ e : ℝ)-(q₀ : ℝ)*B e| +
    (M : ℝ)*(P : ℝ)*|B₀ e-B e|
  let C : ℝ := ∑ e, D e
  have hD : ∀ e, 0 ≤ D e := by intro e; dsimp [D]; positivity
  refine ⟨R, C, Finset.sum_nonneg (fun e _ => hD e), ?_, hfull.2.2, ?_⟩
  · intro n
    obtain ⟨hdom, hmargin, hsupport, hprofile⟩ := hfull.2.1 n
    have hqn : 2*m*T ≤ igRecoveryIndex q₀ P n := by
      unfold igRecoveryIndex
      omega
    have hkn := finite_gh_index_stabilizes hm hT hr hrm hqn
    refine ⟨hdom, ⟨hstructure.1, hmargin, ?_⟩, hprofile⟩
    simpa only [hkn] using hsupport
  · intro n e
    exact (ig_recovery_cell_offset_bound hM A₀ H K B₀ B hH hK e).trans
      (Finset.single_le_sum (fun j _ => hD j) (Finset.mem_univ e))

/-- One period fixed by the common canonical high set works for all
independent orientations, all actual GH seeds and all rational feasible
normalized couplings. No permutation or increment remains a premise. -/
theorem ig_oriented_rational_recovery {m T r q₀ : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hcanon : Fin m → Bool) (hc : highSize hcanon = r)
    (hq₀ : 2*m*T ≤ q₀) (high : Fin T → Fin m → Bool)
    (A₀ : IntegerTensor m T) (B : RealTensor m T)
    (hA₀ : A₀ ∈ integerDomain m T q₀ r)
    (hstructure : ghMinimizerStructure m T r q₀ A₀ high)
    (hB : ghIGLimitFeasible m T r high B) (hrat : igRationalTensor B) :
    let P := igCanonicalPeriod (T := T) r hcanon
    0 < P ∧ ∃ (R : ℕ → IntegerTensor m T) (C : ℝ), 0 ≤ C ∧
      (∀ n : ℕ,
        R n ∈ integerDomain m T (igRecoveryIndex q₀ P n) r ∧
        ghMinimizerStructure m T r (igRecoveryIndex q₀ P n) (R n) high ∧
        (∀ t i, centeredLayerDeviation r (igRecoveryIndex q₀ P n) (R n) high t i =
          centeredLayerDeviation r q₀ A₀ high t i)) ∧
      (∀ e, Tendsto (fun n : ℕ =>
        (R n e : ℝ)/(igRecoveryIndex q₀ P n : ℝ)) atTop (𝓝 (B e))) ∧
      (∀ n e, |(R n e : ℝ)-(igRecoveryIndex q₀ P n : ℝ)*B e| ≤ C) := by
  obtain ⟨σ, B₀, H, _hσdef, _hσ, _hB₀def, _hHdef, hP,
      hB₀, _hrat₀, hH, _hHmass, _hHmargin, _hHsupport, _hHdegree⟩ :=
    ig_oriented_canonical_increment_exists hm hT hr hrm high hcanon hstructure.1 hc
  exact ⟨hP, ig_oriented_recovery_from_increment hm hT hr hrm hq₀ hP
    high A₀ hA₀ hstructure B₀ B H hB₀ hH hB hrat⟩

/-- The recovered ray covers every sufficiently large size in its residue
class. The exact seed profile and bounded cell offset hold at every size. -/
theorem ig_oriented_rational_recovery_class {m T r q₀ : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hcanon : Fin m → Bool) (hc : highSize hcanon = r)
    (hq₀ : 2*m*T ≤ q₀) (high : Fin T → Fin m → Bool)
    (A₀ : IntegerTensor m T) (B : RealTensor m T)
    (hA₀ : A₀ ∈ integerDomain m T q₀ r)
    (hstructure : ghMinimizerStructure m T r q₀ A₀ high)
    (hB : ghIGLimitFeasible m T r high B) (hrat : igRationalTensor B) :
    let P := igCanonicalPeriod (T := T) r hcanon
    0 < P ∧ ∃ C : ℝ, 0 ≤ C ∧ ∀ q : ℕ, q₀ ≤ q → q % P = q₀ % P →
      ∃ A : IntegerTensor m T,
        A ∈ integerDomain m T q r ∧ ghMinimizerStructure m T r q A high ∧
        (∀ t i, centeredLayerDeviation r q A high t i =
          centeredLayerDeviation r q₀ A₀ high t i) ∧
        (∀ e, |(A e : ℝ)-(q : ℝ)*B e| ≤ C) := by
  obtain ⟨hP, R, C, hC, hR, _hlim, hbound⟩ :=
    ig_oriented_rational_recovery hm hT hr hrm hcanon hc hq₀ high A₀ B
      hA₀ hstructure hB hrat
  refine ⟨hP, C, hC, ?_⟩
  intro q hq hmod
  obtain ⟨n, hn⟩ := ig_recovery_index_of_congruence hq hmod
  subst q
  exact ⟨R n, (hR n).1, (hR n).2.1, (hR n).2.2, hbound n⟩

/-- A common high set is actually constructed from r≤m; it is not a datum
that a later uniform-period theorem has to postulate. -/
theorem ig_high_set_exists {m r : ℕ} (hrm : r ≤ m) :
    ∃ hcanon : Fin m → Bool, highSize hcanon = r := by
  classical
  obtain ⟨S, _hS, hcard⟩ := Finset.exists_subset_card_eq
    (s := (Finset.univ : Finset (Fin m))) (by simpa using hrm)
  refine ⟨fun i => decide (i ∈ S), ?_⟩
  have hfilter : Finset.univ.filter
      (fun i : Fin m => decide (i ∈ S) = true) = S := by
    ext i
    simp
  unfold highSize
  rw [hfilter]
  exact hcard

/-- One constructed positive period is chosen before all seed sizes,
independent orientations, natural GH seeds and rational feasible targets.
The recovery covers the whole eventual residue class and has a single
uniform finite cell-offset bound. This is not a tensor-norm limsup theorem. -/
theorem ig_uniform_oriented_rational_recovery {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    ∃ P : ℕ, 0 < P ∧
      ∀ (q₀ : ℕ) (high : Fin T → Fin m → Bool)
        (A₀ : IntegerTensor m T) (B : RealTensor m T),
        2*m*T ≤ q₀ → A₀ ∈ integerDomain m T q₀ r →
        ghMinimizerStructure m T r q₀ A₀ high →
        ghIGLimitFeasible m T r high B → igRationalTensor B →
        ∃ (R : ℕ → IntegerTensor m T) (C : ℝ), 0 ≤ C ∧
          (∀ n : ℕ,
            R n ∈ integerDomain m T (igRecoveryIndex q₀ P n) r ∧
            ghMinimizerStructure m T r (igRecoveryIndex q₀ P n) (R n) high ∧
            (∀ t i, centeredLayerDeviation r (igRecoveryIndex q₀ P n) (R n) high t i =
              centeredLayerDeviation r q₀ A₀ high t i)) ∧
          (∀ e, Tendsto (fun n : ℕ =>
            (R n e : ℝ)/(igRecoveryIndex q₀ P n : ℝ)) atTop (𝓝 (B e))) ∧
          (∀ n e, |(R n e : ℝ)-(igRecoveryIndex q₀ P n : ℝ)*B e| ≤ C) ∧
          (∀ q : ℕ, q₀ ≤ q → q % P = q₀ % P →
            ∃ A : IntegerTensor m T,
              A ∈ integerDomain m T q r ∧ ghMinimizerStructure m T r q A high ∧
              (∀ t i, centeredLayerDeviation r q A high t i =
                centeredLayerDeviation r q₀ A₀ high t i) ∧
              (∀ e, |(A e : ℝ)-(q : ℝ)*B e| ≤ C)) := by
  obtain ⟨hcanon, hc⟩ := ig_high_set_exists hrm.le
  let P := igCanonicalPeriod (T := T) r hcanon
  refine ⟨P, ig_canonical_period_pos hm hT hr hrm hcanon hc, ?_⟩
  intro q₀ high A₀ B hq₀ hA₀ hstructure hB hrat
  obtain ⟨_hP, R, C, hC, hR, hlim, hbound⟩ :=
    ig_oriented_rational_recovery hm hT hr hrm hcanon hc hq₀ high A₀ B
      hA₀ hstructure hB hrat
  refine ⟨R, C, hC, hR, hlim, hbound, ?_⟩
  intro q hq hmod
  obtain ⟨n, hn⟩ := ig_recovery_index_of_congruence hq hmod
  subst q
  exact ⟨R n, (hR n).1, (hR n).2.1, (hR n).2.2, hbound n⟩

end DegreeSix.GeneralTensor

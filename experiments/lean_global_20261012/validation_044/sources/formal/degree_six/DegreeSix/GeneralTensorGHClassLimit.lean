import DegreeSix.GeneralTensorGHClassUpper
import DegreeSix.GeneralTensorEventualUpper
import DegreeSix.GeneralTensorIGPositiveApproximation

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology Classical
open Filter
open DegreeSix.GeneralPopulation.IG

/-- An attained class value lying between zero and a finite real bound is
represented by a nonnegative real number. This only unpacks the already
proved finite attainment; no new candidate is introduced. -/
theorem gh_class_variational_real_value {m T r P s : ℕ} (D L : ℝ)
    (hnonneg : 0 ≤ ghClassVariationalMinimum m T r P s D)
    (hfinite : ghClassVariationalMinimum m T r P s D ≤ (L : EReal)) :
    ∃ M : ℝ, ghClassVariationalMinimum m T r P s D = (M : EReal) ∧ 0 ≤ M := by
  generalize he : ghClassVariationalMinimum m T r P s D = E
  cases E using EReal.rec with
  | bot =>
      rw [he] at hnonneg
      simp at hnonneg
  | coe M =>
      refine ⟨M, rfl, ?_⟩
      rw [he] at hnonneg
      exact EReal.coe_le_coe_iff.mp hnonneg
  | top =>
      rw [he] at hfinite
      simp at hfinite

/-- The G037 class lower bound and any matching eventual upper bound give
convergence of the genuine scaled integer minimum gap along every divergent
size sequence in that class. No gap cluster is assumed. -/
theorem gh_class_gap_tendsto_of_eventual_upper {m T r P s : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (D M : ℝ) (hfamily : ghUniformMinimizerProfileFamily m T r D)
    (hclassmin : ghClassVariationalMinimum m T r P s D = (M : EReal))
    (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (hclass : ∀ᶠ n in atTop, q n % P = s)
    (hupper : ∀ ε : ℝ, 0 < ε →
      ∀ᶠ n in atTop, ghScaledIntegerGap m T r (q n) < M+ε) :
    Tendsto (fun n => ghScaledIntegerGap m T r (q n)) atTop (𝓝 M) := by
  apply tendsto_order.mpr
  constructor
  · intro a ha
    let b : ℝ := (a+M)/2
    have hab : a < b := by dsimp [b]; linarith
    have hbM : b < M := by dsimp [b]; linarith
    have hbelow : (b : EReal) < ghClassVariationalMinimum m T r P s D := by
      rw [hclassmin]
      exact EReal.coe_lt_coe_iff.mpr hbM
    have hlower := gh_class_variational_eventual_lower hm hT hr hrm D hfamily
      q hq hclass b hbelow
    filter_upwards [hlower] with n hn
    exact hab.trans_le hn
  · intro b hb
    have hε : 0 < b-M := by linarith
    have h := hupper (b-M) hε
    filter_upwards [h] with n hn
    linarith

/-- In the exactly split two-mode format the seeded class variational
minimum is zero. The argument uses an actual divergent ray of sizes, the
exact identity of the two natural minima, and the already compiled G037
class lower bound; no minimizer or abstract feasible fiber is postulated. -/
theorem gh_exceptional_class_variational_zero {m r P s : ℕ}
    (hm : 2 ≤ m) (hr : 0 < r) (hrm : r < m)
    (hrem : layerRemainder m 2 r = 0)
    (D : ℝ) (hfamily : ghUniformMinimizerProfileFamily m 2 r D)
    (hP : 0 < P) (hs : s < P) :
    ghClassVariationalMinimum m 2 r P s D = 0 := by
  let q : ℕ → ℕ := igRecoveryIndex s P
  have hq : Tendsto q atTop atTop := ig_recovery_index_tendsto s P hP
  have hclass : ∀ᶠ n in atTop, q n % P = s := by
    apply Filter.Eventually.of_forall
    intro n
    exact (ig_recovery_index_mod s P n).trans (Nat.mod_eq_of_lt hs)
  have hqone : ∀ᶠ n in atTop, 1 ≤ q n :=
    hq.eventually (eventually_ge_atTop 1)
  have hgap : Tendsto (fun n => ghScaledIntegerGap m 2 r (q n))
      atTop (𝓝 (0 : ℝ)) := by
    apply tendsto_const_nhds.congr'
    filter_upwards [hqone] with n hn
    unfold ghScaledIntegerGap
    rw [two_mode_zero_remainder_integer_minimum_eq hm hr hrm hn hrem]
    ring
  have hle : ghClassVariationalMinimum m 2 r P s D ≤ (0 : EReal) :=
    gh_class_variational_bound_on_cluster hm (by norm_num) hr hrm
      D hfamily q hq hclass 0 hgap
  exact le_antisymm hle (gh_class_variational_nonneg
    (by omega : 0 < m) (by norm_num : 0 < 2) D)

/-- In every regular format, one period is chosen before all residue
classes. Each class has a genuinely seeded, finite attained variational
minimum, and the genuine scaled integer minimum gap tends to that value
along every divergent sequence eventually in the class. The rational,
positive dominant targets used in the proof are constructed from the
attained feasible tensor, not postulated in this terminal statement. -/
theorem gh_global_class_variational_limit_regular {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hregular : T = 2 → 0 < layerRemainder m T r) :
    ∃ D : ℝ, 0 ≤ D ∧ ghUniformMinimizerProfileFamily m T r D ∧
      (centeredLayerProfileFamily m T r D).Finite ∧
      ∃ P : ℕ, 0 < P ∧ ∀ s : ℕ, s < P →
        ∃ (high : Fin T → Fin m → Bool) (δ : Potential m T)
          (B : RealTensor m T) (M : ℝ),
          ghClassSeedProfile m T r P s D high δ ∧
          ghIGLimitFeasible m T r high B ∧
          ghClassVariationalMinimum m T r P s D =
            igProfileEnergyGeneral B δ (scalarRootSlope m T r) ∧
          ghClassVariationalMinimum m T r P s D = (M : EReal) ∧
          0 ≤ M ∧
          ∀ (q : ℕ → ℕ), Tendsto q atTop atTop →
            (∀ᶠ n in atTop, q n % P = s) →
            Tendsto (fun n => ghScaledIntegerGap m T r (q n))
              atTop (𝓝 M) := by
  obtain ⟨D, hD, hfamily, hfinite, hclasslower⟩ :=
    gh_global_class_variational_lower hm hT hr hrm
  obtain ⟨P, hP, hclassupper⟩ :=
    gh_uniform_class_integer_upper_of_positive_rational_targets
      hm hT hr hrm hregular
  refine ⟨D, hD, hfamily, hfinite, P, hP, ?_⟩
  intro s hs
  obtain ⟨⟨high, δ, B, L, hseed, hB, hclassmin,
      hnonneg, hfinitevalue⟩, _hlower⟩ := hclasslower P s hP hs
  obtain ⟨M, hM, hM0⟩ :=
    gh_class_variational_real_value D L hnonneg hfinitevalue
  have henergy : igProfileEnergyGeneral B δ (scalarRootSlope m T r) =
      (M : EReal) := hclassmin.symm.trans hM
  have htargets (τ : ℝ) (hτ : 0 < τ) :
      ∃ (high' : Fin T → Fin m → Bool) (δ' : Potential m T)
        (C : RealTensor m T) (b : ℝ),
        ghClassSeedProfile m T r P s D high' δ' ∧
        ghIGLimitFeasible m T r high' C ∧ igRationalTensor C ∧
        0 < b ∧ (∀ e ∈ rowDominantLayerCells high' r, b ≤ C e) ∧
        igProfileEnergyGeneral C δ' (scalarRootSlope m T r) ≤
          ((M+τ : ℝ) : EReal) := by
    obtain ⟨C, hC, hrat, ⟨b, hb, hfloor⟩, hCenergy⟩ :=
      gh_ig_positive_rational_energy_approx hm hT hr hrm high
        (gh_class_seed_high_sizes hseed) B hB δ
        (scalarRootSlope m T r) M henergy.le τ hτ
    exact ⟨high, δ, C, b, hseed, hC, hrat, hb, hfloor, hCenergy⟩
  refine ⟨high, δ, B, M, hseed, hB, hclassmin, hM, hM0, ?_⟩
  intro q hq hclass
  apply gh_class_gap_tendsto_of_eventual_upper hm hT hr hrm D M
    hfamily hM q hq hclass
  intro ε hε
  exact hclassupper s hs D hD M htargets q hq hclass ε hε

/-- The two-mode zero-remainder case needs no positive-support coercivity:
the genuine integer gap is exactly zero at every positive size. One profile
family and a positive period are still chosen before its class. -/
theorem gh_global_class_variational_limit_exceptional {m r : ℕ}
    (hm : 2 ≤ m) (hr : 0 < r) (hrm : r < m)
    (hrem : layerRemainder m 2 r = 0) :
    ∃ D : ℝ, 0 ≤ D ∧ ghUniformMinimizerProfileFamily m 2 r D ∧
      (centeredLayerProfileFamily m 2 r D).Finite ∧
      ∃ P : ℕ, 0 < P ∧ ∀ s : ℕ, s < P →
        ∃ (high : Fin 2 → Fin m → Bool) (δ : Potential m 2)
          (B : RealTensor m 2) (M : ℝ),
          ghClassSeedProfile m 2 r P s D high δ ∧
          ghIGLimitFeasible m 2 r high B ∧
          ghClassVariationalMinimum m 2 r P s D =
            igProfileEnergyGeneral B δ (scalarRootSlope m 2 r) ∧
          ghClassVariationalMinimum m 2 r P s D = (M : EReal) ∧
          0 ≤ M ∧
          ∀ (q : ℕ → ℕ), Tendsto q atTop atTop →
            (∀ᶠ n in atTop, q n % P = s) →
            Tendsto (fun n => ghScaledIntegerGap m 2 r (q n))
              atTop (𝓝 M) := by
  obtain ⟨D, hD, hfamily, hfinite, hclasslower⟩ :=
    gh_global_class_variational_lower (T := 2) hm (by norm_num) hr hrm
  refine ⟨D, hD, hfamily, hfinite, 1, by norm_num, ?_⟩
  intro s hs
  obtain ⟨⟨high, δ, B, _L, hseed, hB, hclassmin,
      _hnonneg, _hfinitevalue⟩, _hlower⟩ :=
    hclasslower 1 s (by norm_num) hs
  have hzero : ghClassVariationalMinimum m 2 r 1 s D = 0 :=
    gh_exceptional_class_variational_zero hm hr hrm hrem D hfamily
      (by norm_num) hs
  refine ⟨high, δ, B, 0, hseed, hB, hclassmin, hzero, by norm_num, ?_⟩
  intro q hq _hclass
  have hqone : ∀ᶠ n in atTop, 1 ≤ q n :=
    hq.eventually (eventually_ge_atTop 1)
  apply tendsto_const_nhds.congr'
  filter_upwards [hqone] with n hn
  unfold ghScaledIntegerGap
  rw [two_mode_zero_remainder_integer_minimum_eq hm hr hrm hn hrem]
  ring

/-- For every fixed nontrivial GH format, one finite profile family and
one positive period are chosen before all residue classes. The seeded
variational minimum is finite and attained in each class, and equals the
limit of the genuine scaled integer minimum gap along every divergent
sequence eventually in that class. Regular formats use positive rational
recovery; the exceptional matrix format uses exact minimum equality. -/
theorem gh_global_class_variational_limit {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    ∃ D : ℝ, 0 ≤ D ∧ ghUniformMinimizerProfileFamily m T r D ∧
      (centeredLayerProfileFamily m T r D).Finite ∧
      ∃ P : ℕ, 0 < P ∧ ∀ s : ℕ, s < P →
        ∃ (high : Fin T → Fin m → Bool) (δ : Potential m T)
          (B : RealTensor m T) (M : ℝ),
          ghClassSeedProfile m T r P s D high δ ∧
          ghIGLimitFeasible m T r high B ∧
          ghClassVariationalMinimum m T r P s D =
            igProfileEnergyGeneral B δ (scalarRootSlope m T r) ∧
          ghClassVariationalMinimum m T r P s D = (M : EReal) ∧
          0 ≤ M ∧
          ∀ (q : ℕ → ℕ), Tendsto q atTop atTop →
            (∀ᶠ n in atTop, q n % P = s) →
            Tendsto (fun n => ghScaledIntegerGap m T r (q n))
              atTop (𝓝 M) := by
  by_cases hregular : T = 2 → 0 < layerRemainder m T r
  · exact gh_global_class_variational_limit_regular hm hT hr hrm hregular
  · have hT2 : T = 2 := by
      by_contra hne
      apply hregular
      intro ht
      exact False.elim (hne ht)
    have hrem : layerRemainder m T r = 0 := by
      by_contra hne
      apply hregular
      intro _
      omega
    subst T
    exact gh_global_class_variational_limit_exceptional hm hr hrm hrem

end DegreeSix.GeneralTensor

import DegreeSix.GeneralTensorGHClassVariationalData
import DegreeSix.GeneralTensorGHMinimizerUniformExtraction
import DegreeSix.GeneralTensorGHMinimizerIGCluster

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- A fixed extracted profile has an actual natural seed in an eventually
prescribed residue class. The seed is one member of the true minimizer
subsequence past the GH stabilization threshold. -/
theorem gh_class_seed_of_fixed_minimizer_subsequence {m T r P s : ℕ}
    (D : ℝ) (q : ℕ → ℕ) (A : ℕ → IntegerTensor m T)
    (high : Fin T → Fin m → Bool) (δ : Potential m T)
    (φ : ℕ → ℕ) (hφ : StrictMono φ)
    (hδmem : δ ∈ centeredLayerProfileFamily m T r D)
    (hqφ : Tendsto (fun n => q (φ n)) atTop atTop)
    (hclass : ∀ᶠ n in atTop, q n % P = s)
    (hfixed : ∀ n, A (φ n) ∈ integerDomain m T (q (φ n)) r ∧
      norm (integerToReal (A (φ n))) = integerMinimum m T (q (φ n)) r ∧
      ghMinimizerStructure m T r (q (φ n)) (A (φ n)) high ∧
      (fun t i => centeredLayerDeviation r (q (φ n))
        (A (φ n)) high t i) = δ) :
    ghClassSeedProfile m T r P s D high δ := by
  have hclassφ : ∀ᶠ n in atTop, q (φ n) % P = s :=
    hφ.tendsto_atTop.eventually hclass
  have hlarge : ∀ᶠ n in atTop, 2*m*T ≤ q (φ n) :=
    hqφ.eventually (eventually_ge_atTop (2*m*T))
  obtain ⟨n, hnlarge, hnclass⟩ := (hlarge.and hclassφ).exists
  refine ⟨hδmem, q (φ n), A (φ n), hnlarge, hnclass,
    (hfixed n).1, (hfixed n).2.2.1, (hfixed n).2.2.2⟩

/-- A true minimizer cluster in a fixed arithmetic class yields a seeded
pair, a closed IG coupling, and a finite energy lower bound for the
cluster. The strict subsequence and its actual scaled-gap limit are retained
for the classwise global liminf argument. -/
theorem gh_integer_minimizer_class_seed_cluster {m T r P s : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (D : ℝ)
    (hfamily : ∃ Q : ℕ, 1 ≤ Q ∧
      ∀ q : ℕ, Q ≤ q →
        ∀ A : IntegerTensor m T, A ∈ integerDomain m T q r →
          norm (integerToReal A) = integerMinimum m T q r →
          ∃ high : Fin T → Fin m → Bool,
            ghMinimizerStructure m T r q A high ∧
            (fun t i => centeredLayerDeviation r q A high t i) ∈
              centeredLayerProfileFamily m T r D)
    (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (A : ℕ → IntegerTensor m T)
    (hA : ∀ᶠ n in atTop, A n ∈ integerDomain m T (q n) r)
    (hmin : ∀ᶠ n in atTop,
      norm (integerToReal (A n)) = integerMinimum m T (q n) r)
    (hclass : ∀ᶠ n in atTop, q n % P = s) :
    ∃ (C : ℝ) (high : Fin T → Fin m → Bool)
      (δ : Potential m T) (B : RealTensor m T) (L : ℝ)
      (φ : ℕ → ℕ),
      0 ≤ C ∧ StrictMono φ ∧
      ghClassSeedProfile m T r P s D high δ ∧
      ghIGLimitFeasible m T r high B ∧
      amplitudeCenteredGeneral δ ∧
      igProfileEnergyGeneral B δ (scalarRootSlope m T r) ≤ (L : EReal) ∧
      Tendsto (fun n => q (φ n)) atTop atTop ∧
      Tendsto (fun n => (q (φ n) : ℝ)^3 *
        (norm (integerToReal (A (φ n))) -
          relaxedMinimum m T (q (φ n)) r)) atTop (𝓝 L) ∧
      0 ≤ L ∧ L ≤ C := by
  obtain ⟨C, high, δ, B, L, φ, hC, hφ, hδmem,
    hqφ, hfixed, hB, hgap, hL0, hLC⟩ :=
    gh_integer_minimizer_joint_cluster_of_family hm hT hr hrm D
      hfamily q hq A hA hmin
  have hseed := gh_class_seed_of_fixed_minimizer_subsequence D q A
    high δ φ hφ hδmem hqφ hclass hfixed
  let q₁ : ℕ → ℕ := fun n => q (φ n)
  let A₁ : ℕ → IntegerTensor m T := fun n => A (φ n)
  have hh : ∀ t, highSize (high t) = r := by
    intro t
    exact ((hfixed 0).2.2.1).1 t
  have hstructure : ∀ᶠ n in atTop,
      A₁ n ∈ integerDomain m T (q₁ n) r ∧
      (∀ t i, naturalMargin (A₁ n) t i =
        if high t i = true then q₁ n + 1 else q₁ n) ∧
      (∀ e, rowHighCount high e ≠ finiteGHK m T r (q₁ n) →
        rowHighCount high e ≠ finiteGHK m T r (q₁ n) + 1 →
          A₁ n e = 0) := by
    apply Filter.Eventually.of_forall
    intro n
    obtain ⟨hAn, _, hs, _⟩ := hfixed n
    exact ⟨hAn, hs.2.1, hs.2.2⟩
  have hcell : ∀ e, Tendsto (fun n => (A₁ n e : ℝ) / (q₁ n : ℝ))
      atTop (𝓝 (B e)) := by
    intro e
    exact hB e
  have hprofile : ∀ t i, Tendsto
      (fun n => centeredLayerDeviation r (q₁ n) (A₁ n) high t i)
      atTop (𝓝 (δ t i)) := by
    intro t i
    have heq : (fun n => centeredLayerDeviation r (q₁ n) (A₁ n) high t i) =
        (fun _ : ℕ => δ t i) := by
      funext n
      exact congrFun (congrFun (hfixed n).2.2.2 t) i
    rw [heq]
    exact tendsto_const_nhds
  have hnonneg := gh_limit_tensor_nonneg q₁ A₁ B hcell
  have hmarginNatural : ∀ᶠ n in atTop,
      ∀ t i, naturalMargin (A₁ n) t i =
        if high t i = true then q₁ n+1 else q₁ n := by
    filter_upwards [hstructure] with n hs
    exact hs.2.1
  have hmargin := gh_limit_tensor_unit_margins q₁ hqφ A₁ B high
    hmarginNatural hcell
  have hsupportNatural : ∀ᶠ n in atTop, ∀ e,
      rowHighCount high e ≠ finiteGHK m T r (q₁ n) →
      rowHighCount high e ≠ finiteGHK m T r (q₁ n)+1 → A₁ n e = 0 := by
    filter_upwards [hstructure] with n hs
    exact hs.2.2
  have hsupport := gh_limit_tensor_central_support hm hT hr hrm
    q₁ hqφ A₁ B high hsupportNatural hcell
  have hdegree := gh_limit_tensor_lower_degrees hm hT hr hrm
    q₁ hqφ A₁ B high δ hcell hprofile
  have hmass := gh_limit_tensor_mass (show 0 < T by omega) B hmargin
  have hfeasible : ghIGLimitFeasible m T r high B :=
    ⟨hnonneg, hmass, hmargin, hsupport, hdegree⟩
  have hcenter := gh_limit_profile_centered_of_structure hm hT hr hrm
    q₁ hqφ A₁ high hh δ hstructure hprofile
  have hgap₁ : Tendsto (fun n => (q₁ n : ℝ)^3 *
      (norm (integerToReal (A₁ n)) - relaxedMinimum m T (q₁ n) r))
      atTop (𝓝 L) := hgap
  have henergy := gh_singular_ig_finite_cluster_bound hm hT hr hrm
    high hh q₁ hqφ A₁ B δ hstructure hcell hprofile L hgap₁
  exact ⟨C, high, δ, B, L, φ, hC, hφ, hseed, hfeasible,
    hcenter, henergy, hqφ, hgap, hL0, hLC⟩

/-- Each prescribed residue class has an actually seeded, IG-feasible
finite-energy cluster with profile in the one fixed G034 family. The true
integer minimizers along the class are constructed by attainment. -/
theorem gh_class_seed_feasible_energy_bounded_on_ray {m T r P s : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (D : ℝ)
    (hfamily : ∃ Q : ℕ, 1 ≤ Q ∧
      ∀ q : ℕ, Q ≤ q →
        ∀ A : IntegerTensor m T, A ∈ integerDomain m T q r →
          norm (integerToReal A) = integerMinimum m T q r →
          ∃ high : Fin T → Fin m → Bool,
            ghMinimizerStructure m T r q A high ∧
            (fun t i => centeredLayerDeviation r q A high t i) ∈
              centeredLayerProfileFamily m T r D)
    (hP : 0 < P) (hs : s < P) :
    ∃ (C : ℝ) (high : Fin T → Fin m → Bool)
      (δ : Potential m T) (B : RealTensor m T) (L : ℝ),
      0 ≤ C ∧
      ghClassSeedProfile m T r P s D high δ ∧
      ghIGLimitFeasible m T r high B ∧
      amplitudeCenteredGeneral δ ∧
      igProfileEnergyGeneral B δ (scalarRootSlope m T r) ≤ (L : EReal) ∧
      igProfileEnergyGeneral B δ (scalarRootSlope m T r) ≤ (C : EReal) ∧
      0 ≤ L ∧ L ≤ C := by
  let q : ℕ → ℕ := igRecoveryIndex s P
  have hq : Tendsto q atTop atTop := ig_recovery_index_tendsto s P hP
  obtain ⟨A, hA⟩ := gh_integer_minimizer_sequence (show 0 < m by omega)
    (m := m) (T := T) (r := r) q
  have hAdomain : ∀ᶠ n in atTop,
      A n ∈ integerDomain m T (q n) r :=
    Filter.Eventually.of_forall (fun n => (hA n).1)
  have hAmin : ∀ᶠ n in atTop,
      norm (integerToReal (A n)) = integerMinimum m T (q n) r :=
    Filter.Eventually.of_forall (fun n => (hA n).2)
  have hclass : ∀ᶠ n in atTop, q n % P = s := by
    apply Filter.Eventually.of_forall
    intro n
    exact (ig_recovery_index_mod s P n).trans (Nat.mod_eq_of_lt hs)
  obtain ⟨C, high, δ, B, L, _, hC, _, hseed, hfeasible,
    hcenter, henergy, _, _, hL0, hLC⟩ :=
    gh_integer_minimizer_class_seed_cluster hm hT hr hrm D hfamily
      q hq A hAdomain hAmin hclass
  have henergyC : igProfileEnergyGeneral B δ (scalarRootSlope m T r) ≤
      (C : EReal) := henergy.trans (EReal.coe_le_coe_iff.mpr hLC)
  exact ⟨C, high, δ, B, L, hC, hseed, hfeasible, hcenter,
    henergy, henergyC, hL0, hLC⟩

end DegreeSix.GeneralTensor

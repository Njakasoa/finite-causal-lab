import DegreeSix.GeneralTensorGHMinimizerExtraction

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- The finite integer domain has a genuine minimizer at every size, hence
along any prescribed size sequence. This is an existence theorem, not a
near-minimizer candidate assumption. -/
theorem gh_integer_minimizer_sequence {m T r : ℕ} (hm : 0 < m)
    (q : ℕ → ℕ) :
    ∃ A : ℕ → IntegerTensor m T,
      ∀ n, A n ∈ integerDomain m T (q n) r ∧
        norm (integerToReal (A n)) = integerMinimum m T (q n) r := by
  have h (n : ℕ) : ∃ A : IntegerTensor m T,
      A ∈ integerDomain m T (q n) r ∧
        norm (integerToReal A) = integerMinimum m T (q n) r := by
    obtain ⟨A, hA, _, he⟩ := integer_minimum_attained (q := q n) (r := r) hm
    exact ⟨A, hA, he.symm⟩
  exact Classical.axiomOfChoice h

/-- The extracted GH cluster is a genuine closed IG coupling/profile pair.
Its physical variational energy is bounded by the cluster of the true norm
gap, hence finite. No cellwise positivity or connectedness is assumed. -/
theorem gh_integer_minimizer_ig_cluster {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (A : ℕ → IntegerTensor m T)
    (hA : ∀ᶠ n in atTop, A n ∈ integerDomain m T (q n) r)
    (hmin : ∀ᶠ n in atTop,
      norm (integerToReal (A n)) = integerMinimum m T (q n) r) :
    ∃ (C D : ℝ) (high : Fin T → Fin m → Bool)
      (δ : Potential m T) (B : RealTensor m T) (L : ℝ)
      (φ : ℕ → ℕ),
      0 ≤ C ∧ 0 ≤ D ∧ StrictMono φ ∧
      δ ∈ centeredLayerProfileFamily m T r D ∧
      Tendsto (fun n => q (φ n)) atTop atTop ∧
      ghIGLimitFeasible m T r high B ∧
      amplitudeCenteredGeneral δ ∧
      igProfileEnergyGeneral B δ (scalarRootSlope m T r) ≤ (L : EReal) ∧
      igProfileEnergyGeneral B δ (scalarRootSlope m T r) ≤ (C : EReal) ∧
      0 ≤ L ∧ L ≤ C := by
  obtain ⟨C, D, high, δ, B, L, φ, hC, hD, hφ, hδmem,
    hqφ, hfixed, hB, hgap, hL0, hLC⟩ :=
    gh_integer_minimizer_joint_cluster hm hT hr hrm q hq A hA hmin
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
  have henergyC : igProfileEnergyGeneral B δ (scalarRootSlope m T r) ≤
      (C : EReal) := henergy.trans (EReal.coe_le_coe_iff.mpr hLC)
  exact ⟨C, D, high, δ, B, L, φ, hC, hD, hφ, hδmem, hqφ,
    hfeasible, hcenter, henergy, henergyC, hL0, hLC⟩

/-- Nonemptiness of the closed IG feasible/profile class with a finite
energy bound follows from actual integer minimizers at every prescribed
divergent size. There is no seed or cluster premise. -/
theorem gh_ig_feasible_energy_bounded_on_size_sequence {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (q : ℕ → ℕ) (hq : Tendsto q atTop atTop) :
    ∃ (C D : ℝ) (high : Fin T → Fin m → Bool)
      (δ : Potential m T) (B : RealTensor m T) (L : ℝ),
      0 ≤ C ∧ 0 ≤ D ∧
      δ ∈ centeredLayerProfileFamily m T r D ∧
      ghIGLimitFeasible m T r high B ∧
      amplitudeCenteredGeneral δ ∧
      igProfileEnergyGeneral B δ (scalarRootSlope m T r) ≤ (L : EReal) ∧
      igProfileEnergyGeneral B δ (scalarRootSlope m T r) ≤ (C : EReal) ∧
      0 ≤ L ∧ L ≤ C := by
  obtain ⟨A, hA⟩ := gh_integer_minimizer_sequence (show 0 < m by omega)
    (m := m) (T := T) (r := r) q
  have hAdomain : ∀ᶠ n in atTop,
      A n ∈ integerDomain m T (q n) r :=
    Filter.Eventually.of_forall (fun n => (hA n).1)
  have hAmin : ∀ᶠ n in atTop,
      norm (integerToReal (A n)) = integerMinimum m T (q n) r :=
    Filter.Eventually.of_forall (fun n => (hA n).2)
  obtain ⟨C, D, high, δ, B, L, _, hC, hD, _, hδmem, _,
    hfeasible, hcenter, henergy, henergyC, hL0, hLC⟩ :=
    gh_integer_minimizer_ig_cluster hm hT hr hrm q hq A hAdomain hAmin
  exact ⟨C, D, high, δ, B, L, hC, hD, hδmem, hfeasible,
    hcenter, henergy, henergyC, hL0, hLC⟩

/-- The preceding nonemptiness and finite-energy certificate applies to
each positive-period arithmetic ray, without an assumed integer seed. -/
theorem gh_ig_feasible_energy_bounded_on_residue_ray {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (q₀ P : ℕ) (hP : 0 < P) :
    ∃ (C D : ℝ) (high : Fin T → Fin m → Bool)
      (δ : Potential m T) (B : RealTensor m T) (L : ℝ),
      0 ≤ C ∧ 0 ≤ D ∧
      δ ∈ centeredLayerProfileFamily m T r D ∧
      ghIGLimitFeasible m T r high B ∧
      amplitudeCenteredGeneral δ ∧
      igProfileEnergyGeneral B δ (scalarRootSlope m T r) ≤ (L : EReal) ∧
      igProfileEnergyGeneral B δ (scalarRootSlope m T r) ≤ (C : EReal) ∧
      0 ≤ L ∧ L ≤ C := by
  exact gh_ig_feasible_energy_bounded_on_size_sequence hm hT hr hrm
    (igRecoveryIndex q₀ P) (ig_recovery_index_tendsto q₀ P hP)

end DegreeSix.GeneralTensor

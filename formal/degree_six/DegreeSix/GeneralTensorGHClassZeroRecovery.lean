import DegreeSix.GeneralTensorGHClassPositivity
import DegreeSix.GeneralTensorGHClassLimit

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology Classical
open Filter

/-- Congruence in a finer period implies congruence in every divisor. -/
theorem gh_class_congruence_of_period_dvd {P Q q s : ℕ}
    (hdiv : Q ∣ P) (hmod : q % P = s) : q % Q = s % Q := by
  rw [← hmod, Nat.mod_mod_of_dvd q hdiv]

/-- The actual natural witness of a seed survives passage to a coarser
arithmetic class. Its orientation and centered profile are unchanged. -/
theorem gh_class_seed_of_period_dvd {m T r P Q s : ℕ} {D : ℝ}
    (hdiv : Q ∣ P) {high : Fin T → Fin m → Bool} {δ : Potential m T}
    (hseed : ghClassSeedProfile m T r P s D high δ) :
    ghClassSeedProfile m T r Q (s % Q) D high δ := by
  obtain ⟨hmem, q, A, hq, hmod, hA, hs, hδ⟩ := hseed
  exact ⟨hmem, q, A, hq, gh_class_congruence_of_period_dvd hdiv hmod,
    hA, hs, hδ⟩

/-- Refining the arithmetic class only restricts the genuinely seeded
domain, so its extended variational minimum cannot decrease. -/
theorem gh_class_variational_le_of_period_dvd {m T r P Q s : ℕ}
    (D : ℝ) (hdiv : Q ∣ P) :
    ghClassVariationalMinimum m T r Q (s % Q) D ≤
      ghClassVariationalMinimum m T r P s D := by
  unfold ghClassVariationalMinimum
  apply le_iInf
  intro p
  apply le_iInf
  intro B
  exact gh_class_variational_le_test D p.1.1 p.1.2
    (gh_class_seed_of_period_dvd hdiv p.2) B.1 B.2

/-- A period supports exact eventual attainment in every zero-energy
class. This records the property proved below, not a seed or recovery
assumption in the final global theorem. -/
def ghClassZeroRecoveryPeriod (m T r P : ℕ) : Prop :=
  ∀ (s : ℕ) (D : ℝ), ghClassVariationalMinimum m T r P s D = 0 →
    ∃ q₀ : ℕ, 2*m*T ≤ q₀ ∧ ∀ q : ℕ, q₀ ≤ q → q % P = s →
      integerMinimum m T q r = relaxedMinimum m T q r

/-- G038 constructs one positive period before all classes and profile
bounds. Every multiple has exact eventual attainment in each zero class.
The proof recovers actual natural tensors with profile exactly zero toward
the transported rational canonical target. Their norm equals the relaxed
minimum by the finite GH certificate; the true integer minimum is then
squeezed between the relaxed value and the recovered competitor. -/
theorem gh_uniform_zero_class_recovery_period {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    ∃ R : ℕ, 0 < R ∧ ∀ P : ℕ, R ∣ P → ghClassZeroRecoveryPeriod m T r P := by
  obtain ⟨R, hR, hrecover⟩ := ig_uniform_oriented_rational_recovery hm hT hr hrm
  refine ⟨R, hR, ?_⟩
  intro P hdiv s D hzero
  obtain ⟨high, hseed⟩ :=
    (gh_class_variational_eq_zero_iff_zero_seed hm hT hr hrm D).mp hzero
  let t₀ : Fin T := ⟨0, by omega⟩
  have hh := gh_class_seed_high_sizes hseed
  obtain ⟨σ, B, H, _, _, _, _, _, hB, hrat, _⟩ :=
    ig_oriented_canonical_increment_exists hm hT hr hrm high (high t₀)
      hh (hh t₀)
  obtain ⟨_, q₀, A₀, hq₀, hmod₀, hA₀, hs₀, hzero₀⟩ := hseed
  obtain ⟨_ray, _C, _hC, _hray, _hlim, _hbound, hcover⟩ :=
    hrecover q₀ high A₀ B hq₀ hA₀ hs₀ hB hrat
  refine ⟨q₀, hq₀, ?_⟩
  intro q hq hmod
  have hmodR : q % R = q₀ % R :=
    (gh_class_congruence_of_period_dvd hdiv hmod).trans
      (gh_class_congruence_of_period_dvd hdiv hmod₀).symm
  obtain ⟨A, hA, hs, hprofile, _hoffset⟩ := hcover q hq hmodR
  have hzeroq : (fun t i => centeredLayerDeviation r q A high t i) =
      (fun _ _ => 0) := by
    funext t i
    exact (hprofile t i).trans (congrFun (congrFun hzero₀ t) i)
  have hq1 : 1 ≤ q := by have hlarge := hq₀.trans hq; nlinarith
  have heq := gh_structured_zero_profile_relaxed_minimizer
    hm hT hq1 hr hrm A hA high hs hzeroq
  have hupper := integer_minimum_le (by omega : 0 < m) hA
  rw [heq] at hupper
  exact le_antisymm hupper (relaxed_le_integer (by omega) (by omega))

/-- At every constructed recovery period, zero class energy is equivalent
to exact equality of the true minima at all sufficiently large sizes in
that class. The reverse implication uses one actual size on the infinite
ray and the already compiled arithmetic classification. -/
theorem gh_class_zero_iff_eventual_minimum_eq {m T r P s : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (D : ℝ) (hD : 0 ≤ D) (hP : 0 < P) (hs : s < P)
    (hrecover : ghClassZeroRecoveryPeriod m T r P) :
    ghClassVariationalMinimum m T r P s D = 0 ↔
      ∃ q₀ : ℕ, 2*m*T ≤ q₀ ∧ ∀ q : ℕ, q₀ ≤ q → q % P = s →
        integerMinimum m T q r = relaxedMinimum m T q r := by
  constructor
  · exact hrecover s D
  · rintro ⟨q₀, hq₀, hexact⟩
    let q : ℕ := igRecoveryIndex s P q₀
    have hqq : q₀ ≤ q := by
      have hp := Nat.le_mul_of_pos_left q₀ hP
      dsimp [q, igRecoveryIndex]
      omega
    have hmod : q % P = s :=
      (ig_recovery_index_mod s P q₀).trans (Nat.mod_eq_of_lt hs)
    exact (gh_class_variational_eq_zero_iff_integer_minimum_eq
      hm hT hr hrm D hD).mpr ⟨q, hq₀.trans hqq, hmod, hexact q hqq hmod⟩

/-- One finite profile family and one positive common period are chosen
before all classes. G039's class limit and finite attained value survive
the period refinement; G038 additionally gives exact eventual attainment
in precisely the zero-energy classes. The two periods are combined by a
product, with no unproved identification of their existential witnesses.
The conclusion covers every format, including the zero-remainder matrix
exception, and every divergent sequence eventually in the chosen class. -/
theorem gh_global_class_variational_limit_and_zero_recovery {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    ∃ D : ℝ, 0 ≤ D ∧ ghUniformMinimizerProfileFamily m T r D ∧
      (centeredLayerProfileFamily m T r D).Finite ∧
      ∃ P : ℕ, 0 < P ∧ ghClassZeroRecoveryPeriod m T r P ∧
        ∀ s : ℕ, s < P →
        ∃ (high : Fin T → Fin m → Bool) (δ : Potential m T)
          (B : RealTensor m T) (C : ℝ),
          ghClassSeedProfile m T r P s D high δ ∧
          ghIGLimitFeasible m T r high B ∧
          ghClassVariationalMinimum m T r P s D =
            igProfileEnergyGeneral B δ (scalarRootSlope m T r) ∧
          ghClassVariationalMinimum m T r P s D = (C : EReal) ∧
          0 ≤ C ∧
          (C = 0 ↔ ∃ q₀ : ℕ, 2*m*T ≤ q₀ ∧
            ∀ q : ℕ, q₀ ≤ q → q % P = s →
              integerMinimum m T q r = relaxedMinimum m T q r) ∧
          ∀ (q : ℕ → ℕ), Tendsto q atTop atTop →
            (∀ᶠ n in atTop, q n % P = s) →
            Tendsto (fun n => ghScaledIntegerGap m T r (q n)) atTop (𝓝 C) := by
  obtain ⟨D, hD, hfamily, hfinite, Q, hQ, hclasses⟩ :=
    gh_global_class_variational_limit hm hT hr hrm
  obtain ⟨R, hR, hzeroRecovery⟩ := gh_uniform_zero_class_recovery_period hm hT hr hrm
  let P : ℕ := Q*R
  have hP : 0 < P := Nat.mul_pos hQ hR
  have hdivQ : Q ∣ P := ⟨R, rfl⟩
  have hdivR : R ∣ P := ⟨Q, by dsimp [P]; ring⟩
  have hzeroP := hzeroRecovery P hdivR
  refine ⟨D, hD, hfamily, hfinite, P, hP, hzeroP, ?_⟩
  intro s hs
  obtain ⟨_highQ, _δQ, _BQ, C, _hseedQ, _hBQ, _henergyQ,
      hvalueQ, hC, hlimitQ⟩ := hclasses (s % Q) (Nat.mod_lt s hQ)
  let qray : ℕ → ℕ := igRecoveryIndex s P
  have hqray : Tendsto qray atTop atTop := ig_recovery_index_tendsto s P hP
  have hclassP : ∀ᶠ n in atTop, qray n % P = s := by
    apply Filter.Eventually.of_forall
    intro n
    exact (ig_recovery_index_mod s P n).trans (Nat.mod_eq_of_lt hs)
  have hclassQ : ∀ᶠ n in atTop, qray n % Q = s % Q := by
    filter_upwards [hclassP] with n hn
    exact gh_class_congruence_of_period_dvd hdivQ hn
  have hgapray := hlimitQ qray hqray hclassQ
  have hupper : ghClassVariationalMinimum m T r P s D ≤ (C : EReal) :=
    gh_class_variational_bound_on_cluster hm hT hr hrm D hfamily
      qray hqray hclassP C hgapray
  have hlower : (C : EReal) ≤ ghClassVariationalMinimum m T r P s D := by
    rw [← hvalueQ]
    exact gh_class_variational_le_of_period_dvd D hdivQ
  have hvalue := le_antisymm hupper hlower
  obtain ⟨_L, high₀, δ₀, B₀, _L₀, _hL, hseed₀, hB₀, _hcenter,
      _henergy₀, _henergyL, _hL₀, _hbound⟩ :=
    gh_class_seed_feasible_energy_bounded_on_ray hm hT hr hrm D hfamily hP hs
  obtain ⟨high, δ, B, hseed, hB, henergy⟩ :=
    gh_class_variational_minimum_attained D ⟨high₀, δ₀, B₀, hseed₀, hB₀⟩
  have hzero : C = 0 ↔ ghClassVariationalMinimum m T r P s D = 0 := by
    constructor
    · intro hz
      rw [hvalue, hz]
      rfl
    · intro hz
      have he : (C : EReal) = ((0 : ℝ) : EReal) := hvalue.symm.trans hz
      exact_mod_cast he
  refine ⟨high, δ, B, C, hseed, hB, henergy, hvalue, hC,
    hzero.trans (gh_class_zero_iff_eventual_minimum_eq
      hm hT hr hrm D hD hP hs hzeroP), ?_⟩
  intro q hq hclass
  apply hlimitQ q hq
  filter_upwards [hclass] with n hn
  exact gh_class_congruence_of_period_dvd hdivQ hn

end DegreeSix.GeneralTensor

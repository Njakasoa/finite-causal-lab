import DegreeSix.GeneralRationalAffineDensity
import DegreeSix.GeneralTensorIGRationalRecovery

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter
open DegreeSix.GeneralPopulation.IG

/-- The complete affine IG equations: mass, all modewise margins and all
lower-layer degrees. Cell support is preserved separately and exactly. -/
inductive IGAffineConstraint (m T : ℕ) where
  | totalMass
  | unitMargin (t : Fin T) (i : Fin m)
  | lowerDegree (t : Fin T) (i : Fin m)
  deriving Fintype, DecidableEq

/-- The actual lower-degree slope, expressed in ℚ before scalar extension.
Natural divisions are NOT used. -/
def igRationalLowerDegreeSlope (m T r : ℕ)
    (high : Fin T → Fin m → Bool) (t : Fin T) (i : Fin m) : ℚ :=
  if high t i = true then
    (layerIndex m T r : ℚ) *
      ((m : ℚ)-(layerRemainder m T r : ℚ)) /
      ((T : ℚ)*(r : ℚ))
  else
    ((T-layerIndex m T r : ℕ) : ℚ) *
      ((m : ℚ)-(layerRemainder m T r : ℚ)) /
      ((T : ℚ)*((m-r : ℕ) : ℚ))

theorem ig_rational_lower_degree_slope_cast (m T r : ℕ)
    (high : Fin T → Fin m → Bool) (t : Fin T) (i : Fin m) :
    (igRationalLowerDegreeSlope m T r high t i : ℝ) =
      igLowerDegreeSlope m T r high t i := by
  unfold igRationalLowerDegreeSlope igLowerDegreeSlope
  split_ifs <;> push_cast <;> rfl

/-- The rational matrix defining the IG affine fiber, constructed from the
actual independent modewise high sets. -/
def igAffineCoefficient {m T : ℕ} (r : ℕ)
    (high : Fin T → Fin m → Bool) : IGAffineConstraint m T → Cell m T → ℚ
  | .totalMass, _ => 1
  | .unitMargin t i, e => if e t = i then 1 else 0
  | .lowerDegree t i, e =>
      if rowHighCount high e = layerIndex m T r ∧ e t = i then 1 else 0

/-- Rational right hand side of every actual affine IG equation. -/
def igAffineRightHandSide {m T : ℕ} (r : ℕ)
    (high : Fin T → Fin m → Bool) : IGAffineConstraint m T → ℚ
  | .totalMass => m
  | .unitMargin _ _ => 1
  | .lowerDegree t i => igRationalLowerDegreeSlope m T r high t i

/-- Read the actual affine equations from full IG feasibility. -/
theorem gh_ig_feasible_affine_equations {m T r : ℕ}
    (high : Fin T → Fin m → Bool) (B : RealTensor m T)
    (hB : ghIGLimitFeasible m T r high B) :
    ∀ k, ∑ e, (igAffineCoefficient r high k e : ℝ) * B e =
      (igAffineRightHandSide r high k : ℝ) := by
  intro k
  cases k with
  | totalMass => simpa [igAffineCoefficient, igAffineRightHandSide, mass] using hB.2.1
  | unitMargin t i =>
      simpa [igAffineCoefficient, igAffineRightHandSide, margin, apply_ite, ite_mul] using hB.2.2.1 t i
  | lowerDegree t i =>
      simpa [igAffineCoefficient, igAffineRightHandSide, rowLayerMargin, apply_ite, ite_mul,
        ite_and, ig_rational_lower_degree_slope_cast] using hB.2.2.2.2 t i

/-- Recover all affine IG equations from the constructed rational matrix. -/
theorem gh_ig_affine_equations_data {m T r : ℕ}
    (high : Fin T → Fin m → Bool) (B : RealTensor m T)
    (hB : ∀ k, ∑ e, (igAffineCoefficient r high k e : ℝ) * B e =
      (igAffineRightHandSide r high k : ℝ)) :
    mass B = (m : ℝ) ∧ (∀ t i, margin B t i = 1) ∧
      (∀ t i, rowLayerMargin B high (layerIndex m T r) t i =
        igLowerDegreeSlope m T r high t i) := by
  refine ⟨?_, ?_, ?_⟩
  · simpa [igAffineCoefficient, igAffineRightHandSide, mass] using hB .totalMass
  · intro t i
    simpa [igAffineCoefficient, igAffineRightHandSide, margin, apply_ite, ite_mul] using hB (.unitMargin t i)
  · intro t i
    simpa [igAffineCoefficient, igAffineRightHandSide, rowLayerMargin, apply_ite, ite_mul,
      ite_and, ig_rational_lower_degree_slope_cast] using hB (.lowerDegree t i)

/-- Every feasible real IG tensor admits a sequence of rational tensors in
the SAME exact fiber, with the SAME zero cells at every term. No rational
kernel basis, positive reference, connectivity or nonzero remainder is a
premise. Every positive target cell is positive at every term. -/
theorem gh_ig_rational_density_sequence {m T r : ℕ}
    (high : Fin T → Fin m → Bool) (B : RealTensor m T)
    (hB : ghIGLimitFeasible m T r high B) :
    ∃ R : ℕ → RealTensor m T,
      (∀ n, ghIGLimitFeasible m T r high (R n)) ∧
      (∀ n, igRationalTensor (R n)) ∧
      (∀ n e, R n e = 0 ↔ B e = 0) ∧
      (∀ n e, 0 < B e → 0 < R n e) ∧
      (∀ e, Tendsto (fun n => R n e) atTop (𝓝 (B e))) := by
  classical
  obtain ⟨q, heq, hnonneg, hzero, hpos, hlim⟩ :=
    DegreeSix.RationalAffine.nonnegative_affine_fiber_sequence
      (igAffineCoefficient r high) (igAffineRightHandSide r high) B
      (gh_ig_feasible_affine_equations high B hB) hB.1
  let R : ℕ → RealTensor m T := fun n e => (q n e : ℝ)
  have hdata (n : ℕ) := gh_ig_affine_equations_data high (R n) (fun k => by
    have hh := congrArg (fun z : ℚ => (z : ℝ)) (heq n k)
    simpa only [Rat.cast_sum, Rat.cast_mul, R] using hh)
  refine ⟨R, ?_, ?_, ?_, ?_, hlim⟩
  · intro n
    refine ⟨?_, (hdata n).1, (hdata n).2.1, ?_, (hdata n).2.2⟩
    · intro e
      change (0 : ℝ) ≤ (q n e : ℝ)
      exact_mod_cast hnonneg n e
    · intro e he0 he1
      have hh := (hzero n e).2 (hB.2.2.2.1 e he0 he1)
      simp only [R, hh, Rat.cast_zero]
  · intro n e
    exact ⟨q n e, rfl⟩
  · intro n e
    exact (Rat.cast_eq_zero (α := ℝ)).trans (hzero n e)
  · intro n e he
    change (0 : ℝ) < (q n e : ℝ)
    exact_mod_cast hpos n e he

/-- Exact-fiber rational approximation of EVERY feasible IG target with a
uniform cellwise error. The zero support is preserved, including all
boundary layers and disconnected components. -/
theorem gh_ig_rational_density_approx {m T r : ℕ}
    (high : Fin T → Fin m → Bool) (B : RealTensor m T)
    (hB : ghIGLimitFeasible m T r high B) (ε : ℝ) (hε : 0 < ε) :
    ∃ R : RealTensor m T,
      ghIGLimitFeasible m T r high R ∧ igRationalTensor R ∧
      (∀ e, R e = 0 ↔ B e = 0) ∧
      (∀ e, |R e - B e| < ε) := by
  obtain ⟨R, hfeas, hrat, hzero, _, hlim⟩ := gh_ig_rational_density_sequence high B hB
  have hc : ∀ᶠ n in atTop, ∀ e, |R n e - B e| < ε := by
    apply eventually_all.mpr
    intro e
    simpa only [Metric.mem_ball, Real.dist_eq] using
      (hlim e).eventually (Metric.ball_mem_nhds (B e) hε)
  obtain ⟨n, hn⟩ := hc.exists
  exact ⟨R n, hfeas n, hrat n, hzero n, hn⟩

/-- Relative rational approximation on the exact positive support of B.
Zeros remain exact, so no division by a vanishing target cell occurs. This
form directly yields quadratic-form domination in singular fibers. -/
theorem gh_ig_rational_density_relative_approx {m T r : ℕ}
    (high : Fin T → Fin m → Bool) (B : RealTensor m T)
    (hB : ghIGLimitFeasible m T r high B) (ε : ℝ) (hε : 0 < ε) :
    ∃ R : RealTensor m T,
      ghIGLimitFeasible m T r high R ∧ igRationalTensor R ∧
      (∀ e, R e = 0 ↔ B e = 0) ∧
      (∀ e, |R e - B e| ≤ ε * B e) := by
  obtain ⟨R, hfeas, hrat, hzero, _, hlim⟩ := gh_ig_rational_density_sequence high B hB
  have hc : ∀ᶠ n in atTop, ∀ e, |R n e - B e| ≤ ε * B e := by
    apply eventually_all.mpr
    intro e
    by_cases he : B e = 0
    · exact Eventually.of_forall (fun n => by
        rw [(hzero n e).2 he, he]
        simp)
    · have hBe : 0 < B e := lt_of_le_of_ne (hB.1 e) (Ne.symm he)
      have hh := (hlim e).eventually
        (Metric.ball_mem_nhds (B e) (mul_pos hε hBe))
      filter_upwards [hh] with n hn
      exact le_of_lt (by simpa only [Metric.mem_ball, Real.dist_eq] using hn)
  obtain ⟨n, hn⟩ := hc.exists
  exact ⟨R n, hfeas n, hrat n, hzero n, hn⟩

/-- The relative approximation preserves two-sided multiplicative bounds
cellwise, with exact support and every IG equation. -/
theorem gh_ig_rational_density_multiplicative_approx {m T r : ℕ}
    (high : Fin T → Fin m → Bool) (B : RealTensor m T)
    (hB : ghIGLimitFeasible m T r high B) (ε : ℝ) (hε : 0 < ε) :
    ∃ R : RealTensor m T,
      ghIGLimitFeasible m T r high R ∧ igRationalTensor R ∧
      (∀ e, R e = 0 ↔ B e = 0) ∧
      (∀ e, (1-ε) * B e ≤ R e ∧ R e ≤ (1+ε) * B e) := by
  obtain ⟨R, hfeas, hrat, hzero, hclose⟩ :=
    gh_ig_rational_density_relative_approx high B hB ε hε
  refine ⟨R, hfeas, hrat, hzero, fun e => ?_⟩
  have hh := abs_le.1 (hclose e)
  constructor <;> nlinarith only [hh.1, hh.2]

end DegreeSix.GeneralTensor

#print axioms DegreeSix.GeneralTensor.gh_ig_rational_density_sequence
#print axioms DegreeSix.GeneralTensor.gh_ig_rational_density_approx
#print axioms DegreeSix.GeneralTensor.gh_ig_rational_density_relative_approx
#print axioms DegreeSix.GeneralTensor.gh_ig_rational_density_multiplicative_approx

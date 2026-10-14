import DegreeSix.GeneralTensorGHClassVariationalData
import DegreeSix.GeneralTensorIGVariationalCompactness
import Mathlib.Data.Fintype.Lattice

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology Classical

/-- The class variational infimum is attained as soon as one genuinely
seeded profile has a feasible limiting tensor. Empty fibers contribute
infinity to the definition but are never given artificial minimizers. -/
theorem gh_class_variational_minimum_attained {m T r P s : ℕ}
    (D : ℝ)
    (hne : ∃ (high : Fin T → Fin m → Bool) (δ : Potential m T)
      (B : RealTensor m T),
        ghClassSeedProfile m T r P s D high δ ∧
        ghIGLimitFeasible m T r high B) :
    ∃ (high : Fin T → Fin m → Bool) (δ : Potential m T)
      (B : RealTensor m T),
        ghClassSeedProfile m T r P s D high δ ∧
        ghIGLimitFeasible m T r high B ∧
        ghClassVariationalMinimum m T r P s D =
          igProfileEnergyGeneral B δ (scalarRootSlope m T r) := by
  let Pair := (Fin T → Fin m → Bool) × Potential m T
  let Good : Set Pair :=
    {p | ghClassSeedProfile m T r P s D p.1 p.2 ∧
      ∃ B : RealTensor m T, ghIGLimitFeasible m T r p.1 B}
  have hGoodFinite : Good.Finite :=
    (gh_class_seed_pairs_finite m T r P s D).subset (fun _ hp => hp.1)
  obtain ⟨high₀, δ₀, B₀, hseed₀, hB₀⟩ := hne
  have hGoodNonempty : Good.Nonempty :=
    ⟨(high₀, δ₀), hseed₀, ⟨B₀, hB₀⟩⟩
  have hfinite : Finite {p : Pair // p ∈ Good} := hGoodFinite.to_subtype
  have hnonempty : Nonempty {p : Pair // p ∈ Good} := hGoodNonempty.to_subtype
  let fiberMin (p : {p : Pair // p ∈ Good}) :
      ∃ B : RealTensor m T, ghIGLimitFeasible m T r p.1.1 B ∧
        ∀ C : RealTensor m T, ghIGLimitFeasible m T r p.1.1 C →
          igProfileEnergyGeneral B p.1.2 (scalarRootSlope m T r) ≤
            igProfileEnergyGeneral C p.1.2 (scalarRootSlope m T r) :=
    gh_ig_energy_minimizer_exists p.1.1 p.1.2 (scalarRootSlope m T r) p.2.2
  let opt (p : {p : Pair // p ∈ Good}) : RealTensor m T :=
    Classical.choose (fiberMin p)
  have hopt (p : {p : Pair // p ∈ Good}) :
      ghIGLimitFeasible m T r p.1.1 (opt p) ∧
        ∀ C : RealTensor m T, ghIGLimitFeasible m T r p.1.1 C →
          igProfileEnergyGeneral (opt p) p.1.2 (scalarRootSlope m T r) ≤
            igProfileEnergyGeneral C p.1.2 (scalarRootSlope m T r) :=
    Classical.choose_spec (fiberMin p)
  obtain ⟨pmin, hmin⟩ := @Finite.exists_min
    {p : Pair // p ∈ Good} EReal hfinite hnonempty inferInstance
    (fun p : {p : Pair // p ∈ Good} =>
      igProfileEnergyGeneral (opt p) p.1.2 (scalarRootSlope m T r))
  have hseed : ghClassSeedProfile m T r P s D pmin.1.1 pmin.1.2 :=
    pmin.2.1
  have hB : ghIGLimitFeasible m T r pmin.1.1 (opt pmin) :=
    (hopt pmin).1
  have hupper : ghClassVariationalMinimum m T r P s D ≤
      igProfileEnergyGeneral (opt pmin) pmin.1.2 (scalarRootSlope m T r) :=
    gh_class_variational_le_test D pmin.1.1 pmin.1.2 hseed
      (opt pmin) hB
  have hlower : igProfileEnergyGeneral (opt pmin) pmin.1.2
      (scalarRootSlope m T r) ≤ ghClassVariationalMinimum m T r P s D := by
    unfold ghClassVariationalMinimum
    apply le_iInf
    intro p
    apply le_iInf
    intro B
    let pg : {p : Pair // p ∈ Good} :=
      ⟨p.1, ⟨p.2, ⟨B.1, B.2⟩⟩⟩
    exact (hmin pg).trans ((hopt pg).2 B.1 B.2)
  exact ⟨pmin.1.1, pmin.1.2, opt pmin, hseed, hB,
    le_antisymm hupper hlower⟩

/-- A single seeded feasible tensor with energy at most a real L makes
the attained class minimum finite and places it in [0,L]. No positivity
of individual cells, connectivity, inverse Hessian, or empty-fiber choice
is needed. -/
theorem gh_class_variational_finite_minimum_attained {m T r P s : ℕ}
    (hm : 0 < m) (hT : 0 < T) (D : ℝ)
    (high₀ : Fin T → Fin m → Bool) (δ₀ : Potential m T)
    (B₀ : RealTensor m T) (L : ℝ)
    (hseed₀ : ghClassSeedProfile m T r P s D high₀ δ₀)
    (hB₀ : ghIGLimitFeasible m T r high₀ B₀)
    (hfinite : igProfileEnergyGeneral B₀ δ₀ (scalarRootSlope m T r) ≤
      (L : EReal)) :
    ∃ (high : Fin T → Fin m → Bool) (δ : Potential m T)
      (B : RealTensor m T),
        ghClassSeedProfile m T r P s D high δ ∧
        ghIGLimitFeasible m T r high B ∧
        ghClassVariationalMinimum m T r P s D =
          igProfileEnergyGeneral B δ (scalarRootSlope m T r) ∧
        0 ≤ ghClassVariationalMinimum m T r P s D ∧
        ghClassVariationalMinimum m T r P s D ≤ (L : EReal) := by
  obtain ⟨high, δ, B, hseed, hB, heq⟩ :=
    gh_class_variational_minimum_attained D
      ⟨high₀, δ₀, B₀, hseed₀, hB₀⟩
  refine ⟨high, δ, B, hseed, hB, heq,
    gh_class_variational_nonneg hm hT D, ?_⟩
  exact (gh_class_variational_le_test D high₀ δ₀ hseed₀ B₀ hB₀).trans hfinite

end DegreeSix.GeneralTensor

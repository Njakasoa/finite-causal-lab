import DegreeSix.GeneralTensorMinimizerExtractionData

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- An actually seeded profile in the chosen arithmetic class, restricted to
one uniform finite family. No seed is inferred from lattice membership alone. -/
def ghClassSeedProfile (m T r P s : ℕ) (D : ℝ)
    (high : Fin T → Fin m → Bool) (δ : Potential m T) : Prop :=
  δ ∈ centeredLayerProfileFamily m T r D ∧
  ∃ (q : ℕ) (A : IntegerTensor m T), 2*m*T ≤ q ∧ q % P = s ∧
    A ∈ integerDomain m T q r ∧ ghMinimizerStructure m T r q A high ∧
    (fun t i => centeredLayerDeviation r q A high t i) = δ

def ghClassSeedPairs (m T r P s : ℕ) (D : ℝ) :
    Set ((Fin T → Fin m → Bool) × Potential m T) :=
  {p | ghClassSeedProfile m T r P s D p.1 p.2}

/-- Empty feasible fibers contribute +infinity to this extended infimum. -/
def ghClassVariationalMinimum (m T r P s : ℕ) (D : ℝ) : EReal :=
  ⨅ p : {p // p ∈ ghClassSeedPairs m T r P s D},
    ⨅ B : {B : RealTensor m T // ghIGLimitFeasible m T r p.1.1 B},
      igProfileEnergyGeneral B.1 p.1.2 (scalarRootSlope m T r)

theorem gh_class_seed_pairs_finite (m T r P s : ℕ) (D : ℝ) :
    (ghClassSeedPairs m T r P s D).Finite := by
  apply (Set.finite_univ.prod (centered_layer_profile_family_finite m T r D)).subset
  intro p hp
  exact ⟨Set.mem_univ _, hp.1⟩

theorem gh_class_variational_le_test {m T r P s : ℕ} (D : ℝ)
    (high : Fin T → Fin m → Bool) (δ : Potential m T)
    (hseed : ghClassSeedProfile m T r P s D high δ)
    (B : RealTensor m T) (hB : ghIGLimitFeasible m T r high B) :
    ghClassVariationalMinimum m T r P s D ≤
      igProfileEnergyGeneral B δ (scalarRootSlope m T r) := by
  unfold ghClassVariationalMinimum
  exact iInf_le_of_le ⟨(high, δ), hseed⟩
    (iInf_le (fun C : {C : RealTensor m T // ghIGLimitFeasible m T r high C} =>
      igProfileEnergyGeneral C.1 δ (scalarRootSlope m T r)) ⟨B, hB⟩)

theorem gh_class_variational_nonneg {m T r P s : ℕ}
    (hm : 0 < m) (hT : 0 < T) (D : ℝ) :
    0 ≤ ghClassVariationalMinimum m T r P s D := by
  apply le_iInf
  intro p
  apply le_iInf
  intro B
  exact ig_profile_energy_nonneg hm hT B.1 p.1.2 (scalarRootSlope m T r)

/-- Every seeded orientation has the prescribed number of high labels in
all modes; this is obtained from its actual natural witness. -/
theorem gh_class_seed_high_sizes {m T r P s : ℕ} {D : ℝ}
    {high : Fin T → Fin m → Bool} {δ : Potential m T}
    (hseed : ghClassSeedProfile m T r P s D high δ) :
    ∀ t, highSize (high t) = r := by
  obtain ⟨_, _, _, _, _, hs, _⟩ := hseed.2
  exact hs.1

end DegreeSix.GeneralTensor

import DegreeSix.GeneralTensorIGOrientationData
import DegreeSix.GeneralTensorGHClassVariationalData

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- Normalizing a natural tensor commutes with the same cell permutation. -/
theorem gh_normalized_integer_tensor_permute {m T : ℕ} (q : ℕ)
    (σ : Fin T → Equiv.Perm (Fin m)) (A : IntegerTensor m T) :
    ghNormalizedIntegerTensor q (permuteIntegerTensor σ A) =
      permuteTensor σ (ghNormalizedIntegerTensor q A) := rfl

/-- Relabeling preserves the full natural domain; no marginal assumptions enter. -/
theorem integer_domain_permute {m T q r : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) {A : IntegerTensor m T}
    (hA : A ∈ integerDomain m T q r) :
    permuteIntegerTensor σ A ∈ integerDomain m T q r := by
  change (∑ e, permuteIntegerTensor σ A e) = m*q+r
  rw [natural_mass_permute]
  exact hA

theorem integer_domain_permute_iff {m T q r : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (A : IntegerTensor m T) :
    permuteIntegerTensor σ A ∈ integerDomain m T q r ↔ A ∈ integerDomain m T q r := by
  constructor
  · intro hA
    simpa only [permute_integer_tensor_inverse] using
      integer_domain_permute (fun t => (σ t).symm) hA
  · exact integer_domain_permute σ

/-- All real competitors, including boundary points, transport in the relaxation. -/
theorem relaxed_domain_permute {m T q r : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) {A : RealTensor m T}
    (hA : A ∈ relaxedDomain m T q r) :
    permuteTensor σ A ∈ relaxedDomain m T q r := by
  refine ⟨fun e => hA.1 (cellRelabel σ e), ?_, ?_⟩
  · rw [mass_permute]
    exact hA.2.1
  · intro t i
    rw [margin_permute]
    exact hA.2.2 t (σ t i)

theorem relaxed_domain_permute_iff {m T q r : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (A : RealTensor m T) :
    permuteTensor σ A ∈ relaxedDomain m T q r ↔ A ∈ relaxedDomain m T q r := by
  constructor
  · intro hA
    simpa only [permute_tensor_inverse] using
      relaxed_domain_permute (fun t => (σ t).symm) hA
  · exact relaxed_domain_permute σ

/-- This transports only the exact GH structure, not an unproved minimality claim. -/
theorem gh_minimizer_structure_permute {m T r q : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) {A : IntegerTensor m T}
    {high : Fin T → Fin m → Bool} (hA : ghMinimizerStructure m T r q A high) :
    ghMinimizerStructure m T r q (permuteIntegerTensor σ A) (relabelHigh σ high) := by
  refine ⟨fun t => (high_size_relabel σ high t).trans (hA.1 t), ?_, ?_⟩
  · intro t i
    rw [natural_margin_permute]
    exact hA.2.1 t (σ t i)
  · intro e hk hk1
    exact hA.2.2 (cellRelabel σ e) hk hk1

theorem gh_minimizer_structure_permute_iff {m T r q : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (A : IntegerTensor m T)
    (high : Fin T → Fin m → Bool) :
    ghMinimizerStructure m T r q (permuteIntegerTensor σ A) (relabelHigh σ high) ↔
      ghMinimizerStructure m T r q A high := by
  constructor
  · intro hA
    simpa only [permute_integer_tensor_inverse, relabel_high_inverse] using
      gh_minimizer_structure_permute (fun t => (σ t).symm) hA
  · exact gh_minimizer_structure_permute σ

/-- Every closed IG constraint transports, with zero cells and singular supports. -/
theorem gh_ig_limit_feasible_permute {m T r : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) {B : RealTensor m T}
    {high : Fin T → Fin m → Bool} (hB : ghIGLimitFeasible m T r high B) :
    ghIGLimitFeasible m T r (relabelHigh σ high) (permuteTensor σ B) := by
  refine ⟨fun e => hB.1 (cellRelabel σ e), ?_, ?_, ?_, ?_⟩
  · rw [mass_permute]
    exact hB.2.1
  · intro t i
    rw [margin_permute]
    exact hB.2.2.1 t (σ t i)
  · intro e hk hk1
    exact hB.2.2.2.1 (cellRelabel σ e) hk hk1
  · intro t i
    rw [row_layer_margin_permute, ig_lower_degree_slope_relabel]
    exact hB.2.2.2.2 t (σ t i)

theorem gh_ig_limit_feasible_permute_iff {m T r : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (B : RealTensor m T)
    (high : Fin T → Fin m → Bool) :
    ghIGLimitFeasible m T r (relabelHigh σ high) (permuteTensor σ B) ↔
      ghIGLimitFeasible m T r high B := by
  constructor
  · intro hB
    simpa only [permute_tensor_inverse, relabel_high_inverse] using
      gh_ig_limit_feasible_permute (fun t => (σ t).symm) hB
  · exact gh_ig_limit_feasible_permute σ

/-- Centered tests are stable without assuming m,T are positive. -/
theorem amplitude_centered_relabel {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) {x : Potential m T}
    (hx : amplitudeCenteredGeneral x) :
    amplitudeCenteredGeneral (relabelPotential σ x) := by
  intro t
  change (∑ i, x t (σ t i)) = 0
  rw [Equiv.sum_comp (σ t) (x t)]
  exact hx t

theorem amplitude_centered_relabel_iff {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (x : Potential m T) :
    amplitudeCenteredGeneral (relabelPotential σ x) ↔ amplitudeCenteredGeneral x := by
  constructor
  · intro hx
    simpa only [relabel_potential_inverse] using
      amplitude_centered_relabel (fun t => (σ t).symm) hx
  · exact amplitude_centered_relabel σ

/-- The exact weighted centering operator also commutes with relabeling. -/
theorem amplitude_center_relabel {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (y x : Potential m T) :
    amplitudeCenterGeneral (relabelPotential σ y) (relabelPotential σ x) =
      relabelPotential σ (amplitudeCenterGeneral y x) := by
  funext t i
  unfold amplitudeCenterGeneral relabelPotential
  rw [Equiv.sum_comp (σ t) (fun j => (y t j)^T * x t j)]

/-- An explicit bijection of the whole space of centered real tests. -/
def centeredPotentialRelabelEquiv {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) :
    {x : Potential m T // amplitudeCenteredGeneral x} ≃
      {x : Potential m T // amplitudeCenteredGeneral x} where
  toFun x := ⟨relabelPotential σ x.1, amplitude_centered_relabel σ x.2⟩
  invFun x := ⟨relabelPotential (fun t => (σ t).symm) x.1,
    amplitude_centered_relabel (fun t => (σ t).symm) x.2⟩
  left_inv x := Subtype.ext (relabel_potential_inverse σ x.1)
  right_inv x := Subtype.ext (relabel_potential_inverse_right σ x.1)

theorem amplitude_dot_relabel {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (δ x : Potential m T) :
    amplitudeDotGeneral (relabelPotential σ δ) (relabelPotential σ x) =
      amplitudeDotGeneral δ x := by
  unfold amplitudeDotGeneral relabelPotential
  apply Finset.sum_congr rfl
  intro t _
  exact Equiv.sum_comp (σ t) (fun i => δ t i * x t i)

theorem amplitude_graph_permute {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (B : RealTensor m T) (x : Potential m T) :
    amplitudeGraphGeneral (permuteTensor σ B) (relabelPotential σ x) =
      amplitudeGraphGeneral B x := by
  unfold amplitudeGraphGeneral permuteTensor relabelPotential
  congr 1
  exact Equiv.sum_comp (cellRelabel σ)
    (fun e => B e * orderedPairEnergy (fun t => x t (e t)))

theorem amplitude_pair_permute {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (B : RealTensor m T) (x : Potential m T) :
    amplitudePairGeneral (permuteTensor σ B) (relabelPotential σ x) =
      amplitudePairGeneral B x := by
  unfold amplitudePairGeneral permuteTensor relabelPotential
  exact Equiv.sum_comp (cellRelabel σ)
    (fun e => B e * amplitudeModePair (fun t => x t (e t)))

theorem amplitude_energy_objective_permute {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (B : RealTensor m T)
    (δ x : Potential m T) (c : ℝ) :
    amplitudeEnergyObjectiveGeneral (permuteTensor σ B) (relabelPotential σ δ) c
      (relabelPotential σ x) = amplitudeEnergyObjectiveGeneral B δ c x := by
  unfold amplitudeEnergyObjectiveGeneral
  rw [amplitude_dot_relabel, amplitude_graph_permute]

theorem ig_profile_objective_permute {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (B : RealTensor m T)
    (δ x : Potential m T) (c : ℝ) :
    igProfileObjectiveGeneral (permuteTensor σ B) (relabelPotential σ δ) c
      (relabelPotential σ x) = igProfileObjectiveGeneral B δ c x := by
  unfold igProfileObjectiveGeneral
  rw [amplitude_dot_relabel, amplitude_graph_permute]

/-- Reindexing all centered tests preserves the extended supremum, including top. -/
theorem amplitude_energy_permute {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (B : RealTensor m T)
    (δ : Potential m T) (c : ℝ) :
    amplitudeEnergyGeneral (permuteTensor σ B) (relabelPotential σ δ) c =
      amplitudeEnergyGeneral B δ c := by
  apply le_antisymm
  · apply iSup_le
    intro x
    have hx := amplitude_centered_relabel (fun t => (σ t).symm) x.2
    have h := amplitude_energy_test_le B δ c
      (relabelPotential (fun t => (σ t).symm) x.1) hx
    rw [← amplitude_energy_objective_permute σ B δ
      (relabelPotential (fun t => (σ t).symm) x.1) c,
      relabel_potential_inverse_right] at h
    exact h
  · apply iSup_le
    intro x
    have h := amplitude_energy_test_le (permuteTensor σ B) (relabelPotential σ δ) c
      (relabelPotential σ x.1) (amplitude_centered_relabel σ x.2)
    rw [amplitude_energy_objective_permute] at h
    exact h

/-- Physical IG energy has the same exact covariance, with no finiteness premise. -/
theorem ig_profile_energy_permute {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (B : RealTensor m T)
    (δ : Potential m T) (c : ℝ) :
    igProfileEnergyGeneral (permuteTensor σ B) (relabelPotential σ δ) c =
      igProfileEnergyGeneral B δ c := by
  apply le_antisymm
  · apply iSup_le
    intro x
    have hx := amplitude_centered_relabel (fun t => (σ t).symm) x.2
    have h := ig_profile_energy_test_le B δ c
      (relabelPotential (fun t => (σ t).symm) x.1) hx
    rw [← ig_profile_objective_permute σ B δ
      (relabelPotential (fun t => (σ t).symm) x.1) c,
      relabel_potential_inverse_right] at h
    exact h
  · apply iSup_le
    intro x
    have h := ig_profile_energy_test_le (permuteTensor σ B) (relabelPotential σ δ) c
      (relabelPotential σ x.1) (amplitude_centered_relabel σ x.2)
    rw [ig_profile_objective_permute] at h
    exact h

/-- The original bounded lattice family is invariant with exactly the same D. -/
theorem centered_layer_profile_family_relabel {m T r : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) {D : ℝ} {δ : Potential m T}
    (hδ : δ ∈ centeredLayerProfileFamily m T r D) :
    relabelPotential σ δ ∈ centeredLayerProfileFamily m T r D := by
  obtain ⟨z, hz, rfl⟩ := hδ
  refine ⟨fun t i => z t (σ t i), ?_, ?_⟩
  · intro t i
    exact hz t (σ t i)
  · rfl

theorem centered_layer_profile_family_relabel_iff {m T r : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (D : ℝ) (δ : Potential m T) :
    relabelPotential σ δ ∈ centeredLayerProfileFamily m T r D ↔
      δ ∈ centeredLayerProfileFamily m T r D := by
  constructor
  · intro hδ
    simpa only [relabel_potential_inverse] using
      centered_layer_profile_family_relabel (fun t => (σ t).symm) hδ
  · exact centered_layer_profile_family_relabel σ

/-- The genuine natural seed transports in the same class, period and family. -/
theorem gh_class_seed_profile_permute {m T r P s : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) {D : ℝ}
    {high : Fin T → Fin m → Bool} {δ : Potential m T}
    (hseed : ghClassSeedProfile m T r P s D high δ) :
    ghClassSeedProfile m T r P s D (relabelHigh σ high) (relabelPotential σ δ) := by
  obtain ⟨hδ, q, A, hq, hclass, hA, hstruct, hprofile⟩ := hseed
  refine ⟨centered_layer_profile_family_relabel σ hδ, q, permuteIntegerTensor σ A,
    hq, hclass, integer_domain_permute σ hA, gh_minimizer_structure_permute σ hstruct, ?_⟩
  funext t i
  change centeredLayerDeviation r q (permuteIntegerTensor σ A) (relabelHigh σ high) t i =
    δ t (σ t i)
  rw [centered_layer_deviation_permute]
  exact congrFun (congrFun hprofile t) (σ t i)

theorem gh_class_seed_profile_permute_iff {m T r P s : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (D : ℝ)
    (high : Fin T → Fin m → Bool) (δ : Potential m T) :
    ghClassSeedProfile m T r P s D (relabelHigh σ high) (relabelPotential σ δ) ↔
      ghClassSeedProfile m T r P s D high δ := by
  constructor
  · intro hseed
    simpa only [relabel_high_inverse, relabel_potential_inverse] using
      gh_class_seed_profile_permute (fun t => (σ t).symm) hseed
  · exact gh_class_seed_profile_permute σ

end DegreeSix.GeneralTensor

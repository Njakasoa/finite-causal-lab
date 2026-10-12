import DegreeSix.ProfileSymmetry

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Coupling
open scoped BigOperators

/-- Finite, checkable chains of the genuine coupling/profile comparison step. -/
inductive ProfileMoves : Potential → Potential → Prop
  | refl (δ : Potential) : ProfileMoves δ δ
  | step {δ ε : Potential} (h : ProfileMoves δ ε) (σ : LabelPermutations)
      (hσ : RespectsTypes σ) (a : ℝ) (ha : 0≤a) (ha' : a≤1) :
      ProfileMoves δ (mixProfile a ε (relabelProfile σ ε))

theorem profile_moves_bound {δ ε : Potential} (h : ProfileMoves δ ε)
    {B : Weights} (hB : Feasible B) {R : ℝ} (hR : EnergyBound B δ R) :
    ∃ C : Weights, Feasible C ∧ EnergyBound C ε R := by
  induction h with
  | refl => exact ⟨B,hB,hR⟩
  | step h σ hσ a ha ha' ih =>
    obtain ⟨C,hC,hCR⟩ := ih
    exact permutation_mix_bound hσ hC hCR ha ha'

/-- The rational weight used for transferring one unit between integer degrees. -/
theorem balancing_weight {x y : ℝ} (h : y+2≤x) :
    0≤1/(x-y) ∧ 1/(x-y)≤1 ∧
    (1-1/(x-y))*x+(1/(x-y))*y=x-1 ∧
    (1/(x-y))*x+(1-1/(x-y))*y=y+1 := by
  have hd : 0<x-y := by linarith
  have hn : x-y≠0 := ne_of_gt hd
  refine ⟨le_of_lt (one_div_pos.mpr hd),?_,?_,?_⟩
  · exact (div_le_one hd).mpr (by linarith)
  · field_simp
    <;> nlinarith
  · field_simp
    <;> nlinarith

theorem balancing_square_descent {x y : ℤ} (h : y+2≤x) :
    (x-1)^2+(y+1)^2 < x^2+y^2 := by nlinarith

/-- Identification of the only balanced high-mark counts of total four in three
    modes. This is universal integer arithmetic, with no profile search bound. -/
theorem balanced_marks {k : Fin 3 → ℤ}
    (hs : k 0+k 1+k 2=4) (hb : ∀ s t, k s≤k t+1) :
    (k 0=1 ∧ k 1=1 ∧ k 2=2) ∨
    (k 0=1 ∧ k 1=2 ∧ k 2=1) ∨
    (k 0=2 ∧ k 1=1 ∧ k 2=1) := by
  have h01 := hb 0 1
  have h02 := hb 0 2
  have h10 := hb 1 0
  have h12 := hb 1 2
  have h20 := hb 2 0
  have h21 := hb 2 1
  omega

theorem canonical_population_sums (k : ℤ) :
    (2+k)+(4-k)=6 ∧ (10-k)+k=10 ∧ (4-k)+k=4 := by omega

/-- The energy and realization interfaces remain separate. This result may be
    used for a fully constructed comparison chain; it does not assert that every
    CP profile is connected by these fixed-dimensional moves. -/
theorem compared_profile_lower_bound {t : ℝ} (ht : t ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval t=0) {δ : Potential}
    (h : ProfileMoves δ charge) {B : Weights} (hB : Feasible B)
    {R : ℝ} (hR : EnergyBound B δ R) : pencilEnergy t≤R := by
  obtain ⟨C,hC,hCR⟩ := profile_moves_bound h hB hR
  have hE := all_competitors_lower_bound ht hf hC
  exact EReal.coe_le_coe_iff.mp (le_trans hE ((bound_iff_energy_le C charge R).mp hCR))

end DegreeSix.Coupling

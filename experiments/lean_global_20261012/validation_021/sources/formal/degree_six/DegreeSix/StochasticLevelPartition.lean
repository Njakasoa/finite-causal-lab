import DegreeSix.NoCrossLevelMixing

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

/-- Input labels are classified from the positive support of an adjoint row.
    No chosen permutation or initially balanced degree table is required. -/
def pulledHighTypes (P : ProfileMatrices) (σ : HighTypes) : HighTypes :=
  fun r i => if ∃ j, 0 < P r i j ∧ σ r j=1 then 1 else 0

theorem pulled_high_binary (P : ProfileMatrices) (σ : HighTypes) (r : Fin 3) (i : Labels) :
    pulledHighTypes P σ r i ≤ 1 := by unfold pulledHighTypes; split_ifs <;> omega

theorem pulled_high_support (P : ProfileMatrices)
    (σ : HighTypes) (hσ : ∀ r i, σ r i ≤ 1) (hno : NoCrossLevelMixing P σ)
    (r : Fin 3) (i j : Labels) (hij : 0 < P r i j) :
    pulledHighTypes P σ r i=σ r j := by
  by_cases hh : ∃ k, 0 < P r i k ∧ σ r k=1
  · obtain ⟨k,hik,hk⟩ := hh
    have hj : σ r j=1 := by
      by_contra hj
      have hj0 : σ r j=0 := by have h := hσ r j; omega
      rcases hno r i j k hj0 hk with hz | hz
      · linarith
      · linarith
    have hrow : ∃ k, 0 < P r i k ∧ σ r k=1 := ⟨k,hik,hk⟩
    simp only [pulledHighTypes,hrow,ite_true,hj]
  · have hj : σ r j=0 := by
      have hn : σ r j ≠ 1 := fun h => hh ⟨j,hij,h⟩
      have h := hσ r j
      omega
    simp only [pulledHighTypes,hh,ite_false,hj]

/-- Every function of the level is transported exactly, not just in norm. -/
theorem pulled_high_profile (P : ProfileMatrices) (hP : DoublyStochastic P)
    (σ : HighTypes) (hσ : ∀ r i, σ r i ≤ 1) (hno : NoCrossLevelMixing P σ) (f : ℕ → ℝ) :
    matrixProfile P (fun r j => f (σ r j))=fun r i => f (pulledHighTypes P σ r i) := by
  funext r i
  change (∑ j, P r i j*f (σ r j))=f (pulledHighTypes P σ r i)
  calc
    _ = ∑ j, P r i j*f (pulledHighTypes P σ r i) := by
      apply Finset.sum_congr rfl
      intro j _
      by_cases hz : P r i j=0
      · simp only [hz,zero_mul]
      · rw [pulled_high_support P σ hσ hno r i j
          (lt_of_le_of_ne (hP.1 r i j) (Ne.symm hz))]
    _ = _ := by rw [← Finset.sum_mul,hP.2.1,one_mul]

theorem pulled_high_matrix_identity (P : ProfileMatrices) (hP : DoublyStochastic P)
    (σ : HighTypes) (hσ : ∀ r i, σ r i ≤ 1) (hno : NoCrossLevelMixing P σ)
    (r : Fin 3) (i : Labels) :
    (pulledHighTypes P σ r i : ℝ)=∑ j, P r i j*(σ r j : ℝ) := by
  exact (congrFun (congrFun (pulled_high_profile P hP σ hσ hno (fun n => (n : ℝ))) r) i).symm

theorem pulled_high_sum (P : ProfileMatrices) (hP : DoublyStochastic P)
    (σ : HighTypes) (hσ : ∀ r i, σ r i ≤ 1) (hno : NoCrossLevelMixing P σ) (r : Fin 3) :
    (∑ i, pulledHighTypes P σ r i)=∑ j, σ r j := by
  have he : (∑ i, (pulledHighTypes P σ r i : ℝ))=∑ j, (σ r j : ℝ) := by
    simp_rw [pulled_high_matrix_identity P hP σ hσ hno]
    rw [Finset.sum_comm]
    simp_rw [← Finset.sum_mul,hP.2.2,one_mul]
  exact_mod_cast he

theorem pulled_high_counts (P : ProfileMatrices) (hP : DoublyStochastic P)
    (σ : HighTypes) (hσ : ∀ r i, σ r i ≤ 1) (hs : ∀ r, (∑ i, σ r i)=10)
    (hno : NoCrossLevelMixing P σ) (r : Fin 3) :
    (Finset.univ.filter (fun i => pulledHighTypes P σ r i=0)).card=6 ∧
      (Finset.univ.filter (fun i => pulledHighTypes P σ r i=1)).card=10 := by
  let D : DegreeTable := fun v => pulledHighTypes P σ v.1 v.2
  have hsum (t : Fin 3) : (∑ i, D (t,i))=16*0+10 := by
    exact (pulled_high_sum P hP σ hσ hno t).trans (hs t)
  have hb : BalancedDegrees D := by
    intro t i j
    have hi := pulled_high_binary P σ t i
    change pulledHighTypes P σ t i ≤ pulledHighTypes P σ t j+1
    omega
  exact ⟨balanced_degrees_low_count 0 D hsum hb r,balanced_degrees_high_count 0 D hsum hb r⟩

theorem pulled_high_two_level_profile (P : ProfileMatrices) (hP : DoublyStochastic P)
    (σ : HighTypes) (hσ : ∀ r i, σ r i ≤ 1) (hno : NoCrossLevelMixing P σ) (t : ℝ) :
    matrixProfile P (twoLevelProfile σ t)=twoLevelProfile (pulledHighTypes P σ) t :=
  pulled_high_profile P hP σ hσ hno (fun n => cubeNormalizer t*t^n)

/-- The transpose degree relation preserves the total degree of each level
    after transporting its labels back to the original tensor. -/
theorem pulled_high_degree_moment (P : ProfileMatrices) (hP : DoublyStochastic P)
    (σ : HighTypes) (hσ : ∀ r i, σ r i ≤ 1) (hno : NoCrossLevelMixing P σ)
    (D E : DegreeTable)
    (hdegree : ∀ r j, (E (r,j) : ℝ)=∑ i, P r i j*(D (r,i) : ℝ)) (r : Fin 3) :
    (∑ i, (D (r,i) : ℝ)*(pulledHighTypes P σ r i : ℝ))=
      ∑ j, (E (r,j) : ℝ)*(σ r j : ℝ) := by
  simp_rw [pulled_high_matrix_identity P hP σ hσ hno,Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro j _
  rw [hdegree,Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  ring

end DegreeSix.Tensor

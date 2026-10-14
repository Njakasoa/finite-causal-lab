import DegreeSix.TensorSmoothingRealization
import DegreeSix.CubicMixing

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def applySmoothingProfile (s : SmoothingStep) (p : Potential) : Potential :=
  fun r i => if r=s.mode then
    (1-1/(s.gap : ℝ))*p r i+(1/(s.gap : ℝ))*p r (Equiv.swap s.source s.target i)
    else p r i

/-- Adjoint order is the fold-right order; the tensor operator uses fold-left. -/
def smoothingProfile (L : List SmoothingStep) (p : Potential) : Potential :=
  L.foldr applySmoothingProfile p

theorem swap_relabel_involution (t : Fin 3) (i j : Labels) (p : Potential) :
    relabelProfile (DegreeSix.Partitions.swapLabels t i j)
      (relabelProfile (DegreeSix.Partitions.swapLabels t i j) p)=p := by
  funext r k
  by_cases hr : r=t <;> simp [relabelProfile,DegreeSix.Partitions.swapLabels,hr]

theorem evaluate_swapped (t : Fin 3) (i j : Labels) (A : RealTensor) (p : Potential) :
    evaluate (permuteTensor (DegreeSix.Partitions.swapLabels t i j) A) p=
      evaluate A (relabelProfile (DegreeSix.Partitions.swapLabels t i j) p) := by
  have h := evaluate_permute (DegreeSix.Partitions.swapLabels t i j) A
    (relabelProfile (DegreeSix.Partitions.swapLabels t i j) p)
  rw [swap_relabel_involution] at h
  exact h

theorem evaluate_mix (a : ℝ) (A B : RealTensor) (p : Potential) :
    evaluate (mixTensor a A B) p=(1-a)*evaluate A p+a*evaluate B p := by
  rw [mix_tensor_eq_smul,evaluate_add,evaluate_smul,evaluate_smul]

theorem smoothing_profile_product (s : SmoothingStep) (p : Potential) (e : Cell) :
    applySmoothingProfile s p 0 e.1*applySmoothingProfile s p 1 e.2.1*
      applySmoothingProfile s p 2 e.2.2=
    (1-1/(s.gap : ℝ))*(p 0 e.1*p 1 e.2.1*p 2 e.2.2)+
      (1/(s.gap : ℝ))*(relabelProfile (DegreeSix.Partitions.swapLabels s.mode s.source s.target) p 0 e.1*
        relabelProfile (DegreeSix.Partitions.swapLabels s.mode s.source s.target) p 1 e.2.1*
        relabelProfile (DegreeSix.Partitions.swapLabels s.mode s.source s.target) p 2 e.2.2) := by
  obtain ⟨t,i,j,g⟩ := s
  fin_cases t <;> simp [applySmoothingProfile,relabelProfile,DegreeSix.Partitions.swapLabels] <;> ring

/-- Exact adjunction, valid for arbitrary real tensors and profiles and every
    stored gap; feasibility and positivity are unnecessary for this identity. -/
theorem evaluate_smoothing_step (s : SmoothingStep) (A : RealTensor) (p : Potential) :
    evaluate (applySmoothingStep s A) p=evaluate A (applySmoothingProfile s p) := by
  unfold applySmoothingStep
  rw [evaluate_mix,evaluate_swapped]
  unfold evaluate
  simp_rw [smoothing_profile_product]
  rw [Finset.mul_sum,Finset.mul_sum,← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro e _
  ring

theorem evaluate_smoothing_word (L : List SmoothingStep) (A : RealTensor) (p : Potential) :
    evaluate (smoothTensor L A) p=evaluate A (smoothingProfile L p) := by
  induction L generalizing A with
  | nil => rfl
  | cons s L ih =>
    change evaluate (smoothTensor L (applySmoothingStep s A)) p=
      evaluate A (applySmoothingProfile s (smoothingProfile L p))
    rw [ih,evaluate_smoothing_step]

theorem smoothing_profile_step_nonnegative (s : SmoothingStep) (hg : 2 ≤ s.gap)
    {p : Potential} (hp : ∀ t i, 0 ≤ p t i) : ∀ t i, 0 ≤ applySmoothingProfile s p t i := by
  have hw := smoothing_step_weight s hg
  intro t i
  unfold applySmoothingProfile
  split_ifs
  · exact add_nonneg (mul_nonneg (sub_nonneg.mpr hw.2) (hp t i))
      (mul_nonneg hw.1 (hp t _))
  · exact hp t i

theorem smoothing_profile_step_cubes_le (s : SmoothingStep) (hg : 2 ≤ s.gap)
    {p : Potential} (hp : ∀ t i, 0 ≤ p t i) (t : Fin 3) :
    (∑ i, (applySmoothingProfile s p t i)^3) ≤ ∑ i, (p t i)^3 := by
  have hw := smoothing_step_weight s hg
  by_cases ht : t=s.mode
  · subst t
    simp only [applySmoothingProfile,ite_true]
    calc
      _ ≤ ∑ i, ((1-1/(s.gap : ℝ))*(p s.mode i)^3+
          (1/(s.gap : ℝ))*(p s.mode (Equiv.swap s.source s.target i))^3) :=
        Finset.sum_le_sum (fun i _ => cubic_mix_le hw.1 hw.2 (hp _ i) (hp _ _))
      _ = _ := by
        rw [Finset.sum_add_distrib,← Finset.mul_sum,← Finset.mul_sum,
          Equiv.sum_comp (Equiv.swap s.source s.target) (fun i => (p s.mode i)^3)]
        ring
  · simp [applySmoothingProfile,ht]

/-- Arbitrary valid words preserve nonnegative profiles and contract each
    independent mode's sum of cubes, including profiles with zero coordinates. -/
theorem smoothing_profile_contraction (L : List SmoothingStep)
    (hL : ∀ s ∈ L, 2 ≤ s.gap) {p : Potential} (hp : ∀ t i, 0 ≤ p t i) :
    (∀ t i, 0 ≤ smoothingProfile L p t i) ∧
      ∀ t, (∑ i, (smoothingProfile L p t i)^3) ≤ ∑ i, (p t i)^3 := by
  induction L with
  | nil => exact ⟨hp,fun _ => le_rfl⟩
  | cons s L ih =>
    have hs := hL s (List.mem_cons_self)
    have ht := ih (fun u hu => hL u (List.mem_cons_of_mem s hu))
    exact ⟨smoothing_profile_step_nonnegative s hs ht.1,fun t =>
      (smoothing_profile_step_cubes_le s hs ht.1 t).trans (ht.2 t)⟩

theorem smoothing_unit_profile_subunit (L : List SmoothingStep)
    (hL : ∀ s ∈ L, 2 ≤ s.gap) {p : Potential} (hp : p ∈ unitDomain) :
    (∀ t i, 0 ≤ smoothingProfile L p t i) ∧
      ∀ t, (∑ i, (smoothingProfile L p t i)^3) ≤ 1 := by
  have h := smoothing_profile_contraction L hL hp.1
  exact ⟨h.1,fun t => (h.2 t).trans_eq (hp.2 t)⟩

end DegreeSix.Tensor

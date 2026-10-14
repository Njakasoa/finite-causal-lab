import DegreeSix.ProbabilityTaylorDecay
import DegreeSix.ReferenceCoordinateLimits

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling Filter

theorem centered_linear_coordinate_expansion (D : Potential →L[ℝ] ℝ)
    (c : ℝ) (h : Potential) (hh : centered h) :
    D h=∑ r, ∑ i, (D (coordinateBasis r i)-c)*h r i := by
  rw [linear_coordinate_expansion D h]
  have hzero : (∑ r, ∑ i, h r i)=0 := Finset.sum_eq_zero (fun r _ => hh r)
  simp only [sub_mul,Finset.sum_sub_distrib,← Finset.mul_sum]
  rw [hzero,mul_zero,sub_zero]
  apply Finset.sum_congr rfl
  intro r _
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem reference_centered_gradient_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (B : ι → Weights) (δ : Potential)
    (hs : ∀ᶠ n in l, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in l, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      l (𝓝 (δ r i))) (h : Potential) (hh : centered h) :
    Tendsto (fun n => (q n : ℝ)*fderiv ℝ (probabilityObjective (mergedTensor (B n)))
      (referenceProbability (q n)) h) l (𝓝 (-(15/128 : ℝ)*dot δ h)) := by
  have hc (r : Fin 3) (i : Labels) :=
    (reference_residual_coordinate_limit q hq B δ hs hm hδ r i).mul_const (h r i)
  have hsum := tendsto_finsetSum Finset.univ (fun r _ =>
    tendsto_finsetSum Finset.univ (fun i _ => hc r i))
  convert hsum using 1
  · funext n
    rw [centered_linear_coordinate_expansion _ (relaxedMinimum (q n)/3) h hh]
    simp only [Finset.mul_sum,mul_assoc]
  · simp only [dot,Finset.mul_sum,mul_assoc]

theorem reference_trial_taylor_identity (q : ℕ) (hq : 0<q) (A : RealTensor) (h : Potential) :
    (q : ℝ)^3*(probabilityObjective A (referenceTrial q h)-probabilityObjective A (referenceProbability q))=
      (q : ℝ)*fderiv ℝ (probabilityObjective A) (referenceProbability q) h+
      ((q : ℝ)⁻¹*fderiv ℝ (fderiv ℝ (probabilityObjective A)) (referenceProbability q) h h)/2+
      (q : ℝ)^3*probabilityTaylorRemainder A (referenceProbability q)
        (referenceTrial q h-referenceProbability q) := by
  have hqn : (q : ℝ)≠0 := by exact_mod_cast (ne_of_gt hq)
  unfold referenceTrial
  rw [add_sub_cancel_left]
  simp only [probabilityTaylorRemainder,map_smul,smul_apply,smul_eq_mul]
  field_simp [hqn]
  ring

theorem reference_trial_value_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (B : ι → Weights) (C : Weights) (δ : Potential)
    (hn : ∀ᶠ n in l, ∀ a i j k, 0≤B n a i j k)
    (hs : ∀ᶠ n in l, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in l, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      l (𝓝 (δ r i)))
    (hcell : ∀ e, Tendsto (fun n => mergedTensor (B n) e/(q n : ℝ)) l (𝓝 (mergedTensor C e)))
    (h : Potential) (hh : centered h) :
    Tendsto (fun n => (q n : ℝ)^3*(probabilityObjective (mergedTensor (B n)) (referenceTrial (q n) h)-
      probabilityObjective (mergedTensor (B n)) (referenceProbability (q n))))
      l (𝓝 (-(15/128 : ℝ)*dot δ h-(8/9 : ℝ)*quadratic C h)) := by
  have hgradient := reference_centered_gradient_limit q hq B δ hs hm hδ h hh
  have hhessian := (reference_hessian_bilinear_limit q hq _ C hcell h h).div_const 2
  have hm' : ∀ᶠ n in l, mass (mergedTensor (B n))=16*(q n : ℝ)+10 := by
    filter_upwards [hm] with n hmn
    exact merged_tensor_mass (q n) (B n) hmn
  have hn' : ∀ᶠ n in l, ∀ e, 0≤mergedTensor (B n) e := by
    filter_upwards [hn] with n hnn
    exact merged_nonnegative hnn
  have hremainder := reference_trial_taylor_remainder_limit q hq _ hn' hm' h hh
  have hsum := (hgradient.add hhessian).add hremainder
  have hlim : (-(15/128 : ℝ)*dot δ h+(-(16/9 : ℝ)*bilinear C h h)/2)+0=
      -(15/128 : ℝ)*dot δ h-(8/9 : ℝ)*quadratic C h := by unfold quadratic; ring
  rw [hlim] at hsum
  apply hsum.congr'
  filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ))] with n hqn
  exact (reference_trial_taylor_identity (q n) (by omega) (mergedTensor (B n)) h).symm

end DegreeSix.Tensor

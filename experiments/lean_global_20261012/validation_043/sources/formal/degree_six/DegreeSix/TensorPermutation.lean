import DegreeSix.TensorReference

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

abbrev TensorPermutations := Fin 3 → Equiv.Perm Labels

def permuteTensor (σ : TensorPermutations) (A : RealTensor) : RealTensor :=
  fun e => A (σ 0 e.1, σ 1 e.2.1, σ 2 e.2.2)

theorem unit_domain_relabel (σ : TensorPermutations) {p : Potential}
    (hp : p∈unitDomain) : relabelProfile σ p∈unitDomain := by
  refine ⟨fun t i => hp.1 t (σ t i),?_⟩
  intro t
  change (∑ i, (p t (σ t i))^3)=1
  rw [Equiv.sum_comp (σ t) (fun i => (p t i)^3)]
  exact hp.2 t

theorem evaluate_permute (σ : TensorPermutations) (A : RealTensor) (p : Potential) :
    evaluate (permuteTensor σ A) (relabelProfile σ p)=evaluate A p := by
  simp only [evaluate,permuteTensor,relabelProfile,Fintype.sum_prod_type]
  exact DegreeSix.Partitions.sum_permuted_triple σ
    (fun i j k => A (i,j,k)*(p 0 i*p 1 j*p 2 k))

/-- Independent permutations in each of the three modes preserve the actual
    multilinear norm. No category-preservation assumption is imposed. -/
theorem norm_permute (σ : TensorPermutations) (A : RealTensor) :
    norm (permuteTensor σ A)=norm A := by
  apply le_antisymm
  · obtain ⟨p,hp,_,he⟩ := norm_maximizer (permuteTensor σ A)
    let r := relabelProfile (fun t => (σ t).symm) p
    have hr : r∈unitDomain := unit_domain_relabel _ hp
    have hback : relabelProfile σ r=p := by
      funext t i
      simp [r,relabelProfile]
    rw [he,← hback,evaluate_permute]
    exact evaluate_le_norm A hr
  · obtain ⟨p,hp,_,he⟩ := norm_maximizer A
    rw [he,← evaluate_permute σ A p]
    exact evaluate_le_norm _ (unit_domain_relabel σ hp)

theorem mass_permute (σ : TensorPermutations) (A : RealTensor) :
    mass (permuteTensor σ A)=mass A := by
  simp only [mass,permuteTensor,Fintype.sum_prod_type]
  exact DegreeSix.Partitions.sum_permuted_triple σ (fun i j k => A (i,j,k))

theorem margin_as_three_sums (A : RealTensor) (t : Fin 3) (i : Labels) :
    margin A t i=![∑ j, ∑ k, A (i,j,k),∑ j, ∑ k, A (j,i,k),∑ j, ∑ k, A (j,k,i)] t := by
  fin_cases t <;> simp only [margin,Fintype.sum_prod_type]
  · change (∑ x : Labels, ∑ y : Labels, ∑ z : Labels,
      if x=i then A (x,y,z) else 0)=∑ j, ∑ k, A (i,j,k)
    simp
  · change (∑ x : Labels, ∑ y : Labels, ∑ z : Labels,
      if y=i then A (x,y,z) else 0)=∑ j, ∑ k, A (j,i,k)
    simp
  · change (∑ x : Labels, ∑ y : Labels, ∑ z : Labels,
      if z=i then A (x,y,z) else 0)=∑ j, ∑ k, A (j,k,i)
    simp

theorem margin_permute (σ : TensorPermutations) (A : RealTensor) (t : Fin 3) (i : Labels) :
    margin (permuteTensor σ A) t i=margin A t (σ t i) := by
  rw [margin_as_three_sums,margin_as_three_sums]
  fin_cases t <;> simp only [permuteTensor]
  · exact DegreeSix.Partitions.sum_permuted_pair (σ 1) (σ 2) (fun j k => A (σ 0 i,j,k))
  · exact DegreeSix.Partitions.sum_permuted_pair (σ 0) (σ 2) (fun j k => A (j,σ 1 i,k))
  · exact DegreeSix.Partitions.sum_permuted_pair (σ 0) (σ 1) (fun j k => A (j,k,σ 2 i))

def mixTensor (a : ℝ) (A B : RealTensor) : RealTensor := fun e => (1-a)*A e+a*B e

theorem mix_tensor_eq_smul (a : ℝ) (A B : RealTensor) :
    mixTensor a A B=(1-a) • A+a • B := rfl

theorem mix_tensor_nonnegative {a : ℝ} (ha : 0≤a) (ha' : a≤1)
    {A B : RealTensor} (hA : ∀ e, 0≤A e) (hB : ∀ e, 0≤B e) :
    ∀ e, 0≤mixTensor a A B e := by
  intro e
  exact add_nonneg (mul_nonneg (sub_nonneg.mpr ha') (hA e)) (mul_nonneg ha (hB e))

theorem mass_mix (a : ℝ) (A B : RealTensor) :
    mass (mixTensor a A B)=(1-a)*mass A+a*mass B := by
  simp only [mass,mixTensor,Finset.sum_add_distrib,Finset.mul_sum]

theorem margin_mix (a : ℝ) (A B : RealTensor) (t : Fin 3) (i : Labels) :
    margin (mixTensor a A B) t i=(1-a)*margin A t i+a*margin B t i := by
  rw [margin_as_three_sums,margin_as_three_sums,margin_as_three_sums]
  fin_cases t <;> simp [mixTensor,Finset.sum_add_distrib,Finset.mul_sum]

theorem norm_mix_le {a : ℝ} (ha : 0≤a) (ha' : a≤1) (A B : RealTensor) :
    norm (mixTensor a A B)≤(1-a)*norm A+a*norm B := by
  rw [mix_tensor_eq_smul]
  exact (norm_add_le _ _).trans_eq (by
    rw [norm_smul _ (sub_nonneg.mpr ha'),norm_smul _ ha])

/-- A convex mixture with any independent label permutation contracts the
    actual tensor norm. This will realize exact unit margin transfers. -/
theorem norm_permute_mix_le {a : ℝ} (ha : 0≤a) (ha' : a≤1)
    (σ : TensorPermutations) (A : RealTensor) :
    norm (mixTensor a A (permuteTensor σ A))≤norm A := by
  have h := norm_mix_le ha ha' A (permuteTensor σ A)
  rw [norm_permute] at h
  nlinarith

end DegreeSix.Tensor

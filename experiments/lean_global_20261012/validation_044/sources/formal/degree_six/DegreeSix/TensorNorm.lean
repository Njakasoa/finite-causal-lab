import DegreeSix.PlanProfileConditions
import Mathlib.Topology.Order.Compact
import Mathlib.Tactic.FunProp

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

abbrev Cell := Labels × Labels × Labels
abbrev RealTensor := Cell → ℝ
abbrev IntegerTensor := Cell → ℕ

/-- Three independent nonnegative vectors, each normalized in l3. -/
def unitDomain : Set Potential :=
  {p | (∀ t i, 0≤p t i) ∧ ∀ t, (∑ i, (p t i)^3)=1}

def basisProfile : Potential := fun _ i => if i=0 then 1 else 0

theorem basis_profile_mem : basisProfile∈unitDomain := by
  constructor
  · intro t i
    unfold basisProfile
    split <;> norm_num
  · intro t
    simp [basisProfile,ite_pow]

theorem unit_domain_nonempty : unitDomain.Nonempty := ⟨basisProfile,basis_profile_mem⟩

theorem unit_domain_closed : IsClosed unitDomain := by
  unfold unitDomain
  simp only [Set.ofPred_and,Set.ofPred_forall]
  refine (isClosed_iInter (fun t => isClosed_iInter (fun i =>
    isClosed_le continuous_const (by fun_prop)))).inter ?_
  exact isClosed_iInter (fun t => isClosed_eq (by fun_prop) continuous_const)

theorem unit_coordinate_bounds {p : Potential} (hp : p∈unitDomain)
    (t : Fin 3) (i : Labels) : 0≤p t i ∧ p t i≤1 := by
  refine ⟨hp.1 t i,?_⟩
  have h : (p t i)^3≤1 := by
    rw [← hp.2 t]
    exact Finset.single_le_sum (fun j _ => pow_nonneg (hp.1 t j) 3) (Finset.mem_univ i)
  exact le_of_pow_le_pow_left₀ (n := 3) (by decide) (by norm_num) (by simpa using h)

theorem unit_domain_compact : IsCompact unitDomain := by
  apply (isCompact_Icc (a := (0 : Potential)) (b := (fun _ _ => 1))).of_isClosed_subset
    unit_domain_closed
  intro p hp
  exact ⟨fun t i => (unit_coordinate_bounds hp t i).1,
    fun t i => (unit_coordinate_bounds hp t i).2⟩

def evaluate (A : RealTensor) (p : Potential) : ℝ :=
  ∑ e, A e*(p 0 e.1*p 1 e.2.1*p 2 e.2.2)

theorem evaluate_continuous (A : RealTensor) : Continuous (evaluate A) := by
  unfold evaluate
  fun_prop

/-- The manuscript's nonnegative multilinear l3 maximum, with independent
    vectors in its three modes. It is not a diagonal symmetric form. -/
def norm (A : RealTensor) : ℝ := sSup (evaluate A '' unitDomain)

theorem norm_maximizer (A : RealTensor) :
    ∃ p, p∈unitDomain ∧ IsMaxOn (evaluate A) unitDomain p ∧ norm A=evaluate A p := by
  obtain ⟨p,hp,hmax⟩ := unit_domain_compact.exists_isMaxOn unit_domain_nonempty
    (evaluate_continuous A).continuousOn
  have hg : IsGreatest (evaluate A '' unitDomain) (evaluate A p) := by
    refine ⟨Set.mem_image_of_mem _ hp,?_⟩
    rintro v ⟨q,hq,rfl⟩
    exact hmax hq
  exact ⟨p,hp,hmax,hg.csSup_eq⟩

theorem evaluate_le_norm (A : RealTensor) {p : Potential} (hp : p∈unitDomain) :
    evaluate A p≤norm A := by
  obtain ⟨q,hq,hmax,he⟩ := norm_maximizer A
  rw [he]
  exact hmax hp

theorem norm_nonnegative {A : RealTensor} (hA : ∀ e, 0≤A e) : 0≤norm A := by
  obtain ⟨p,hp,_,he⟩ := norm_maximizer A
  rw [he]
  exact Finset.sum_nonneg (fun e _ => mul_nonneg (hA e)
    (mul_nonneg (mul_nonneg (hp.1 0 _) (hp.1 1 _)) (hp.1 2 _)))

theorem evaluate_add (A B : RealTensor) (p : Potential) :
    evaluate (A+B) p=evaluate A p+evaluate B p := by
  simp only [evaluate,Pi.add_apply,add_mul,Finset.sum_add_distrib]

theorem evaluate_smul (a : ℝ) (A : RealTensor) (p : Potential) :
    evaluate (a • A) p=a*evaluate A p := by
  simp only [evaluate,Pi.smul_apply,smul_eq_mul,mul_assoc,Finset.mul_sum]

theorem evaluate_mono {A B : RealTensor} (h : ∀ e, A e≤B e)
    {p : Potential} (hp : p∈unitDomain) : evaluate A p≤evaluate B p := by
  exact Finset.sum_le_sum (fun e _ => mul_le_mul_of_nonneg_right (h e)
    (mul_nonneg (mul_nonneg (hp.1 0 _) (hp.1 1 _)) (hp.1 2 _)))

theorem norm_mono {A B : RealTensor} (h : ∀ e, A e≤B e) : norm A≤norm B := by
  obtain ⟨p,hp,_,he⟩ := norm_maximizer A
  rw [he]
  exact (evaluate_mono h hp).trans (evaluate_le_norm B hp)

theorem norm_add_le (A B : RealTensor) : norm (A+B)≤norm A+norm B := by
  obtain ⟨p,hp,_,he⟩ := norm_maximizer (A+B)
  rw [he,evaluate_add]
  exact add_le_add (evaluate_le_norm A hp) (evaluate_le_norm B hp)

theorem norm_smul (a : ℝ) (ha : 0≤a) (A : RealTensor) : norm (a • A)=a*norm A := by
  apply le_antisymm
  · obtain ⟨p,hp,_,he⟩ := norm_maximizer (a • A)
    rw [he,evaluate_smul]
    exact mul_le_mul_of_nonneg_left (evaluate_le_norm A hp) ha
  · obtain ⟨p,hp,_,he⟩ := norm_maximizer A
    rw [he,← evaluate_smul]
    exact evaluate_le_norm _ hp

theorem norm_zero : norm (0 : RealTensor)=0 := by
  obtain ⟨p,_,_,he⟩ := norm_maximizer (0 : RealTensor)
  simpa [evaluate] using he

end DegreeSix.Tensor

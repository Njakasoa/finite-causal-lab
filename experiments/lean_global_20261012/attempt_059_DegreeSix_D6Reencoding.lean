import DegreeSix.D6BlockArithmetic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Balancing
open scoped BigOperators

def sideTarget (l s : Fin 2) : ℝ :=
  let low := if s=0 then (2/9 : ℝ) else 1/15
  if l=0 then low else 1-low

def sideAllowed (l i j k : Fin 2) : Prop := i.val+j.val+k.val=l.val+1

def baseDegree (k : ℕ) (s : Fin 2) : ℕ := if s=0 then 10*k else 3*k

def referenceDegree (k : ℕ) (s : Fin 2) : ℝ :=
  if s=0 then 10*(k : ℝ)+4/9 else 3*(k : ℝ)+2/15

def markedCategory (s : Fin 2) (b : Bool) : Fin 4 :=
  ⟨2*s.val+(if b then 1 else 0),by have h := s.isLt; split_ifs <;> omega⟩

def degreeCategory (k : ℕ) (s : Fin 2) (D : ℕ) : Fin 4 :=
  markedCategory s (decide (D=baseDegree k s+1))

theorem degree_category_side (k : ℕ) (s : Fin 2) (D : ℕ) :
    (degreeCategory k s D).val/2=s.val := by
  unfold degreeCategory
  cases decide (D=baseDegree k s+1) <;> fin_cases s <;> rfl

theorem degree_category_target (k : ℕ) (s l : Fin 2) (D : ℕ) :
    Coupling.categoryTarget l (degreeCategory k s D)=sideTarget l s := by
  unfold degreeCategory
  cases decide (D=baseDegree k s+1) <;> fin_cases s <;> fin_cases l <;>
    norm_num [markedCategory,Coupling.categoryTarget,sideTarget]

theorem degree_category_charge (k : ℕ) (s : Fin 2) (D : ℕ)
    (hD : baseDegree k s≤D ∧ D≤baseDegree k s+1) :
    Coupling.categoryCharge (degreeCategory k s D)=(D : ℝ)-referenceDegree k s := by
  have hd : D=baseDegree k s ∨ D=baseDegree k s+1 := by omega
  rcases hd with hd | hd
  · subst D
    fin_cases s <;>
      norm_num [degreeCategory,markedCategory,baseDegree,referenceDegree,Coupling.categoryCharge] <;> ring
  · subst D
    fin_cases s <;>
      norm_num [degreeCategory,markedCategory,baseDegree,referenceDegree,Coupling.categoryCharge] <;> ring

theorem side_targets_normalized (s : Fin 2) : sideTarget 0 s+sideTarget 1 s=1 := by
  fin_cases s <;> norm_num [sideTarget]

theorem side_allowed_swap01 (l i j k : Fin 2) :
    sideAllowed l i j k ↔ sideAllowed l j i k := by
  unfold sideAllowed
  omega

theorem side_allowed_swap12 (l i j k : Fin 2) :
    sideAllowed l i j k ↔ sideAllowed l i k j := by
  unfold sideAllowed
  omega

variable {I : Type*} [Fintype I]

def degreePartition (k : ℕ) (g : Fin 3 → I → Fin 2) (D : (Fin 3 × I) → ℕ) :
    Fin 3 → I → Fin 4 := fun t i => degreeCategory k (g t i) (D (t,i))

theorem degree_partition_feasible (k : ℕ) (g : Fin 3 → I → Fin 2)
    (D : (Fin 3 × I) → ℕ) {B : Populations.CategoryWeights I}
    (hB : Partitions.LabeledFeasible sideTarget sideAllowed g B) :
    Partitions.LabeledFeasible Coupling.categoryTarget Coupling.categoryAllowed
      (degreePartition k g D) B := by
  refine ⟨hB.1,?_,?_⟩
  · intro l i j h hn
    apply hB.2.1 l i j h
    simpa only [Coupling.categoryAllowed,degreePartition,degree_category_side,sideAllowed] using hn
  · intro l t i
    rw [hB.2.2]
    exact (degree_category_target k (g t i) l (D (t,i))).symm

/-- Re-encoding preserves the complete coupling constraints and every energy
    test. Its categories and charges are exactly those of the D6 certificate. -/
theorem degree_partition_certificate (k : ℕ) (g : Fin 3 → I → Fin 2)
    (D : (Fin 3 × I) → ℕ) (R : ℝ)
    (hD : ∀ t i, baseDegree k (g t i)≤D (t,i) ∧ D (t,i)≤baseDegree k (g t i)+1)
    (hc : Partitions.ProfileCertificate sideTarget sideAllowed g
      (Partitions.degreeCharge (referenceDegree k) g D) R) :
    Populations.Certificate Coupling.categoryTarget Coupling.categoryAllowed
      Coupling.categoryCharge (fun t => Partitions.count (degreePartition k g D t)) R := by
  obtain ⟨B,hB,hR⟩ := hc
  apply (Partitions.population_certificate_iff Coupling.categoryTarget Coupling.categoryAllowed
    (degreePartition k g D) Partitions.d6_targets_normalized Coupling.categoryCharge R).mp
  refine ⟨B,degree_partition_feasible k g D hB,?_⟩
  have he : (fun t i => Coupling.categoryCharge (degreePartition k g D t i))=
      Partitions.degreeCharge (referenceDegree k) g D := by
    funext t i
    exact degree_category_charge k (g t i) (D (t,i)) (hD t i)
  simpa only [he] using hR

end DegreeSix.Balancing

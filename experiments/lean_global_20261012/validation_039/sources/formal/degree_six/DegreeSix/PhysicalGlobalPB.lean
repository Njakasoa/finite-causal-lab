import DegreeSix.LabelGlobalPB
import DegreeSix.IntegerProfiles

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Balancing
open scoped BigOperators
open DegreeSix.Partitions DegreeSix.Coupling

def categorySide (c : Fin 4) : Fin 2 :=
  ⟨c.val/2,by have h := c.isLt; omega⟩

def physicalSide (t : Fin 3) (i : Labels) : Fin 2 := categorySide (category t i)

theorem physical_side_indicator (t : Fin 3) (i : Labels) :
    (physicalSide t i).val=highIndicator t i := by
  unfold physicalSide highIndicator
  generalize category t i=c
  fin_cases c <;> decide

theorem physical_side_high (t : Fin 3) (i : Labels) :
    physicalSide t i=1 ↔ highIndicator t i=1 := by
  rw [← physical_side_indicator]
  exact Fin.ext_iff

theorem physical_side_counts (t : Fin 3) :
    count (physicalSide t) 0=6 ∧ count (physicalSide t) 1=10 := by
  have h : (fiber (physicalSide t) 0).card=6 ∧
      (fiber (physicalSide t) 1).card=10 := by
    fin_cases t <;> decide
  change ((fiber (physicalSide t) 0).card : ℝ)=6 ∧
    ((fiber (physicalSide t) 1).card : ℝ)=10
  exact ⟨by exact_mod_cast h.1,by exact_mod_cast h.2⟩

theorem physical_side_target (l : Fin 2) (t : Fin 3) (i : Labels) :
    sideTarget l (physicalSide t i)=target l t i := by
  unfold physicalSide target
  generalize category t i=c
  fin_cases c <;> fin_cases l <;> norm_num [categorySide,sideTarget,categoryTarget]

theorem physical_side_feasible {B : Weights} (hB : Coupling.Feasible B) :
    LabeledFeasible sideTarget sideAllowed physicalSide B := by
  refine ⟨hB.1,hB.2.1,?_⟩
  intro l t i
  exact (hB.2.2 l t i).trans (physical_side_target l t i).symm

theorem physical_reference_degree (k : ℕ) (t : Fin 3) (i : Labels) :
    referenceDegree k (physicalSide t i)=relaxedDegree (45*k+7) t i := by
  unfold physicalSide relaxedDegree
  generalize category t i=c
  fin_cases c <;> norm_num [categorySide,referenceDegree] <;> ring

theorem physical_reference_sum (k : ℕ) (t : Fin 3) :
    (∑ i, referenceDegree k (physicalSide t i))=90*(k : ℝ)+4 := by
  rw [← sum_counts (physicalSide t) (referenceDegree k),Fin.sum_univ_two,
    (physical_side_counts t).1,(physical_side_counts t).2]
  norm_num [referenceDegree]
  ring

theorem physical_high_reference_sum (k : ℕ) (t : Fin 3) :
    (∑ i, if physicalSide t i=1 then referenceDegree k (physicalSide t i) else 0)=
      30*(k : ℝ)+4/3 := by
  rw [← sum_counts (physicalSide t)
    (fun b => if b=1 then referenceDegree k b else 0),Fin.sum_univ_two,
    (physical_side_counts t).1,(physical_side_counts t).2]
  norm_num [referenceDegree]
  ring

/-- The explicit CP degree conditions from the manuscript: natural first-layer
    degrees within the total margins, mode centering, and global high centering.
    This definition does not assume canonical comparison or a construction. -/
def ProfileConditions (q : ℕ) (δ : Potential) : Prop :=
  (∀ t i, ∃ d : ℕ, d≤q+highIndicator t i ∧
    (d : ℝ)=relaxedDegree q t i+δ t i) ∧
  centered δ ∧ (∑ t, ∑ i, if highIndicator t i=1 then δ t i else 0)=0

theorem profile_conditions_degrees (k : ℕ) (δ : Potential)
    (hδ : ProfileConditions (45*k+7) δ) :
    ∃ D : (Fin 3 × Labels) → ℕ,
      (∀ r, D r≤45*k+7+(physicalSide r.1 r.2).val) ∧
      (∀ t, (∑ i, D (t,i))=90*k+4) ∧
      (∑ t, ∑ i, if physicalSide t i=1 then D (t,i) else 0)=90*k+4 ∧
      degreeCharge (referenceDegree k) physicalSide D=δ := by
  classical
  obtain ⟨hdeg,hcenter,hhigh⟩ := hδ
  choose d hd hdval using hdeg
  let D : (Fin 3 × Labels) → ℕ := fun r => d r.1 r.2
  have he (t : Fin 3) (i : Labels) :
      (D (t,i) : ℝ)=referenceDegree k (physicalSide t i)+δ t i := by
    rw [physical_reference_degree]
    simpa only [Nat.cast_add,Nat.cast_mul,Nat.cast_ofNat] using hdval t i
  refine ⟨D,?_,?_,?_,?_⟩
  · intro r
    rw [physical_side_indicator]
    exact hd r.1 r.2
  · intro t
    have h : ((∑ i, D (t,i) : ℕ) : ℝ)=90*(k : ℝ)+4 := by
      simp only [Nat.cast_sum,he,Finset.sum_add_distrib]
      rw [physical_reference_sum,hcenter t,add_zero]
    exact_mod_cast h
  · have hh : (∑ t, ∑ i, if physicalSide t i=1 then δ t i else 0)=0 := by
      simpa only [physical_side_high] using hhigh
    have hi (t : Fin 3) (i : Labels) :
        ((if physicalSide t i=1 then D (t,i) else 0 : ℕ) : ℝ)=
          (if physicalSide t i=1 then referenceDegree k (physicalSide t i) else 0)+
            (if physicalSide t i=1 then δ t i else 0) := by
      by_cases h : physicalSide t i=1 <;> simp [h,he]
    have h : ((∑ t, ∑ i, if physicalSide t i=1 then D (t,i) else 0 : ℕ) : ℝ)=
        90*(k : ℝ)+4 := by
      simp only [Nat.cast_sum,hi,Finset.sum_add_distrib]
      rw [hh]
      simp only [physical_high_reference_sum,Fin.sum_univ_three]
      ring
    exact_mod_cast h
  · funext t i
    change (D (t,i) : ℝ)-referenceDegree k (physicalSide t i)=δ t i
    rw [he]
    ring

/-- Full physical PB in the D6 class: every profile satisfying the stated
    integer degree conditions, against every feasible coupling. No
    accessibility, symmetry, positive rank or finite energy is assumed. -/
theorem physical_global_pb {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) (k : ℕ) (δ : Potential)
    (hδ : ProfileConditions (45*k+7) δ) {B : Weights} (hB : Coupling.Feasible B) :
    (pencilEnergy θ : EReal)≤Coupling.energy B δ := by
  obtain ⟨D,hd,hrow,hhigh,hcharge⟩ := profile_conditions_degrees k δ hδ
  have he := labeled_global_energy_lower_bound hθ hf k physicalSide D
    (by decide) (fun t => (physical_side_counts t).1)
    (fun t => (physical_side_counts t).2) hd hrow hhigh (physical_side_feasible hB)
  rw [hcharge,d6_labeled_energy_eq hB hδ.2.1] at he
  exact he

end DegreeSix.Balancing

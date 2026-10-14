import DegreeSix.TensorPermutation

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

abbrev DegreeTable := (Fin 3 × Labels) → ℕ

def HasMargins (D : DegreeTable) (A : RealTensor) : Prop :=
  ∀ t i, margin A t i=(D (t,i) : ℝ)

/-- A certificate for the actual tensor relaxation, retaining natural margins
    and a bound on its actual multilinear norm. -/
def MarginCertificate (q : ℕ) (D : DegreeTable) (R : ℝ) : Prop :=
  ∃ A, A∈relaxedDomain q ∧ HasMargins D A ∧ norm A≤R

theorem margin_transfer_mix (D : DegreeTable) (A : RealTensor) (hD : HasMargins D A)
    (t : Fin 3) (i j : Labels) (hd : D (t,j)+2≤D (t,i)) :
    HasMargins (DegreeSix.Blocks.transfer D (t,i) (t,j))
      (mixTensor (1/((D (t,i) : ℝ)-(D (t,j) : ℝ))) A
        (permuteTensor (DegreeSix.Partitions.swapLabels t i j) A)) := by
  have he := DegreeSix.Partitions.charge_transfer_mix
    (fun _ : Unit => (0 : ℝ)) (fun (_ : Fin 3) (_ : Labels) => ()) D t i j rfl hd
  intro r k
  have hv := congrFun (congrFun he r) k
  simp only [DegreeSix.Partitions.degreeCharge,DegreeSix.Populations.mixPopulation,
    DegreeSix.Partitions.permuteLabels,sub_zero] at hv
  rw [margin_mix,margin_permute,hD,hD]
  exact hv.symm

/-- Every allowed natural unit transfer is realized by an actual nonnegative
    real tensor, with integral margins and no increase of its norm. -/
theorem margin_certificate_transfer {q : ℕ} {D : DegreeTable} {R : ℝ}
    (hc : MarginCertificate q D R) (t : Fin 3) (i j : Labels)
    (hd : D (t,j)+2≤D (t,i)) :
    MarginCertificate q (DegreeSix.Blocks.transfer D (t,i) (t,j)) R := by
  obtain ⟨A,hA,hD,hR⟩ := hc
  let w : ℝ := 1/((D (t,i) : ℝ)-(D (t,j) : ℝ))
  let σ := DegreeSix.Partitions.swapLabels t i j
  let X := mixTensor w A (permuteTensor σ A)
  have hw := balancing_weight (by exact_mod_cast hd : (D (t,j) : ℝ)+2≤(D (t,i) : ℝ))
  have hX : HasMargins (DegreeSix.Blocks.transfer D (t,i) (t,j)) X :=
    margin_transfer_mix D A hD t i j hd
  refine ⟨X,?_,hX,?_⟩
  · apply (relaxed_iff_integer_margins q X).mpr
    refine ⟨mix_tensor_nonnegative hw.1 hw.2.1 hA.1
      (fun e => hA.1 (σ 0 e.1,σ 1 e.2.1,σ 2 e.2.2)),?_,?_⟩
    · change mass (mixTensor w A (permuteTensor σ A))= _
      rw [mass_mix,mass_permute,hA.2.1]
      ring
    · intro r k
      exact ⟨DegreeSix.Blocks.transfer D (t,i) (t,j) (r,k),hX r k⟩
  · exact (norm_permute_mix_le hw.1 hw.2.1 σ A).trans hR

theorem margin_certificate_moves {q : ℕ} {D E : DegreeTable} {R : ℝ}
    (h : DegreeSix.Blocks.Moves (fun r : Fin 3 × Labels => r.1) D E)
    (hc : MarginCertificate q D R) : MarginCertificate q E R := by
  induction h with
  | refl => exact hc
  | step prior x y hγ hd ih =>
    obtain ⟨t,i⟩ := x
    obtain ⟨r,j⟩ := y
    change t=r at hγ
    subst r
    exact margin_certificate_transfer ih t i j hd

theorem has_margins_sum {q : ℕ} {A : RealTensor} (hA : A∈relaxedDomain q)
    {D : DegreeTable} (hD : HasMargins D A) (t : Fin 3) :
    (∑ i, D (t,i))=16*q+10 := by
  have hd (s : Fin 3) (i : Labels) : margin A s i=(D (s,i) : ℝ) := hD s i
  have he := sum_margins A t
  simp only [hd,hA.2.1] at he
  exact_mod_cast he

/-- Termination is supplied by strict descent of the natural sum of squares.
    It produces an actual tensor and does not assume a bounded search or
    reachability from a prescribed tensor. -/
theorem exists_balanced_tensor (q : ℕ) {A : RealTensor} (hA : A∈relaxedDomain q) :
    ∃ (D : DegreeTable) (B : RealTensor), B∈relaxedDomain q ∧ HasMargins D B ∧
      norm B≤norm A ∧ (∀ t i j, D (t,i)≤D (t,j)+1) := by
  have hint := ((relaxed_iff_integer_margins q A).mp hA).2.2
  let D : DegreeTable := fun r => Classical.choose (hint r.1 r.2)
  have hD : HasMargins D A := fun t i => Classical.choose_spec (hint t i)
  obtain ⟨E,h,hb⟩ := DegreeSix.Blocks.exists_balanced_moves
    (fun r : Fin 3 × Labels => r.1) D
  obtain ⟨B,hB,hE,hR⟩ := margin_certificate_moves h
    (show MarginCertificate q D (norm A) from ⟨A,hA,hD,le_rfl⟩)
  exact ⟨E,B,hB,hE,hR,fun t i j => hb (t,i) (t,j) rfl⟩

end DegreeSix.Tensor

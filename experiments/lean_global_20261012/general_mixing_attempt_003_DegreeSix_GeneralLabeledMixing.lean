import DegreeSix.GeneralPopulationLabeled

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.Labeled.Mixing
open scoped BigOperators

variable {Mode Label Layer : Type*}
variable [Fintype Mode] [Fintype Label] [Fintype Layer]
variable [DecidableEq Mode] [DecidableEq Label]

/-- Identity on every other mode, and a genuine label exchange on mode s. -/
def coordinateSwap (s : Mode) (i j : Label) (t : Mode) : Equiv.Perm Label :=
  if t=s then Equiv.swap i j else Equiv.refl Label

omit [Fintype Mode] [Fintype Label] in
theorem coordinate_swap_involutive (s : Mode) (i j : Label) (t : Mode) (k : Label) :
    coordinateSwap s i j t (coordinateSwap s i j t k)=k := by
  by_cases ht : t=s <;> simp [coordinateSwap,ht,Equiv.swap_apply_self]

def cellSwap (s : Mode) (i j : Label) :
    Equiv.Perm (Layer × (Mode → Label)) where
  toFun z := (z.1,fun t => coordinateSwap s i j t (z.2 t))
  invFun z := (z.1,fun t => coordinateSwap s i j t (z.2 t))
  left_inv z := by
    apply Prod.ext
    · rfl
    · funext t; exact coordinate_swap_involutive s i j t (z.2 t)
  right_inv z := by
    apply Prod.ext
    · rfl
    · funext t; exact coordinate_swap_involutive s i j t (z.2 t)

omit [Fintype Mode] [Fintype Label] [Fintype Layer] in
theorem cell_swap_involutive (s : Mode) (i j : Label)
    (z : Layer × (Mode → Label)) : cellSwap s i j (cellSwap s i j z)=z := by
  exact (cellSwap s i j).symm_apply_apply z

def swapPopulation (s : Mode) (i j : Label) (p : Population Mode Label) :
    Population Mode Label := fun t k => p t (coordinateSwap s i j t k)

def swapWeights (s : Mode) (i j : Label) (B : Layer × (Mode → Label) → ℝ) :
    Layer × (Mode → Label) → ℝ := fun z => B (cellSwap s i j z)

def mixedPopulation (a : ℝ) (s : Mode) (i j : Label) (p : Population Mode Label) :
    Population Mode Label := mixPopulation a p (swapPopulation s i j p)

def mixedWeights (a : ℝ) (s : Mode) (i j : Label) (B : Layer × (Mode → Label) → ℝ) :
    Layer × (Mode → Label) → ℝ := mixWeights a B (swapWeights s i j B)

def pairing (δ p : Population Mode Label) : ℝ := ∑ t, ∑ k, δ t k*p t k

def squareMass (p : Population Mode Label) : ℝ := ∑ t, ∑ k, (p t k)^2

def dispersion (s : Mode) (i j : Label) (p : Population Mode Label) : ℝ :=
  ∑ t, ∑ k, (p t k-swapPopulation s i j p t k)^2

def linearPart (H : ℝ) (δ p : Population Mode Label) : ℝ :=
  ∑ t, ∑ k, (2*δ t k*p t k-H*(p t k)^2)

theorem dispersion_nonnegative (s : Mode) (i j : Label) (p : Population Mode Label) :
    0≤dispersion s i j p := by
  exact Finset.sum_nonneg (fun t _ => Finset.sum_nonneg (fun k _ => sq_nonneg _))

theorem dispersion_single_mode (s : Mode) (i j : Label) (p : Population Mode Label) :
    dispersion s i j p=∑ k, (p s k-p s (Equiv.swap i j k))^2 := by
  unfold dispersion
  have he (t : Mode) : (∑ k, (p t k-swapPopulation s i j p t k)^2)=
      if t=s then ∑ k, (p s k-p s (Equiv.swap i j k))^2 else 0 := by
    by_cases ht : t=s
    · subst t; simp [swapPopulation,coordinateSwap]
    · simp [swapPopulation,coordinateSwap,ht]
  simp only [he,Finset.sum_ite_eq',Finset.mem_univ,ite_true]

theorem swap_pairing (s : Mode) (i j : Label) (δ p : Population Mode Label) :
    pairing (swapPopulation s i j δ) p=pairing δ (swapPopulation s i j p) := by
  unfold pairing swapPopulation
  apply Finset.sum_congr rfl
  intro t _
  have h := Equiv.sum_comp (coordinateSwap s i j t)
    (fun k => δ t k*p t (coordinateSwap s i j t k))
  simpa only [coordinate_swap_involutive] using h

theorem mixed_pairing (a : ℝ) (s : Mode) (i j : Label) (δ p : Population Mode Label) :
    pairing (mixedPopulation a s i j δ) p=pairing δ (mixedPopulation a s i j p) := by
  simp only [pairing,mixedPopulation,mixPopulation,add_mul,mul_add,mul_assoc,
    Finset.sum_add_distrib,← Finset.mul_sum]
  have h := swap_pairing s i j δ p
  unfold pairing at h
  rw [h]
  simp only [mul_left_comm (b := (1-a)),mul_left_comm (b := a),← Finset.mul_sum]

theorem swapped_square_mass (s : Mode) (i j : Label) (p : Population Mode Label) :
    squareMass (swapPopulation s i j p)=squareMass p := by
  unfold squareMass swapPopulation
  exact Finset.sum_congr rfl (fun t _ =>
    Equiv.sum_comp (coordinateSwap s i j t) (fun k => (p t k)^2))

theorem mixed_square_mass (a : ℝ) (s : Mode) (i j : Label) (p : Population Mode Label) :
    squareMass (mixedPopulation a s i j p)=
      squareMass p-a*(1-a)*dispersion s i j p := by
  calc
    _=∑ t, ∑ k, ((1-a)*(p t k)^2+a*(swapPopulation s i j p t k)^2-
        (a*(1-a))*(p t k-swapPopulation s i j p t k)^2) := by
      apply Finset.sum_congr rfl
      intro t _
      apply Finset.sum_congr rfl
      intro k _
      unfold mixedPopulation mixPopulation
      ring
    _=(1-a)*squareMass p+a*squareMass (swapPopulation s i j p)-
        (a*(1-a))*dispersion s i j p := by
      simp only [Finset.sum_sub_distrib,Finset.sum_add_distrib,← Finset.mul_sum,
        squareMass,dispersion]
    _=_ := by rw [swapped_square_mass]; ring

omit [DecidableEq Mode] [DecidableEq Label] in
theorem linear_part_expression (H : ℝ) (δ p : Population Mode Label) :
    linearPart H δ p=2*pairing δ p-H*squareMass p := by
  simp only [linearPart,pairing,squareMass,Finset.sum_sub_distrib,mul_assoc,← Finset.mul_sum]

theorem mixed_linear_identity (H a : ℝ) (s : Mode) (i j : Label)
    (δ p : Population Mode Label) :
    linearPart H (mixedPopulation a s i j δ) p=
      linearPart H δ (mixedPopulation a s i j p)-H*a*(1-a)*dispersion s i j p := by
  rw [linear_part_expression,linear_part_expression,mixed_pairing,mixed_square_mass]
  ring

/-- Exact push-forward of the cell weights under the same involution. -/
theorem swapped_weight_test (s : Mode) (i j : Label)
    (B : Layer × (Mode → Label) → ℝ) (f : Layer × (Mode → Label) → ℝ) :
    (∑ z, swapWeights s i j B z*f z)=∑ z, B z*f (cellSwap s i j z) := by
  have h := Equiv.sum_comp (cellSwap s i j)
    (fun z => B z*f (cellSwap s i j z))
  simpa only [cell_swap_involutive,swapWeights] using h

theorem mixed_weight_test (a : ℝ) (s : Mode) (i j : Label)
    (B : Layer × (Mode → Label) → ℝ) (f : Layer × (Mode → Label) → ℝ) :
    (∑ z, mixedWeights a s i j B z*f z)=
      (1-a)*(∑ z, B z*f z)+a*(∑ z, B z*f (cellSwap s i j z)) := by
  simp only [mixedWeights,mixWeights,add_mul,mul_assoc,Finset.sum_add_distrib,
    ← Finset.mul_sum,swapped_weight_test]

theorem swapped_edge_sum (s : Mode) (i j : Label) (p : Population Mode Label)
    (z : Layer × (Mode → Label)) :
    (∑ t, p t ((cellSwap s i j z).2 t))=
      (∑ t, p t (z.2 t))+p s (Equiv.swap i j (z.2 s))-p s (z.2 s) := by
  change (∑ t, p t (coordinateSwap s i j t (z.2 t)))=_
  have he (t : Mode) : p t (coordinateSwap s i j t (z.2 t))=
      p t (z.2 t)+(if t=s then p s (Equiv.swap i j (z.2 s))-p s (z.2 s) else 0) := by
    by_cases ht : t=s
    · subst t; simp [coordinateSwap]
    · simp [coordinateSwap,ht]
  simp only [he,Finset.sum_add_distrib]
  simp only [Finset.sum_ite_eq',Finset.mem_univ,ite_true]
  ring

omit [Fintype Label] [Fintype Layer] in
theorem mixed_edge_sum (a : ℝ) (s : Mode) (i j : Label) (p : Population Mode Label)
    (z : Layer × (Mode → Label)) :
    (∑ t, mixedPopulation a s i j p t (z.2 t))=
      (1-a)*(∑ t, p t (z.2 t))+a*(∑ t, p t ((cellSwap s i j z).2 t)) := by
  simp only [mixedPopulation,mixPopulation,swapPopulation,Finset.sum_add_distrib,
    ← Finset.mul_sum]
  rfl

/-- Only one mode is randomized, so the cell-square correction is the
variance of that single coordinate, with no factor depending on card Mode. -/
theorem mixed_quadratic_identity (a : ℝ) (s : Mode) (i j : Label)
    (B : Layer × (Mode → Label) → ℝ) (p : Population Mode Label) :
    (∑ z, mixedWeights a s i j B z*(∑ t, p t (z.2 t))^2)=
      (∑ z, B z*(∑ t, mixedPopulation a s i j p t (z.2 t))^2)+
        a*(1-a)*(∑ z, B z*(p s (z.2 s)-p s (Equiv.swap i j (z.2 s)))^2) := by
  rw [mixed_weight_test]
  simp only [Finset.mul_sum,← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro z _
  rw [mixed_edge_sum,swapped_edge_sum]
  ring

end DegreeSix.GeneralPopulation.Labeled.Mixing

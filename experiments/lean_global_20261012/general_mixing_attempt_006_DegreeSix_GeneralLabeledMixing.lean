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

omit [Fintype Label] [Fintype Layer] in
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

/-- A test against one coordinate is determined by the separately fixed
layer margins. No sign or connectivity assumption enters this identity. -/
omit [DecidableEq Label] in
theorem total_margin_test (B : Layer × (Mode → Label) → ℝ) (s : Mode) (f : Label → ℝ) :
    (∑ z, B z*f (z.2 s))=∑ k, (∑ l, labeledMargin B l s k)*f k := by
  classical
  symm
  calc
    _=∑ l, ∑ k, labeledMargin B l s k*f k := by
      simp only [Finset.sum_mul]
      rw [Finset.sum_comm]
    _=∑ l, ∑ z : Layer × (Mode → Label), if z.1=l then B z*f (z.2 s) else 0 := by
      apply Finset.sum_congr rfl
      intro l _
      exact margin_test Prod.snd Prod.fst B l s f
    _=_ := by rw [Finset.sum_comm]; simp

/-- Exact objective identity for a single-mode bistochastic label mixture.
Only the total margins of that mode are assumed equal to one. H is any
real coefficient; PB specializes it to card Mode. -/
theorem mixed_objective_identity (H a : ℝ) (s : Mode) (i j : Label)
    (B : Layer × (Mode → Label) → ℝ) (δ p : Population Mode Label)
    (hm : ∀ k, (∑ l, labeledMargin B l s k)=1) :
    labeledObjective H (mixedPopulation a s i j δ) (mixedWeights a s i j B) p=
      labeledObjective H δ B (mixedPopulation a s i j p)-
        (H-1)*a*(1-a)*dispersion s i j p := by
  have hv : (∑ z, B z*(p s (z.2 s)-p s (Equiv.swap i j (z.2 s)))^2)=
      dispersion s i j p := by
    rw [total_margin_test B s (fun k => (p s k-p s (Equiv.swap i j k))^2)]
    simp only [hm,one_mul,dispersion_single_mode]
  change linearPart H (mixedPopulation a s i j δ) p+_=
    linearPart H δ (mixedPopulation a s i j p)+_-
      (H-1)*a*(1-a)*dispersion s i j p
  rw [mixed_linear_identity,mixed_quadratic_identity,hv]
  ring

theorem mixed_objective_le {H a : ℝ} (hH : 1≤H) (ha : 0≤a) (ha' : a≤1)
    (s : Mode) (i j : Label) (B : Layer × (Mode → Label) → ℝ)
    (δ p : Population Mode Label) (hm : ∀ k, (∑ l, labeledMargin B l s k)=1) :
    labeledObjective H (mixedPopulation a s i j δ) (mixedWeights a s i j B) p≤
      labeledObjective H δ B (mixedPopulation a s i j p) := by
  rw [mixed_objective_identity H a s i j B δ p hm]
  exact sub_le_self _ (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.mpr hH) ha)
    (sub_nonneg.mpr ha')) (dispersion_nonnegative s i j p))

/-- Contraction of the actual unrestricted supremum, including +infinity.
It does not assume a finite energy or an optimizing potential. -/
theorem mixed_energy_le {H a : ℝ} (hH : 1≤H) (ha : 0≤a) (ha' : a≤1)
    (s : Mode) (i j : Label) (B : Layer × (Mode → Label) → ℝ)
    (δ : Population Mode Label) (hm : ∀ k, (∑ l, labeledMargin B l s k)=1) :
    labeledEnergy H (mixedPopulation a s i j δ) (mixedWeights a s i j B)≤
      labeledEnergy H δ B := by
  apply iSup_le
  intro p
  exact le_trans (EReal.coe_le_coe_iff.mpr (mixed_objective_le hH ha ha' s i j B δ p hm))
    (le_iSup_of_le (mixedPopulation a s i j p) le_rfl)

/-- PB's coefficient is exactly the number of modes, not a dimension bound. -/
theorem mixed_energy_le_card_mode (hT : 2≤Fintype.card Mode) {a : ℝ}
    (ha : 0≤a) (ha' : a≤1) (s : Mode) (i j : Label)
    (B : Layer × (Mode → Label) → ℝ) (δ : Population Mode Label)
    (hm : ∀ k, (∑ l, labeledMargin B l s k)=1) :
    labeledEnergy (Fintype.card Mode : ℝ) (mixedPopulation a s i j δ)
      (mixedWeights a s i j B)≤labeledEnergy (Fintype.card Mode : ℝ) δ B := by
  apply mixed_energy_le (by exact_mod_cast (show 1≤Fintype.card Mode by omega)) ha ha'
    s i j B δ hm

/-- Exact transport of every individual layer margin. -/
theorem swapped_margin (s : Mode) (i j : Label) (B : Layer × (Mode → Label) → ℝ)
    (l : Layer) (t : Mode) (k : Label) :
    labeledMargin (swapWeights s i j B) l t k=
      labeledMargin B l t (coordinateSwap s i j t k) := by
  classical
  let F : Layer × (Mode → Label) → ℝ := fun z =>
    if z.1=l ∧ z.2 t=coordinateSwap s i j t k then B z else 0
  calc
    _=∑ z, F (cellSwap s i j z) := by
      unfold labeledMargin margin swapWeights
      apply Finset.sum_congr rfl
      intro z _
      dsimp only [F,cellSwap,Equiv.coe_fn_mk]
      by_cases hz : z.1=l ∧ z.2 t=k
      · have hz' : z.1=l ∧ coordinateSwap s i j t (z.2 t)=coordinateSwap s i j t k :=
          ⟨hz.1,congrArg (coordinateSwap s i j t) hz.2⟩
        simp only [hz,hz',ite_true]
      · have hz' : ¬(z.1=l ∧ coordinateSwap s i j t (z.2 t)=coordinateSwap s i j t k) := by
          intro h
          exact hz ⟨h.1,(coordinateSwap s i j t).injective h.2⟩
        simp only [hz,hz',ite_false]
    _=∑ z, F z := Equiv.sum_comp (cellSwap s i j) F
    _=_ := by
      unfold labeledMargin margin
      apply Finset.sum_congr rfl
      intro z _
      dsimp only [F]
      split_ifs <;> rfl

theorem mixed_margin (a : ℝ) (s : Mode) (i j : Label)
    (B : Layer × (Mode → Label) → ℝ) (l : Layer) (t : Mode) (k : Label) :
    labeledMargin (mixedWeights a s i j B) l t k=
      (1-a)*labeledMargin B l t k+a*labeledMargin B l t (coordinateSwap s i j t k) := by
  change margin Prod.snd Prod.fst (mixWeights a B (swapWeights s i j B)) l t k=_
  rw [margin_mix]
  change (1-a)*labeledMargin B l t k+a*labeledMargin (swapWeights s i j B) l t k=_
  rw [swapped_margin]

variable {Category : Type*} [Fintype Category] [DecidableEq Category] [DecidableEq Layer]

omit [Fintype Mode] [Fintype Label] [Fintype Layer] [Fintype Category]
  [DecidableEq Category] [DecidableEq Layer] in
theorem swap_preserves_categories (g : Mode → Label → Category) (s : Mode) (i j : Label)
    (hg : g s i=g s j) (t : Mode) (k : Label) :
    g t (coordinateSwap s i j t k)=g t k := by
  by_cases ht : t=s
  · subst t
    simp only [coordinateSwap,ite_true]
    by_cases hi : k=i
    · subst k
      rw [Equiv.swap_apply_left,hg]
    by_cases hj : k=j
    · subst k
      rw [Equiv.swap_apply_right,hg]
    · rw [Equiv.swap_apply_of_ne_of_ne hi hj]
  · simp [coordinateSwap,ht]

omit [Fintype Mode] [Fintype Label] [Fintype Layer] [Fintype Category]
  [DecidableEq Category] [DecidableEq Layer] in
theorem swap_preserves_category_map (g : Mode → Label → Category) (s : Mode) (i j : Label)
    (hg : g s i=g s j) (z : Layer × (Mode → Label)) :
    categoryMap g (cellSwap s i j z)=categoryMap g z := by
  apply Prod.ext
  · rfl
  · funext t
    exact swap_preserves_categories g s i j hg t (z.2 t)

/-- A within-block exchange preserves the allowed categorical support and
all individual layer slopes, not just the total unit margins. -/
omit [Fintype Category] [DecidableEq Category] [DecidableEq Layer] in
theorem swapped_feasible {u : Layer → Category → ℝ}
    {allowed : Layer × (Mode → Category) → Prop} {g : Mode → Label → Category}
    {B : Layer × (Mode → Label) → ℝ} (hB : LabeledFeasible u allowed g B)
    (s : Mode) (i j : Label) (hg : g s i=g s j) :
    LabeledFeasible u allowed g (swapWeights s i j B) := by
  refine ⟨fun z => hB.1 _,?_,?_⟩
  · intro z hz
    exact hB.2.1 _ (by simpa only [swap_preserves_category_map g s i j hg] using hz)
  · intro l t k
    rw [swapped_margin,hB.2.2,swap_preserves_categories g s i j hg]

/-- The concrete mixed coupling remains feasible even when some layers,
categories or occupied blocks have zero mass. -/
omit [Fintype Category] [DecidableEq Category] [DecidableEq Layer] in
theorem mixed_feasible {u : Layer → Category → ℝ}
    {allowed : Layer × (Mode → Category) → Prop} {g : Mode → Label → Category}
    {B : Layer × (Mode → Label) → ℝ} (hB : LabeledFeasible u allowed g B)
    {a : ℝ} (ha : 0≤a) (ha' : a≤1) (s : Mode) (i j : Label) (hg : g s i=g s j) :
    LabeledFeasible u allowed g (mixedWeights a s i j B) := by
  have hD := swapped_feasible hB s i j hg
  refine ⟨fun z => add_nonneg (mul_nonneg (sub_nonneg.mpr ha') (hB.1 z))
    (mul_nonneg ha (hD.1 z)),?_,?_⟩
  · intro z hz
    simp only [mixedWeights,mixWeights,hB.2.1 z hz,hD.2.1 z hz,mul_zero,add_zero]
  · intro l t k
    rw [mixed_margin,hB.2.2,hB.2.2,swap_preserves_categories g s i j hg]
    ring

/-- Constructed feasible contraction for PB at every finite horizon T≥2.
The charges need not agree inside the exchanged block: they are transported
by the same bistochastic matrix as the cell weights. -/
omit [Fintype Category] [DecidableEq Category] [DecidableEq Layer] in
theorem feasible_mixed_energy_le {u : Layer → Category → ℝ}
    {allowed : Layer × (Mode → Category) → Prop} {g : Mode → Label → Category}
    {B : Layer × (Mode → Label) → ℝ} (hB : LabeledFeasible u allowed g B)
    (hu : ∀ c, (∑ l, u l c)=1) (hT : 2≤Fintype.card Mode)
    {a : ℝ} (ha : 0≤a) (ha' : a≤1) (s : Mode) (i j : Label) (hg : g s i=g s j)
    (δ : Population Mode Label) :
    LabeledFeasible u allowed g (mixedWeights a s i j B) ∧
      labeledEnergy (Fintype.card Mode : ℝ) (mixedPopulation a s i j δ)
        (mixedWeights a s i j B)≤labeledEnergy (Fintype.card Mode : ℝ) δ B := by
  refine ⟨mixed_feasible hB ha ha' s i j hg,?_⟩
  apply mixed_energy_le_card_mode hT ha ha' s i j B δ
  intro k
  simp only [hB.2.2,hu]

omit [Fintype Category] [DecidableEq Category] [DecidableEq Layer] in
/-- Every finite energy bound is transported by an actual feasible mixed
coupling. Charges are mixed along with cells, with no equality assumption
inside the exchanged block. -/
theorem mixed_certificate {u : Layer → Category → ℝ}
    {allowed : Layer × (Mode → Category) → Prop} {g : Mode → Label → Category}
    {H R a : ℝ} {δ : Population Mode Label}
    (hc : ∃ B : Layer × (Mode → Label) → ℝ,
      LabeledFeasible u allowed g B ∧ ∀ p, labeledObjective H δ B p≤R)
    (hu : ∀ c, (∑ l, u l c)=1) (hH : 1≤H) (ha : 0≤a) (ha' : a≤1)
    (s : Mode) (i j : Label) (hg : g s i=g s j) :
    ∃ B : Layer × (Mode → Label) → ℝ,
      LabeledFeasible u allowed g B ∧
        ∀ p, labeledObjective H (mixedPopulation a s i j δ) B p≤R := by
  obtain ⟨B,hB,hR⟩ := hc
  have hm : ∀ k, (∑ l, labeledMargin B l s k)=1 := by
    intro k
    simp only [hB.2.2,hu]
  refine ⟨mixedWeights a s i j B,mixed_feasible hB ha ha' s i j hg,?_⟩
  intro p
  exact (mixed_objective_le hH ha ha' s i j B δ p hm).trans (hR (mixedPopulation a s i j p))

end DegreeSix.GeneralPopulation.Labeled.Mixing

import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! A mixed two-use mode. Each endpoint sees its own independent fair bit.
After coarsening to the primary label versus all other labels, the middle
site knows both bits and has an arbitrary binary stochastic kernel. -/

set_option autoImplicit false

namespace DegreeSix.SwitchedTwoUseMixed

private def four (f : Fin 2 → Fin 2 → ℝ) : ℝ :=
  f 0 0 + f 0 1 + f 1 0 + f 1 1

private theorem four_le {f g : Fin 2 → Fin 2 → ℝ} (h : ∀ i j, f i j ≤ g i j) :
    four f ≤ four g := by
  unfold four
  linarith only [h 0 0, h 0 1, h 1 0, h 1 1]

noncomputable def primaryMass (p q : Fin 2 → ℝ) (w : Fin 2 → Fin 2 → ℝ) : ℝ :=
  four (fun i j => p i * q j * w i j) / 4

noncomputable def secondaryMass (p q : Fin 2 → ℝ) (w : Fin 2 → Fin 2 → ℝ) : ℝ :=
  four (fun i j => (1-p i) * (1-q j) * (1-w i j)) / 4

private theorem scalar_bound {a b t h : ℝ}
    (ht0 : 0 ≤ t) (ht1 : t ≤ 1) (hh0 : 0 ≤ h) (hh1 : h ≤ 1)
    (ha : 4*a ≤ 1+2*t+h*t^2) (hb : 4*b ≤ (1-h)*(1-t)^2) :
    a+b ≤ 73/144 ∨ 96*b ≤ 25*(1-a) := by
  by_cases ht : t ≤ 1/6
  · left
    have ht2 := mul_nonneg (show 0 ≤ 1/6-t by linarith) (show 0 ≤ 1/6+t by linarith)
    have hh := mul_nonpos_of_nonneg_of_nonpos hh0 (show 2*t-1 ≤ 0 by linarith)
    nlinarith only [ha, hb, ht2, hh]
  · right
    have h0 := mul_nonneg (sub_nonneg.mpr hh1)
      (mul_nonneg (show 0 ≤ 6*t-1 by linarith) (show 0 ≤ 21-16*t by linarith))
    have h1 := mul_nonneg hh0
      (mul_nonneg (sub_nonneg.mpr ht1) (show 0 ≤ 3+t by linarith))
    nlinarith only [ha, hb, h0, h1]

/-- Bound for arbitrary endpoint rows and arbitrary middle-site rows. The
primary label has probability at least one half at each endpoint. The variable
`b` may only count true ternary agreements, a subset of binary agreements on
the merged secondary label. -/
theorem mixed_mode_bound (p q : Fin 2 → ℝ) (w : Fin 2 → Fin 2 → ℝ)
    (hp : ∀ i, 0 ≤ p i ∧ p i ≤ 1) (hq : ∀ j, 0 ≤ q j ∧ q j ≤ 1)
    (hw : ∀ i j, 0 ≤ w i j ∧ w i j ≤ 1)
    (hpmaj : 1 ≤ p 0+p 1) (hqmaj : 1 ≤ q 0+q 1)
    (a b : ℝ) (ha : a ≤ primaryMass p q w) (hb : b ≤ secondaryMass p q w) :
    a+b ≤ 73/144 ∨ 96*b ≤ 25*(1-a) := by
  let u := p 0+p 1-1
  let v := q 0+q 1-1
  have hu : 0 ≤ u := sub_nonneg.mpr hpmaj
  have hv : 0 ≤ v := sub_nonneg.mpr hqmaj
  have hu1 : u ≤ 1 := by dsimp [u]; linarith [(hp 0).2, (hp 1).2]
  have hv1 : v ≤ 1 := by dsimp [v]; linarith [(hq 0).2, (hq 1).2]
  have hu_i (i : Fin 2) : u ≤ p i := by
    rcases (show i = 0 ∨ i = 1 by omega) with rfl | rfl <;>
      dsimp [u] <;> linarith [(hp 0).2, (hp 1).2]
  have hv_j (j : Fin 2) : v ≤ q j := by
    rcases (show j = 0 ∨ j = 1 by omega) with rfl | rfl <;>
      dsimp [v] <;> linarith [(hq 0).2, (hq 1).2]
  let gap := (1-u)*(1-v)
  have hg : 0 ≤ gap := mul_nonneg (sub_nonneg.mpr hu1) (sub_nonneg.mpr hv1)
  let miss := four (fun i j => (1-p i)*(1-q j)*(1-w i j))
  have hm0 : 0 ≤ miss := by
    have step := four_le (f := fun _ _ => 0) (g := fun i j => (1-p i)*(1-q j)*(1-w i j))
      (fun i j => mul_nonneg (mul_nonneg (sub_nonneg.mpr (hp i).2) (sub_nonneg.mpr (hq j).2))
        (sub_nonneg.mpr (hw i j).2))
    simpa [miss, four] using step
  have hmg : miss ≤ gap := by
    have step := four_le (f := fun i j => (1-p i)*(1-q j)*(1-w i j))
      (g := fun i j => (1-p i)*(1-q j)) (fun i j =>
        mul_le_of_le_one_right (mul_nonneg (sub_nonneg.mpr (hp i).2) (sub_nonneg.mpr (hq j).2))
          (by linarith [(hw i j).1]))
    change four _ ≤ _
    rw [show gap = four (fun i j => (1-p i)*(1-q j)) by dsimp [gap,u,v,four]; ring]
    exact step
  have hsum : 4*a ≤ (1+u)*(1+v) := by
    have step := four_le (fun i j => mul_le_of_le_one_right
      (mul_nonneg (hp i).1 (hq j).1) (hw i j).2)
    dsimp [primaryMass] at ha
    rw [show (1+u)*(1+v) = four (fun i j => p i*q j) by dsimp [u,v,four]; ring]
    linarith only [ha,step]
  have hb4 : 4*b ≤ miss := by change b ≤ miss/4 at hb; linarith only [hb]
  by_cases hz : gap = 0
  · right
    have hprod := mul_le_mul
      (show 1+u ≤ 2 by linarith) (show 1+v ≤ 2 by linarith)
      (show 0 ≤ 1+v by linarith) (by norm_num)
    linarith only [hb4,hmg,hz,hsum,hprod]
  have hgpos := lt_of_le_of_ne hg (Ne.symm hz)
  let h := 1-miss/gap
  have hh0 : 0 ≤ h := sub_nonneg.mpr ((div_le_one hgpos).mpr hmg)
  have hh1 : h ≤ 1 := by dsimp [h]; linarith [div_nonneg hm0 hg]
  have hmiss : miss = (1-h)*gap := by dsimp [h]; field_simp; ring
  have transfer (i j : Fin 2) :
      u*v*((1-p i)*(1-q j))*(1-w i j) ≤ gap*(p i*q j)*(1-w i j) := by
    apply mul_le_mul_of_nonneg_right _ (sub_nonneg.mpr (hw i j).2)
    calc
      u*v*((1-p i)*(1-q j)) = (u*(1-p i))*(v*(1-q j)) := by ring
      _ ≤ ((1-u)*p i)*((1-v)*q j) := mul_le_mul
        (by nlinarith only [hu_i i]) (by nlinarith only [hv_j j])
        (mul_nonneg hv (sub_nonneg.mpr (hq j).2))
        (mul_nonneg (sub_nonneg.mpr hu1) (hp i).1)
      _ = gap*(p i*q j) := by dsimp [gap]; ring
  have mass_conservation : u*v*miss ≤ gap*((1+u)*(1+v)-4*primaryMass p q w) := by
    calc
      _ = four (fun i j => u*v*((1-p i)*(1-q j))*(1-w i j)) := by dsimp [miss,four]; ring
      _ ≤ four (fun i j => gap*(p i*q j)*(1-w i j)) := four_le transfer
      _ = _ := by dsimp [primaryMass,u,v,four]; ring
  have hprimary : 4*a ≤ 1+u+v+h*u*v := by
    apply (mul_le_mul_iff_of_pos_left hgpos).mp
    have ha' := mul_le_mul_of_nonneg_left ha hg
    rw [hmiss] at mass_conservation
    nlinarith only [ha',mass_conservation]
  let t := (u+v)/2
  apply scalar_bound (t := t) (h := h) (by dsimp [t]; linarith)
    (by dsimp [t]; linarith) hh0 hh1
  · dsimp [t]
    nlinarith only [hprimary,mul_nonneg hh0 (sq_nonneg (u-v))]
  · rw [hmiss] at hb4
    change 4*b ≤ (1-h)*((1-u)*(1-v)) at hb4
    dsimp [t]
    nlinarith only [hb4,mul_nonneg (sub_nonneg.mpr hh1) (sq_nonneg (u-v))]

end DegreeSix.SwitchedTwoUseMixed

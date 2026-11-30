import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The repeated modes LL and RR have four equiprobable states at the active
pair and one state at the isolated site. Concentrating a column of four
probabilities gives a sharp bound at primary diagonal mass one third. -/

namespace DegreeSix.SwitchedTwoUseSame

private theorem merge_pair {x y : ℝ} (hx : x ∈ Set.Icc 0 1) (hy : y ∈ Set.Icc 0 1) :
    ∃ k : ℕ, k ≤ 1 ∧ ∃ t ∈ Set.Icc (0 : ℝ) 1,
      x^2 + y^2 = (k : ℝ) + t^2 ∧ (k : ℝ) + t ≤ x + y := by
  rcases hx with ⟨hx0, hx1⟩
  rcases hy with ⟨hy0, hy1⟩
  by_cases h : x^2 + y^2 ≤ 1
  · let t := Real.sqrt (x^2 + y^2)
    have ht : t^2 = x^2 + y^2 := Real.sq_sqrt (by positivity)
    have ht0 : 0 ≤ t := Real.sqrt_nonneg _
    have ht1 : t ≤ 1 := by nlinarith [sq_nonneg (t-1)]
    have hsum : t ≤ x + y := by
      by_contra! hh
      nlinarith [mul_pos (sub_pos.mpr hh) (show 0 < t + (x + y) by linarith),
        mul_nonneg hx0 hy0]
    exact ⟨0, by decide, t, ⟨ht0,ht1⟩, by simp [ht], by simpa using hsum⟩
  · let t := Real.sqrt (x^2 + y^2 - 1)
    have ht : t^2 = x^2 + y^2 - 1 := Real.sq_sqrt (by linarith)
    have ht0 : 0 ≤ t := Real.sqrt_nonneg _
    have hx2 := mul_nonneg hx0 (sub_nonneg.mpr hx1)
    have hy2 := mul_nonneg hy0 (sub_nonneg.mpr hy1)
    have ht1 : t ≤ 1 := by nlinarith [sq_nonneg (t-1)]
    have hxy : 1 ≤ x+y := by nlinarith
    have hsum : t ≤ x+y-1 := by
      by_contra! hh
      nlinarith [mul_pos (sub_pos.mpr hh) (show 0 < t + (x+y-1) by linarith),
        mul_nonneg (sub_nonneg.mpr hx1) (sub_nonneg.mpr hy1)]
    exact ⟨1, by decide, t, ⟨ht0,ht1⟩, by norm_num; linarith, by norm_num; linarith⟩

/-- The concentrated profile has k ones and at most one fractional entry.
It preserves the primary squared sum and increases the complement squared sum. -/
theorem four_state_envelope {x y z w : ℝ} (hx : x ∈ Set.Icc 0 1)
    (hy : y ∈ Set.Icc 0 1) (hz : z ∈ Set.Icc 0 1) (hw : w ∈ Set.Icc 0 1) :
    ∃ k : ℕ, k ≤ 3 ∧ ∃ t ∈ Set.Icc (0 : ℝ) 1,
      x^2 + y^2 + z^2 + w^2 = (k : ℝ) + t^2 ∧
      (1-x)^2+(1-y)^2+(1-z)^2+(1-w)^2 ≤ 4-(k : ℝ)-2*t+t^2 := by
  obtain ⟨i, hi, u, hu, hi2, hi1⟩ := merge_pair hx hy
  obtain ⟨j, hj, v, hv, hj2, hj1⟩ := merge_pair hu hz
  obtain ⟨l, hl, t, ht, hl2, hl1⟩ := merge_pair hv hw
  refine ⟨i+j+l, by omega, t, ht, ?_, ?_⟩
  · push_cast
    linarith
  · push_cast
    nlinarith

private theorem profile_polynomial {k : ℕ} (hk : k ≤ 3) {t : ℝ}
    (ht : t ∈ Set.Icc 0 1) (hs : (4 : ℝ) / 3 ≤ k+t^2) :
    (4-(k : ℝ)-2*t+t^2)*(3*((k : ℝ)+t^2)-4) ≤ 2*((k : ℝ)+t^2) := by
  rcases ht with ⟨ht0,ht1⟩
  have hq : 0 ≤ t^2-t+1 := by nlinarith [sq_nonneg (t-1/2)]
  have hcases : k = 0 ∨ k = 1 ∨ k = 2 ∨ k = 3 := by omega
  rcases hcases with rfl | rfl | rfl | rfl
  · norm_num at hs
    nlinarith [mul_nonneg ht0 (sub_nonneg.mpr ht1)]
  · norm_num
    nlinarith [mul_nonneg (sub_nonneg.mpr ht1)
      (show 0 ≤ 5+3*t*(t^2-t+1) by nlinarith [mul_nonneg ht0 hq])]
  · norm_num
    nlinarith [mul_nonneg ht0 (show 0 ≤ 1+3*(1-t)*(1-t+t^2) by
      nlinarith [mul_nonneg (sub_nonneg.mpr ht1) hq])]
  · norm_num
    nlinarith [mul_nonneg ht0 (show 0 ≤ 10-6*t by linarith),
      mul_nonneg (show 0 ≤ t^3 by positivity) (show 0 ≤ 2-t by linarith)]

/-- At primary diagonal mass at least 1/3, the pooled other label has mass
at most 1/6. A and B are the upper agreement frequencies at the active pair.
The site isolated throughout both uses chooses the primary with probability c. -/
theorem same_at_threshold {x y z w A B c a b : ℝ}
    (hx : x ∈ Set.Icc 0 1) (hy : y ∈ Set.Icc 0 1)
    (hz : z ∈ Set.Icc 0 1) (hw : w ∈ Set.Icc 0 1)
    (hA : 4*A = x^2+y^2+z^2+w^2)
    (hB : 4*B ≤ (1-x)^2+(1-y)^2+(1-z)^2+(1-w)^2)
    (hc : c ∈ Set.Icc 0 1) (ha : a ≤ c*A) (hb : b ≤ (1-c)*B)
    (hcap : (1 : ℝ)/3 ≤ a) : b ≤ 1/6 := by
  obtain ⟨k,hk,t,ht,hk2,hk1⟩ := four_state_envelope hx hy hz hw
  have hAn : 0 ≤ A := by nlinarith [sq_nonneg x, sq_nonneg y, sq_nonneg z, sq_nonneg w]
  have hAc : c*A ≤ A := by nlinarith [mul_nonneg (sub_nonneg.mpr hc.2) hAn]
  have hAp : 0 < A := by linarith
  have hpoly := profile_polynomial hk ht (show (4:ℝ)/3 ≤ (k:ℝ)+t^2 by linarith)
  let v := 4-(k:ℝ)-2*t+t^2
  have hv : 0 ≤ v := by
    dsimp [v]
    nlinarith [sq_nonneg (1-x),sq_nonneg (1-y),sq_nonneg (1-z),sq_nonneg (1-w)]
  have hbv : 4*b ≤ (1-c)*v := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hc.2) (show 0 ≤ v-4*B by dsimp [v]; linarith)]
  have hm := mul_le_mul_of_nonneg_right (show (1:ℝ)/3 ≤ c*A by linarith) hv
  have hvp : v*(12*A-4) ≤ 8*A := calc
    _ = v*(3*((k:ℝ)+t^2)-4) := by congr 1; linarith
    _ ≤ 2*((k:ℝ)+t^2) := hpoly
    _ = 8*A := by linarith
  by_contra! hwrong
  nlinarith [mul_nonneg (sub_nonneg.mpr hbv) hAn,
    mul_pos hAp (sub_pos.mpr hwrong)]

/-- When the isolated site chooses the primary with probability at least half,
either agreement is at most half or the secondary mass satisfies the stronger
linear bound a + 4b ≤ 1. -/
theorem same_mode_dichotomy {x y z w A B c a b : ℝ}
    (hx : x ∈ Set.Icc 0 1) (hy : y ∈ Set.Icc 0 1)
    (hz : z ∈ Set.Icc 0 1) (hw : w ∈ Set.Icc 0 1)
    (hA : 4*A = x^2+y^2+z^2+w^2)
    (hB : 4*B ≤ (1-x)^2+(1-y)^2+(1-z)^2+(1-w)^2)
    (hc : c ∈ Set.Icc (1/2) 1) (ha : a ≤ c*A) (hb : b ≤ (1-c)*B) :
    a+b ≤ 1/2 ∨ a+4*b ≤ 1 := by
  have hquad {u : ℝ} (hu : u ∈ Set.Icc 0 1) : u^2 ≤ u := by
    nlinarith [mul_nonneg hu.1 (sub_nonneg.mpr hu.2)]
  have hAB : A+B ≤ 1 := by nlinarith [hquad hx,hquad hy,hquad hz,hquad hw]
  have hA1 : A ≤ 1 := by linarith [hquad hx,hquad hy,hquad hz,hquad hw,hx.2,hy.2,hz.2,hw.2]
  by_cases hscore : a+b ≤ 1/2
  · exact Or.inl hscore
  right
  have hBA : B < A := by
    by_contra! h
    have hprod := mul_nonneg (sub_nonneg.mpr hc.1) (sub_nonneg.mpr h)
    nlinarith
  have hhalf : 1/2 < A := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hc.2) (sub_nonneg.mpr hBA.le)]
  let c₀ := 1/(3*A)
  have hAp : 0 < A := by linarith
  have hc₀A : c₀ * A = 1/3 := by dsimp [c₀]; field_simp
  have hc₀ : c₀ ∈ Set.Icc (0:ℝ) 1 := by
    unfold c₀
    constructor
    · positivity
    · apply (div_le_one (by positivity)).mpr
      linarith
  have h0 := same_at_threshold hx hy hz hw hA hB hc₀
    (a := c₀*A) (b := (1-c₀)*B) le_rfl le_rfl hc₀A.ge
  have hcc₀ : c₀ ≤ c := by
    by_contra! hlt
    nlinarith [mul_pos (sub_pos.mpr hlt) (sub_pos.mpr hBA)]
  by_cases hslope : 4*B ≤ A
  · nlinarith [mul_nonneg (sub_nonneg.mpr hc.2) (sub_nonneg.mpr hslope)]
  · nlinarith [mul_nonneg (sub_nonneg.mpr hcc₀) (sub_nonneg.mpr (le_of_not_ge hslope))]

/-- Probability that both active sites output the primary, averaged over the
four shared bit pairs. -/
noncomputable def agreement (p q : Fin 4 → ℝ) : ℝ :=
  (p 0*q 0 + p 1*q 1 + p 2*q 2 + p 3*q 3)/4

/-- Directly on the physical local kernels, agreement above 73/144 yields the
affine constraint needed when two switch modes have the same primary label. -/
theorem same_mode_affine (p q : Fin 4 → ℝ)
    (hp : ∀ i, p i ∈ Set.Icc 0 1) (hq : ∀ i, q i ∈ Set.Icc 0 1)
    {c : ℝ} (hc : c ∈ Set.Icc (1/2) 1) :
    let a := c * agreement p q
    let b := (1-c) * agreement (fun i => 1-p i) (fun i => 1-q i)
    73/144 < a+b → 96*b ≤ 25*(1-a) := by
  dsimp only
  let m := fun i : Fin 4 => (p i+q i)/2
  have hm (i : Fin 4) : m i ∈ Set.Icc (0:ℝ) 1 := by
    constructor <;> dsimp [m] <;> linarith [(hp i).1,(hq i).1,(hp i).2,(hq i).2]
  let A := ((m 0)^2+(m 1)^2+(m 2)^2+(m 3)^2)/4
  let B := ((1-m 0)^2+(1-m 1)^2+(1-m 2)^2+(1-m 3)^2)/4
  have hA : agreement p q ≤ A := by
    dsimp [agreement,A,m]
    nlinarith [sq_nonneg (p 0-q 0),sq_nonneg (p 1-q 1),
      sq_nonneg (p 2-q 2),sq_nonneg (p 3-q 3)]
  have hB : agreement (fun i => 1-p i) (fun i => 1-q i) ≤ B := by
    dsimp [agreement,B,m]
    nlinarith [sq_nonneg (p 0-q 0),sq_nonneg (p 1-q 1),
      sq_nonneg (p 2-q 2),sq_nonneg (p 3-q 3)]
  have hnonneg : 0 ≤ (1-c)*agreement (fun i => 1-p i) (fun i => 1-q i) := by
    apply mul_nonneg (sub_nonneg.mpr hc.2)
    have hterm (i : Fin 4) := mul_nonneg (sub_nonneg.mpr (hp i).2) (sub_nonneg.mpr (hq i).2)
    dsimp [agreement]
    linarith [hterm 0,hterm 1,hterm 2,hterm 3]
  have hx := same_mode_dichotomy (hm 0) (hm 1) (hm 2) (hm 3)
    (show 4*A = _ by dsimp [A]; ring) (show 4*B ≤ _ by dsimp [B]; linarith)
    hc (mul_le_mul_of_nonneg_left hA (by linarith [hc.1]))
    (mul_le_mul_of_nonneg_left hB (sub_nonneg.mpr hc.2))
  intro hscore
  rcases hx with h | h <;> linarith

end DegreeSix.SwitchedTwoUseSame

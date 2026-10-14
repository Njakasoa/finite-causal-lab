import Mathlib.Data.EReal.Basic
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FinCases

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxRecDepth 4096

namespace DegreeSix.Coupling
open scoped BigOperators

abbrev Labels := Fin 16
abbrev Potential := Fin 3 → Labels → ℝ
abbrev Weights := Fin 2 → Labels → Labels → Labels → ℝ

def total (f : Fin 2 → Labels → Labels → Labels → ℝ) : ℝ :=
  ∑ l, ∑ i, ∑ j, ∑ k, f l i j k

def dot (p q : Potential) : ℝ := ∑ t, ∑ i, p t i * q t i

def centered (p : Potential) : Prop := ∀ t, ∑ i, p t i = 0

def margin (B : Weights) (l : Fin 2) (t : Fin 3) (i : Labels) : ℝ :=
  ![∑ j, ∑ k, B l i j k, ∑ j, ∑ k, B l j i k, ∑ j, ∑ k, B l j k i] t

def laplace (B : Weights) (p : Potential) : Potential := fun t i =>
  ∑ l, ![∑ j, ∑ k, B l i j k * (2*p 0 i-p 1 j-p 2 k),
          ∑ j, ∑ k, B l j i k * (2*p 1 i-p 0 j-p 2 k),
          ∑ j, ∑ k, B l j k i * (2*p 2 i-p 0 j-p 1 k)] t

def bilinear (B : Weights) (p q : Potential) : ℝ := total fun l i j k =>
  B l i j k * ((p 0 i-p 1 j)*(q 0 i-q 1 j) +
    (p 0 i-p 2 k)*(q 0 i-q 2 k) + (p 1 j-p 2 k)*(q 1 j-q 2 k))

def quadratic (B : Weights) (p : Potential) : ℝ := bilinear B p p

def cellCost (p : Potential) (i j k : Labels) : ℝ := (p 0 i+p 1 j+p 2 k)^2

def cost (B : Weights) (p : Potential) : ℝ := total fun l i j k => B l i j k * cellCost p i j k

def objective (B : Weights) (δ p : Potential) : ℝ := 2*dot δ p-quadratic B p

/-- Extended value: unbounded objectives really give +infinity, also on singular faces. -/
def energy (B : Weights) (δ : Potential) : EReal :=
  ⨆ p : {p : Potential // centered p}, (objective B δ p.val : EReal)

theorem total_add (f g : Weights) : total (fun l i j k => f l i j k+g l i j k) = total f+total g := by
  simp [total, Finset.sum_add_distrib]

theorem total_sub (f g : Weights) : total (fun l i j k => f l i j k-g l i j k) = total f-total g := by
  simp [total, Finset.sum_sub_distrib]

theorem total_smul (a : ℝ) (f : Weights) : total (fun l i j k => a*f l i j k) = a*total f := by
  simp only [total, Finset.mul_sum]

theorem first_moment (B : Weights) (g : Fin 2 → Labels → ℝ) :
    total (fun l i j k => B l i j k*g l i) = ∑ l, ∑ i, margin B l 0 i*g l i := by
  simp [total, margin, Finset.sum_mul]

theorem second_moment (B : Weights) (g : Fin 2 → Labels → ℝ) :
    total (fun l i j k => B l i j k*g l j) = ∑ l, ∑ j, margin B l 1 j*g l j := by
  simp only [total, margin, Matrix.cons_val_one, Matrix.cons_val_zero, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro l _
  rw [Finset.sum_comm]

theorem third_moment (B : Weights) (g : Fin 2 → Labels → ℝ) :
    total (fun l i j k => B l i j k*g l k) = ∑ l, ∑ k, margin B l 2 k*g l k := by
  change total (fun l i j k => B l i j k*g l k) = ∑ l, ∑ k, (∑ i, ∑ j, B l i j k)*g l k
  simp only [total, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro l _
  calc
    _ = ∑ i, ∑ k, ∑ j, B l i j k*g l k := by
      apply Finset.sum_congr rfl
      intro i _
      rw [Finset.sum_comm]
    _ = _ := Finset.sum_comm

theorem bilinear_laplace (B : Weights) (p q : Potential) : bilinear B p q = dot (laplace B p) q := by
  have h : bilinear B p q =
      total (fun l i j k => B l i j k*(2*p 0 i-p 1 j-p 2 k)*q 0 i) +
      total (fun l i j k => B l i j k*(2*p 1 j-p 0 i-p 2 k)*q 1 j) +
      total (fun l i j k => B l i j k*(2*p 2 k-p 0 i-p 1 j)*q 2 k) := by
    rw [← total_add, ← total_add]
    unfold bilinear
    congr 1
    funext l i j k
    ring
  rw [h, first_moment, second_moment, third_moment]
  change (∑ l, ∑ i, (∑ j, ∑ k, B l i j k*(2*p 0 i-p 1 j-p 2 k))*q 0 i) +
      (∑ l, ∑ j, (∑ i, ∑ k, B l i j k*(2*p 1 j-p 0 i-p 2 k))*q 1 j) +
      (∑ l, ∑ k, (∑ i, ∑ j, B l i j k*(2*p 2 k-p 0 i-p 1 j))*q 2 k) = _
  simp only [dot, Fin.sum_univ_three, laplace]
  change _ = (∑ i, (∑ l, ∑ j, ∑ k, B l i j k*(2*p 0 i-p 1 j-p 2 k))*q 0 i) +
      (∑ j, (∑ l, ∑ i, ∑ k, B l i j k*(2*p 1 j-p 0 i-p 2 k))*q 1 j) +
      (∑ k, (∑ l, ∑ i, ∑ j, B l i j k*(2*p 2 k-p 0 i-p 1 j))*q 2 k)
  simp only [Finset.sum_mul]
  congr 1
  · congr 1 <;> exact Finset.sum_comm
  · exact Finset.sum_comm

theorem quadratic_nonneg {B : Weights} (hB : ∀ l i j k, 0 ≤ B l i j k) (p : Potential) :
    0 ≤ quadratic B p := by
  unfold quadratic bilinear total
  apply Finset.sum_nonneg
  intro l _
  apply Finset.sum_nonneg
  intro i _
  apply Finset.sum_nonneg
  intro j _
  apply Finset.sum_nonneg
  intro k _
  apply mul_nonneg (hB l i j k)
  nlinarith [sq_nonneg (p 0 i-p 1 j), sq_nonneg (p 0 i-p 2 k), sq_nonneg (p 1 j-p 2 k)]

theorem square_completion (B : Weights) (p q : Potential) :
    quadratic B (q-p) = quadratic B q-2*bilinear B p q+quadratic B p := by
  unfold quadratic bilinear
  rw [← total_smul, ← total_sub, ← total_add]
  congr 1
  funext l i j k
  simp only [Pi.sub_apply]
  ring

theorem stationary_value {B : Weights} {δ p : Potential} (h : laplace B p = δ) :
    quadratic B p = dot δ p := by
  rw [quadratic, bilinear_laplace, h]

theorem stationary_upper {B : Weights} {δ p : Potential}
    (hB : ∀ l i j k, 0 ≤ B l i j k) (h : laplace B p = δ) (q : Potential) :
    objective B δ q ≤ dot δ p := by
  have hs := square_completion B p q
  rw [bilinear_laplace, h, stationary_value h] at hs
  have hn := quadratic_nonneg hB (q-p)
  unfold objective
  linarith

theorem stationary_energy {B : Weights} {δ p : Potential}
    (hB : ∀ l i j k, 0 ≤ B l i j k) (h : laplace B p = δ) (hp : centered p) :
    energy B δ = (dot δ p : EReal) := by
  apply le_antisymm
  · apply iSup_le
    intro q
    exact EReal.coe_le_coe_iff.mpr (stationary_upper hB h q.val)
  · have he : objective B δ p = dot δ p := by
      unfold objective
      rw [stationary_value h]
      ring
    rw [← he]
    exact le_iSup_of_le ⟨p,hp⟩ le_rfl

theorem total_nonneg {f : Weights} (h : ∀ l i j k, 0 ≤ f l i j k) : 0 ≤ total f := by
  unfold total
  apply Finset.sum_nonneg; intro l _
  apply Finset.sum_nonneg; intro i _
  apply Finset.sum_nonneg; intro j _
  exact Finset.sum_nonneg (fun k _ => h l i j k)

def priceCost (a : Fin 2 → Potential) (B : Weights) : ℝ :=
  total fun l i j k => B l i j k*(a l 0 i+a l 1 j+a l 2 k)

def slack (a : Fin 2 → Potential) (p : Potential) (l : Fin 2) (i j k : Labels) : ℝ :=
  cellCost p i j k-(a l 0 i+a l 1 j+a l 2 k)

theorem prices_eq {B C : Weights} (h : ∀ l t i, margin B l t i=margin C l t i)
    (a : Fin 2 → Potential) : priceCost a B=priceCost a C := by
  have form : ∀ W : Weights, priceCost a W =
      (∑ l, ∑ i, margin W l 0 i*a l 0 i) +
      (∑ l, ∑ j, margin W l 1 j*a l 1 j) +
      (∑ l, ∑ k, margin W l 2 k*a l 2 k) := by
    intro W
    unfold priceCost
    calc
      _ = total (fun l i j k => W l i j k*a l 0 i) +
          total (fun l i j k => W l i j k*a l 1 j) +
          total (fun l i j k => W l i j k*a l 2 k) := by
        rw [← total_add,← total_add]
        congr 1
        funext l i j k
        ring
      _ = _ := by rw [first_moment,second_moment,third_moment]
  rw [form B,form C]
  simp only [h]

theorem weighted_slack (B : Weights) (a : Fin 2 → Potential) (p : Potential) :
    total (fun l i j k => B l i j k*slack a p l i j k)=cost B p-priceCost a B := by
  unfold slack cost priceCost
  rw [← total_sub]
  congr 1
  funext l i j k
  ring

theorem quadratic_cost {B : Weights}
    (h : ∀ t i, margin B 0 t i+margin B 1 t i=1) (p : Potential) :
    quadratic B p=3*dot p p-cost B p := by
  have hm (t : Fin 3) : (∑ l, ∑ i, margin B l t i*(p t i)^2)=∑ i, (p t i)^2 := by
    rw [Fin.sum_univ_two,← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    rw [← add_mul,h t i,one_mul]
  calc
    _ = total (fun l i j k =>
        3*(B l i j k*(p 0 i)^2+B l i j k*(p 1 j)^2+B l i j k*(p 2 k)^2)-
          B l i j k*cellCost p i j k) := by
      unfold quadratic bilinear cellCost
      congr 1
      funext l i j k
      ring
    _ = 3*(total (fun l i j k => B l i j k*(p 0 i)^2) +
          total (fun l i j k => B l i j k*(p 1 j)^2) +
          total (fun l i j k => B l i j k*(p 2 k)^2))-cost B p := by
      rw [total_sub,total_smul,total_add,total_add]
      rfl
    _ = 3*dot p p-cost B p := by
      rw [first_moment,second_moment,third_moment,hm 0,hm 1,hm 2]
      simp only [dot,Fin.sum_univ_three,pow_two]

theorem dual_quadratic_comparison {B C : Weights} (p : Potential) (a : Fin 2 → Potential)
    (hB : ∀ t i, margin B 0 t i+margin B 1 t i=1)
    (hC : ∀ t i, margin C 0 t i+margin C 1 t i=1)
    (hM : ∀ l t i, margin B l t i=margin C l t i)
    (hS : ∀ l i j k, 0 ≤ B l i j k*slack a p l i j k)
    (hZ : ∀ l i j k, C l i j k*slack a p l i j k=0) :
    quadratic B p ≤ quadratic C p := by
  have hn := total_nonneg hS
  rw [weighted_slack] at hn
  have hz : total (fun l i j k => C l i j k*slack a p l i j k)=0 := by
    simp only [hZ,total,Finset.sum_const_zero]
  rw [weighted_slack] at hz
  have hp := prices_eq hM a
  rw [quadratic_cost hB,quadratic_cost hC]
  linarith

end DegreeSix.Coupling

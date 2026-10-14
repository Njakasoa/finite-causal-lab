import DegreeSix.RationalCouplingData
import DegreeSix.PopulationDenominators
import DegreeSix.TensorPlanBridge

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

/-- Actual natural counts in each of the two labeled layers. -/
def NaturalLayers := Fin 2 → Labels → Labels → Labels → ℕ

def castLayers (H : NaturalLayers) : Weights := fun l i j k => (H l i j k : ℝ)

theorem cast_layers_nonneg (H : NaturalLayers) (l : Fin 2) (i j k : Labels) :
    0 ≤ castLayers H l i j k := Nat.cast_nonneg _

/-- A single positive multiple of 45 clears every cell denominator. The
    rational coupling and the size of its denominators are unrestricted. -/
theorem clear_rational_coupling_denominators (C : Weights) (hr : RationalWeights C)
    (hn : ∀ l i j k, 0 ≤ C l i j k) :
    ∃ m : ℕ, ∃ H : NaturalLayers, 0 < m ∧
      ∀ l i j k, castLayers H l i j k=(45*(m : ℝ))*C l i j k := by
  classical
  choose x hx using hr
  let m : ℕ := ∏ e : Fin 2 × Cell, (x e.1 e.2.1 e.2.2.1 e.2.2.2).den
  have hm : 0 < m := Finset.prod_pos (fun e _ => (x e.1 e.2.1 e.2.2.1 e.2.2.2).den_pos)
  have hH : ∀ l i j k, ∃ h : ℕ, (h : ℝ)=(45*(m : ℝ))*C l i j k := by
    intro l i j k
    have hxn : 0 ≤ x l i j k := by
      have hc : 0 ≤ (x l i j k : ℝ) := by rw [hx]; exact hn l i j k
      exact_mod_cast hc
    have hd : (x l i j k).den ∣ m :=
      Finset.dvd_prod_of_mem (fun e : Fin 2 × Cell => (x e.1 e.2.1 e.2.2.1 e.2.2.2).den)
        (Finset.mem_univ (l,i,j,k))
    have hdm : (x l i j k).den ∣ 45*m := hd.trans (dvd_mul_left m 45)
    simpa only [hx,Nat.cast_mul,Nat.cast_ofNat] using
      Populations.rational_multiple_integral (x l i j k) hxn hdm
  choose H hH using hH
  exact ⟨m,H,hm,hH⟩

/-- Margins of a scalar multiple, in all three independent modes. -/
theorem coupling_margin_scalar (a : ℝ) (B : Weights) (l : Fin 2)
    (r : Fin 3) (i : Labels) :
    Coupling.margin (fun l i j k => a*B l i j k) l r i=a*Coupling.margin B l r i := by
  fin_cases r <;> simp [Coupling.margin,← Finset.mul_sum]

theorem coupling_margin_add (B C : Weights) (l : Fin 2)
    (r : Fin 3) (i : Labels) :
    Coupling.margin (fun l i j k => B l i j k+C l i j k) l r i=
      Coupling.margin B l r i+Coupling.margin C l r i := by
  fin_cases r <;> simp [Coupling.margin,Finset.sum_add_distrib]

theorem cleared_increment_supported {C : Weights} (hC : Feasible C)
    {m : ℕ} {H : NaturalLayers}
    (hH : ∀ l i j k, castLayers H l i j k=(45*(m : ℝ))*C l i j k)
    (l : Fin 2) (i j k : Labels) (hs : ¬allowed l i j k) : H l i j k=0 := by
  have hz : (H l i j k : ℝ)=0 := by rw [← castLayers,hH,hC.2.1 l i j k hs,mul_zero]
  exact_mod_cast hz

theorem cleared_increment_margin {C : Weights} (hC : Feasible C)
    {m : ℕ} {H : NaturalLayers}
    (hH : ∀ l i j k, castLayers H l i j k=(45*(m : ℝ))*C l i j k)
    (l : Fin 2) (r : Fin 3) (i : Labels) :
    Coupling.margin (castLayers H) l r i=(45*(m : ℝ))*target l r i := by
  have he : castLayers H=(fun l i j k => (45*(m : ℝ))*C l i j k) := by
    funext l i j k; exact hH l i j k
  rw [he,coupling_margin_scalar,hC.2.2]

end DegreeSix.Tensor

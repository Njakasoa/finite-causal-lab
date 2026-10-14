import DegreeSix.GlobalPBMain

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Balancing
open scoped BigOperators
open DegreeSix.Partitions DegreeSix.Coupling

def layerMass (A : Weights) (l : Fin 2) : ℝ := ∑ i, ∑ j, ∑ k, A l i j k

theorem physical_category_margin (A : Weights) (l : Fin 2) (t : Fin 3) (i : Labels) :
    Populations.categoryMargin A l t i=margin A l t i := by
  fin_cases t <;> rfl

theorem layer_mode_mass (A : Weights) (l : Fin 2) (t : Fin 3) :
    (∑ i, margin A l t i)=layerMass A l := by
  have hv : ∀ t : Fin 3, (![1,1,1] t : ℝ)=1 := by intro t; fin_cases t <;> rfl
  simpa only [hv,mul_one,physical_category_margin,layerMass] using
    margin_test A l t (fun _ _ => (1 : ℝ))

theorem high_indicator_sum (t : Fin 3) : (∑ i, highIndicator t i)=10 := by
  fin_cases t <;> decide

theorem high_indicator_real_sum (t : Fin 3) : (∑ i, (highIndicator t i : ℝ))=10 := by
  exact_mod_cast high_indicator_sum t

theorem high_indicator_square_sum (t : Fin 3) : (∑ i, (highIndicator t i : ℝ)^2)=10 := by
  have h (i : Labels) : (highIndicator t i : ℝ)^2=(highIndicator t i : ℝ) := by
    unfold highIndicator
    split <;> norm_num
  simp only [h,high_indicator_real_sum]

/-- Central support determines the total high incidence of each layer,
    without positivity or any symmetry assumption. -/
theorem layer_high_mass (A : Weights)
    (hA : ∀ l i j k, ¬allowed l i j k → A l i j k=0) (l : Fin 2) :
    (∑ t, ∑ i, margin A l t i*(highIndicator t i : ℝ))=
      ((l.val : ℝ)+1)*layerMass A l := by
  simp only [← physical_category_margin]
  rw [sum_margin_tests A l (fun t i => (highIndicator t i : ℝ))]
  simp only [layerMass,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  apply Finset.sum_congr rfl
  intro k _
  by_cases ha : allowed l i j k
  · have hn : highIndicator 0 i+highIndicator 1 j+highIndicator 2 k=l.val+1 := by
      change (category 0 i).val/2+(category 1 j).val/2+(category 2 k).val/2=l.val+1 at ha
      change (physicalSide 0 i).val+(physicalSide 1 j).val+(physicalSide 2 k).val=l.val+1 at ha
      simpa only [← physical_side_indicator] using ha
    have hr : (highIndicator 0 i : ℝ)+(highIndicator 1 j : ℝ)+(highIndicator 2 k : ℝ)=
        (l.val : ℝ)+1 := by exact_mod_cast hn
    rw [hr]
    ring
  · rw [hA l i j k ha]
    simp

theorem central_first_layer_mass (q : ℝ) (A : Weights)
    (hA : ∀ l i j k, ¬allowed l i j k → A l i j k=0)
    (htotal : ∀ t i, margin A 0 t i+margin A 1 t i=q+highIndicator t i) :
    layerMass A 0=2*q-10 := by
  have hm : layerMass A 0+layerMass A 1=16*q+10 := by
    rw [← layer_mode_mass A 0 0,← layer_mode_mass A 1 0,← Finset.sum_add_distrib]
    simp only [htotal,Finset.sum_add_distrib,high_indicator_real_sum,
      Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul,Nat.cast_ofNat]
  have ht (t : Fin 3) : (∑ i, (q+(highIndicator t i : ℝ))*(highIndicator t i : ℝ))=
      10*q+10 := by
    calc
      _ = q*(∑ i, (highIndicator t i : ℝ))+(∑ i, (highIndicator t i : ℝ)^2) := by
        simp only [add_mul,pow_two,Finset.sum_add_distrib,Finset.mul_sum]
      _ = _ := by rw [high_indicator_real_sum,high_indicator_square_sum]; ring
  have hh : layerMass A 0+2*layerMass A 1=30*q+30 := by
    calc
      _ = (∑ t, ∑ i, margin A 0 t i*(highIndicator t i : ℝ))+
          (∑ t, ∑ i, margin A 1 t i*(highIndicator t i : ℝ)) := by
        rw [layer_high_mass A hA 0,layer_high_mass A hA 1]
        norm_num
      _ = ∑ t, ∑ i, (margin A 0 t i+margin A 1 t i)*(highIndicator t i : ℝ) := by
        simp only [add_mul,Finset.sum_add_distrib]
      _ = ∑ t : Fin 3, (10*q+10) := by simp only [htotal,ht]
      _ = _ := by rw [Fin.sum_univ_three]; ring
  linarith

end DegreeSix.Balancing

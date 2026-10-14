import DegreeSix.GeneralTensorEventualUpper
import DegreeSix.GeneralTensorEventualNearMinimizers
import DegreeSix.GeneralTensorGHStabilization

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators
open DegreeSix.GeneralPopulation.IG

/-- FCL-072 for every fixed format: the true integer gap is inverse-cubic,
and every integer minimizer eventually has all balanced margins and the
exact two stabilized central layers. There is no initial support or balance
assumption on the natural competitors. -/
theorem finite_gh_eventual_integer_minimizers {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    ∃ C : ℝ, 0 ≤ C ∧ ∃ Q : ℕ, 1 ≤ Q ∧ ∀ q : ℕ, Q ≤ q →
      let k := layerIndex m T r
      let b := T*(r*(q+1))-k*(m*q+r)
      (0 ≤ integerMinimum m T q r-relaxedMinimum m T q r ∧
        integerMinimum m T q r-relaxedMinimum m T q r ≤ C/(q : ℝ)^3) ∧
      ∀ A : IntegerTensor m T, A ∈ integerDomain m T q r →
        norm (integerToReal A)=integerMinimum m T q r →
        ∃ high : Fin T → Fin m → Bool,
          (∀ t, highSize (high t)=r) ∧
          (∀ t i, naturalMargin A t i=if high t i=true then q+1 else q) ∧
          (∀ e, rowHighCount high e ≠ k → rowHighCount high e ≠ k+1 → A e=0) ∧
          rowLayerMass (integerToReal A) high k=((m*q+r-b : ℕ) : ℝ) ∧
          rowLayerMass (integerToReal A) high (k+1)=(b : ℝ) := by
  obtain ⟨C,hC,Q0,hQ0,hupper⟩ := finite_gh_eventual_integer_upper hm hT hr hrm
  obtain ⟨Q1,hQ1,hstructure⟩ :=
    finite_gh_eventual_integer_minimizers_of_upper_bound hm hT hr hrm C hC Q0 hupper
  let Q := max Q0 (max Q1 (2*m*T))
  refine ⟨C,hC,Q,le_trans hQ0 (le_max_left _ _),?_⟩
  intro q hq
  dsimp only
  have hq0 : Q0 ≤ q := le_trans (le_max_left _ _) hq
  have hq1 : Q1 ≤ q := le_trans (le_trans (le_max_left _ _) (le_max_right _ _)) hq
  have hqstable : 2*m*T ≤ q :=
    le_trans (le_trans (le_max_right _ _) (le_max_right _ _)) hq
  have hqpositive : 0 < q := by omega
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hk := finite_gh_index_stabilizes hm hT hr hrm hqstable
  have hb : finiteGHB m T r q=T*(r*(q+1))-layerIndex m T r*(m*q+r) := by
    have hdiv : finiteGHK m T r q*finiteGHN m r q+finiteGHB m T r q=
        T*finiteGHH r q := by
      simpa only [finiteGHK,finiteGHB,Nat.mul_comm] using
        (Nat.div_add_mod (T*finiteGHH r q) (finiteGHN m r q))
    rw [hk] at hdiv
    change layerIndex m T r*(m*q+r)+finiteGHB m T r q=T*(r*(q+1)) at hdiv
    omega
  refine ⟨⟨integer_gap_nonnegative hm0 hT0,hupper q hq0⟩,?_⟩
  intro A hA hmin
  obtain ⟨high,hh,hmargin,hs,ha,hb'⟩ := hstructure q hq1 A hA hmin
  rw [hk] at hs ha hb'
  refine ⟨high,hh,?_,hs,?_,?_⟩
  · intro t i
    have h := hmargin t i
    rw [integer_to_real_margin] at h
    by_cases hi : high t i=true
    · rw [ite_eq_left hi] at h ⊢
      exact_mod_cast h
    · rw [ite_eq_right hi] at h ⊢
      exact_mod_cast h
  · simpa only [finiteGHA,finiteGHN,hb] using ha
  · simpa only [hb] using hb'

end DegreeSix.GeneralTensor

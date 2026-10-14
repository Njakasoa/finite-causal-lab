import DegreeSix.TensorGlobalCurvature

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

theorem quadratic_envelope (g d : ℝ) {c : ℝ} (hc : 0 < c) :
    g*d-c*d^2 ≤ g^2/(4*c) := by
  apply (le_div_iff₀ (by positivity : 0<4*c)).mpr
  nlinarith only [sq_nonneg (2*c*d-g)]

theorem bounded_quadratic_envelope {g G c : ℝ} (hG : 0 ≤ G) (hg : |g| ≤ G)
    (hc : 0 < c) (d : ℝ) : g*d-c*d^2 ≤ G^2/(4*c) := by
  have hs : g^2 ≤ G^2 := by
    have h := abs_le.mp hg
    nlinarith only [h.1,h.2,hG]
  exact (quadratic_envelope g d hc).trans
    (div_le_div_of_nonneg_right hs (by positivity))

/-- The exact norm maximum turns a global curved tangent into a uniform
    norm bound. This uses all 48 coordinates, with no symmetry restriction. -/
theorem norm_le_curved_tangent {A : RealTensor} (y g : Potential) (L G c : ℝ)
    (hG : 0 ≤ G) (hc : 0 < c) (hg : ∀ r i, |g r i| ≤ G)
    (hcurve : ∀ p ∈ unitDomain, evaluate A p+c*squaredDisplacement p y ≤
      L+∑ r, ∑ i, g r i*cubicDisplacement p y r i) :
    norm A ≤ L+48*G^2/(4*c) := by
  obtain ⟨p,hp,_,he⟩ := norm_maximizer A
  have hb : (∑ r, ∑ i, (g r i*cubicDisplacement p y r i-
      c*(cubicDisplacement p y r i)^2)) ≤ 48*G^2/(4*c) := by
    calc
      _ ≤ ∑ _r : Fin 3, ∑ _i : Labels, (G^2/(4*c)) :=
        Finset.sum_le_sum (fun r _ => Finset.sum_le_sum
          (fun i _ => bounded_quadratic_envelope hG (hg r i) hc _))
      _ = _ := by
        simp only [Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul]
        ring
  simp only [Finset.sum_sub_distrib,← Finset.mul_sum] at hb
  have h := hcurve p hp
  rw [he]
  change evaluate A p+c*(∑ r, ∑ i, (cubicDisplacement p y r i)^2) ≤ _ at h
  linarith

end DegreeSix.Tensor

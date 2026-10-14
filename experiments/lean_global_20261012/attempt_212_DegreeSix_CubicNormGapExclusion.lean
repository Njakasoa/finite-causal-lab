import DegreeSix.TensorProfileNormalization

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor

/-- Cubing a K/q^3 perturbation of a value in [q,2q] costs at most19K/q.
    All order and sign assumptions are explicit. -/
theorem near_value_cubic_difference_upper {q K x z : ℝ} (hq : 1 ≤ q)
    (hK : 0 ≤ K) (hKq : K ≤ q) (hx : q ≤ x) (hx' : x ≤ 2*q)
    (hz : x ≤ z) (hnear : z-x ≤ K/q^3) : z^3-x^3 ≤ 19*K/q := by
  have hqp : 0 < q := by linarith
  have hq3 : 1 ≤ q^3 := one_le_pow₀ hq
  have hq4 : q ≤ q*q^3 := by nlinarith [mul_nonneg hqp.le (sub_nonneg.mpr hq3)]
  have hkdiv : K/q^3 ≤ q := (div_le_iff₀ (pow_pos hqp 3)).mpr (hKq.trans hq4)
  have hx0 : 0 ≤ x := by linarith
  have hz0 : 0 ≤ z := by linarith
  have hzu : z ≤ 3*q := by linarith
  have hzz : z^2 ≤ (3*q)^2 := pow_le_pow_left₀ hz0 hzu 2
  have hxx : x^2 ≤ (2*q)^2 := pow_le_pow_left₀ hx0 hx' 2
  have hzx : z*x ≤ (3*q)*(2*q) := mul_le_mul hzu hx' hx0 (by positivity)
  have hfac : 0 ≤ z^2+z*x+x^2 := by positivity
  have hfac' : z^2+z*x+x^2 ≤ 19*q^2 := by nlinarith only [hzz,hxx,hzx]
  calc
    _ = (z-x)*(z^2+z*x+x^2) := by ring
    _ ≤ (K/q^3)*(z^2+z*x+x^2) := mul_le_mul_of_nonneg_right hnear hfac
    _ ≤ (K/q^3)*(19*q^2) := mul_le_mul_of_nonneg_left hfac' (by positivity)
    _ = _ := by field_simp; ring

/-- A q^-2 multiplicative cube loss is incompatible with a K/q^3 norm
    gap above an explicit polynomial threshold. -/
theorem cubic_gap_loss_incompatible {q K c x z : ℝ} (hq : 1 ≤ q)
    (hK : 0 ≤ K) (hKq : K ≤ q) (hc : 0 < c)
    (hx : q ≤ x) (hx' : x ≤ 2*q) (hz : x ≤ z)
    (hnear : z-x ≤ K/q^3) (hthreshold : 19*K < c*q^2)
    (hloss : x^3 ≤ z^3*(1-c/q^2)) : False := by
  have hqp : 0 < q := by linarith
  have hu := near_value_cubic_difference_upper hq hK hKq hx hx' hz hnear
  have huc := mul_le_mul_of_nonneg_right hu (sq_nonneg q)
  have hlu := mul_le_mul_of_nonneg_right hloss (sq_nonneg q)
  have he : z^3*(1-c/q^2)*q^2=z^3*q^2-c*z^3 := by field_simp; ring
  have he' : (19*K/q)*q^2=19*K*q := by field_simp; ring
  rw [he] at hlu
  rw [he'] at huc
  have hzc : q^3 ≤ z^3 := pow_le_pow_left₀ hqp.le (hx.trans hz) 3
  have hm := mul_le_mul_of_nonneg_left hzc hc.le
  have ht := mul_lt_mul_of_pos_right hthreshold hqp
  nlinarith only [huc,hlu,hm,ht]

/-- One natural threshold depends only on the proximity bound K and the
    common positive loss c, uniformly over every tensor and smoothing word. -/
theorem uniform_cubic_loss_threshold (K c : ℝ) (hK : 0 ≤ K) (hc : 0 < c) :
    ∃ Q : ℕ, 40 ≤ Q ∧ ∀ q : ℕ, Q ≤ q →
      K ≤ (q : ℝ) ∧ 19*K < c*(q : ℝ)^2 := by
  have hfrac : 0 ≤ 19*K/c := by positivity
  obtain ⟨Q,hQ⟩ := exists_nat_gt (40+K+19*K/c)
  have hQ40 : (40 : ℝ) ≤ Q := by linarith
  refine ⟨Q,by exact_mod_cast hQ40,?_⟩
  intro q hq
  have hqr : (Q : ℝ) ≤ q := by exact_mod_cast hq
  have hq40 : (40 : ℝ) < q := by linarith
  have hratio : 19*K/c < (q : ℝ) := by linarith
  have hlin : 19*K < c*(q : ℝ) := by
    have h := (div_lt_iff₀ hc).mp hratio
    nlinarith only [h]
  have hsq : (q : ℝ) ≤ (q : ℝ)^2 := by
    have h := mul_nonneg (show 0 ≤ (q : ℝ)-1 by linarith) (show 0 ≤ (q : ℝ) by positivity)
    nlinarith only [h]
  exact ⟨by linarith,hlin.trans_le (mul_le_mul_of_nonneg_left hsq hc.le)⟩

end DegreeSix.Tensor

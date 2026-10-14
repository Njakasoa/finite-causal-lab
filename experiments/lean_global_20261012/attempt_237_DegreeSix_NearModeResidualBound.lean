import DegreeSix.TensorModePerturbation
import DegreeSix.ScalarReferenceExpansion

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

/-- Only positivity of the tested profile, its cube lower bound, and its
    actual value are used. No lower bound on tensor cells is required. -/
theorem mode_residual_abs_bound (q : ℝ) (hq : 0 ≤ q)
    (A : RealTensor) (hA : ∀ e, 0 ≤ A e) (y : Potential)
    (hyp : ∀ r i, 0 < y r i) (hβ : ∀ r i, 1/64 ≤ (y r i)^3)
    (value : ℝ) (hvalue : 0 ≤ value) (heval : evaluate A y=value)
    (hupper : value ≤ 2*q) (r : Fin 3) (i : Labels) :
    |modeResidual A y value r i| ≤ 128*q := by
  have hC := weighted_tensor_nonnegative hA (fun r i => (hyp r i).le)
  have hmass : mass (weightedTensor A y)=value := heval
  have hm := margin_bounds hC r i
  rw [hmass] at hm
  have hb : 0 < (y r i)^3 := pow_pos (hyp r i) _
  have hnon := div_nonneg hm.1 hb.le
  have hquot : margin (weightedTensor A y) r i/(y r i)^3 ≤ 64*value := by
    apply (div_le_iff₀ hb).mpr
    have h := mul_le_mul_of_nonneg_left (hβ r i) hvalue
    nlinarith only [h,hm.2]
  unfold modeResidual
  apply abs_le.mpr
  constructor <;> linarith

/-- Uniform square-residual control from K/q^3 proximity. It applies to
    arbitrary nonnegative tensors and any independently normalized positive
    reference with cube coordinates >=1/64 and value <=2q. -/
theorem near_mode_residual_square (q : ℝ) (hq : 0 < q) (K : ℝ) (hK : 0 ≤ K)
    (A : RealTensor) (hA : ∀ e, 0 ≤ A e) (y : Potential)
    (hy : y ∈ unitDomain) (hyp : ∀ r i, 0 < y r i)
    (hβ : ∀ r i, 1/64 ≤ (y r i)^3)
    (value : ℝ) (hvalue : 0 ≤ value) (hupper : value ≤ 2*q)
    (heval : evaluate A y=value) (hnear : norm A-value ≤ K/q^3)
    (r : Fin 3) :
    weightedSquare (fun i => (y r i)^3) (modeResidual A y value r) ≤ 2048*K/q^2 ∧
      ∀ i, (modeResidual A y value r i)^2 ≤ 131072*K/q^2 := by
  let s : ℝ := 1/(1024*q)
  let V := weightedSquare (fun i => (y r i)^3) (modeResidual A y value r)
  have hs : 0 < s := by dsimp [s]; positivity
  have habs := mode_residual_abs_bound q hq.le A hA y hyp hβ value hvalue heval hupper r
  have hsize (i : Labels) : |s*modeResidual A y value r i| ≤ 1/2 := by
    rw [abs_mul,abs_of_pos hs]
    calc
      _ ≤ s*(128*q) := mul_le_mul_of_nonneg_left (habs i) hs.le
      _ = 1/8 := by dsimp [s]; field_simp <;> ring
      _ ≤ 1/2 := by norm_num
  have hsmall : value*s ≤ 1/8 := by
    calc
      _ ≤ (2*q)*s := mul_le_mul_of_nonneg_right hupper hs.le
      _ = 1/512 := by dsimp [s]; field_simp <;> ring
      _ ≤ 1/8 := by norm_num
  have hgain := norm_mode_residual_gain A hA y hy hyp value hvalue heval r s hs.le hsmall hsize
  have hgap : s*V/2 ≤ K/q^3 := by linarith
  have hmul := mul_le_mul_of_nonneg_right hgap (show 0 ≤ 2048*q by positivity)
  have he1 : (s*V/2)*(2048*q)=V := by dsimp [s]; field_simp <;> ring
  have he2 : (K/q^3)*(2048*q)=2048*K/q^2 := by field_simp <;> ring
  rw [he1,he2] at hmul
  refine ⟨hmul,?_⟩
  intro i
  have hterm : (y r i)^3*(modeResidual A y value r i)^2 ≤ V :=
    Finset.single_le_sum (s := Finset.univ)
      (f := fun j : Labels => (y r j)^3*(modeResidual A y value r j)^2)
      (fun j _ => mul_nonneg (pow_nonneg (hy.1 r j) _) (sq_nonneg _)) (Finset.mem_univ i)
  have hlower := mul_le_mul_of_nonneg_right (hβ r i) (sq_nonneg (modeResidual A y value r i))
  have hcontrol : (modeResidual A y value r i)^2 ≤ 64*V := by nlinarith only [hterm,hlower]
  calc
    _ ≤ 64*V := hcontrol
    _ ≤ 64*(2048*K/q^2) := mul_le_mul_of_nonneg_left hmul (by norm_num)
    _ = _ := by ring

end DegreeSix.Tensor

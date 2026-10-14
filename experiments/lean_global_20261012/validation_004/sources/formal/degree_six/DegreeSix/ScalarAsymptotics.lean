import DegreeSix.AsymptoticBridge

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Coupling
open Filter
open scoped Topology

def scalarStationarity (q t : ℝ) : ℝ :=
  6*(2*q-10)+12*(14*q+20)*t-20*(2*q-10)*t^3-10*(14*q+20)*t^4

def scalarError (h u : ℝ) : ℝ :=
  40*h-960*h^2-600*h^2*u-600*h^3*u-600*h^3*u^2-140*h^4*u^2-200*h^4*u^3

theorem stationarity_rescaled (q h : ℝ) (hq : q≠0) :
    scalarStationarity q (1+h/q)=180-512*h+(1/q)*scalarError h (1/q) := by
  unfold scalarStationarity scalarError
  field_simp
  ring

theorem unit_monomial {h u : ℝ} (hh : 0≤h) (hh' : h≤1) (hu : 0≤u) (hu' : u≤1)
    (a b : ℕ) : 0≤h^a*u^b ∧ h^a*u^b≤1 := by
  refine ⟨mul_nonneg (pow_nonneg hh _) (pow_nonneg hu _),?_⟩
  calc
    _ ≤ 1*u^b := mul_le_mul_of_nonneg_right (pow_le_one₀ hh hh') (pow_nonneg hu _)
    _ ≤ 1 := by simpa only [one_mul] using pow_le_one₀ hu hu' (n := b)

theorem scalarError_bounds {h u : ℝ} (hh : 0≤h) (hh' : h≤1) (hu : 0≤u) (hu' : u≤1) :
    -3100≤scalarError h u ∧ scalarError h u≤40 := by
  have h20 := unit_monomial hh hh' hu hu' 2 0
  have h21 := unit_monomial hh hh' hu hu' 2 1
  have h31 := unit_monomial hh hh' hu hu' 3 1
  have h32 := unit_monomial hh hh' hu hu' 3 2
  have h42 := unit_monomial hh hh' hu hu' 4 2
  have h43 := unit_monomial hh hh' hu hu' 4 3
  simp only [pow_zero,mul_one,pow_one] at h20 h21 h31
  unfold scalarError
  constructor <;> nlinarith

/-- An explicit uniform O(1/q) estimate, derived from stationarity and the stated
    interval; no asymptotic conclusion is assumed. -/
theorem scalarSlope_bound {q t : ℝ} (hq : 1≤q) (ht : 1≤t) (ht' : t≤1+1/q)
    (hS : scalarStationarity q t=0) :
    scalarSlope-7/q≤q*(t-1) ∧ q*(t-1)≤scalarSlope+7/q := by
  have hqp : 0<q := by linarith
  have hqn := ne_of_gt hqp
  let h := q*(t-1)
  have hh : 0≤h := mul_nonneg (le_of_lt hqp) (sub_nonneg.mpr ht)
  have hh' : h≤1 := by
    have := (mul_le_mul_of_nonneg_left ht' (le_of_lt hqp))
    dsimp [h]
    field_simp at this
    nlinarith
  have hu : 0≤(1/q : ℝ) := le_of_lt (one_div_pos.mpr hqp)
  have hu' : (1/q : ℝ)≤1 := (div_le_one hqp).mpr hq
  have he := scalarError_bounds hh hh' hu hu'
  have htq : 1+h/q=t := by dsimp [h]; field_simp; ring
  have hs := stationarity_rescaled q h hqn
  rw [htq,hS] at hs
  have hlo := mul_le_mul_of_nonneg_left he.1 hu
  have hhi := mul_le_mul_of_nonneg_left he.2 hu
  unfold scalarSlope
  change 45/128-7/q≤h ∧ h≤45/128+7/q
  simp only [div_eq_mul_inv,one_mul] at *
  constructor <;> nlinarith

/-- The scalar matching q(t_q-1) → 45/128, for any index filter and any solutions
    satisfying the explicit stationarity and interval hypotheses. -/
theorem scalarSlope_limit {ι : Type*} {l : Filter ι} {q t : ι → ℝ}
    (hq : Tendsto q l atTop)
    (hdata : ∀ᶠ n in l, 1≤q n ∧ 1≤t n ∧ t n≤1+1/q n ∧ scalarStationarity (q n) (t n)=0) :
    Tendsto (fun n => q n*(t n-1)) l (𝓝 scalarSlope) := by
  have hi : Tendsto (fun n => (7 : ℝ)/q n) l (𝓝 0) := by
    simpa only [div_eq_mul_inv,mul_zero] using
      (tendsto_const_nhds.mul (tendsto_inv_atTop_zero.comp hq) :
        Tendsto (fun n => (7 : ℝ)*(q n)⁻¹) l (𝓝 (7*0)))
  have hlo : Tendsto (fun n => scalarSlope-7/q n) l (𝓝 scalarSlope) := by
    simpa only [sub_zero] using tendsto_const_nhds.sub hi
  have hhi : Tendsto (fun n => scalarSlope+7/q n) l (𝓝 scalarSlope) := by
    simpa only [add_zero] using tendsto_const_nhds.add hi
  apply hlo.squeeze' hhi
  · filter_upwards [hdata] with n hn
    exact (scalarSlope_bound hn.1 hn.2.1 hn.2.2.1 hn.2.2.2).1
  · filter_upwards [hdata] with n hn
    exact (scalarSlope_bound hn.1 hn.2.1 hn.2.2.1 hn.2.2.2).2

end DegreeSix.Coupling

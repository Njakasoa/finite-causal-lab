import DegreeSix.GeneralCPAffineBounds

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.IG

/-- Finite-q layer masses, with signed real subtraction. Their natural
    realizations are separate CP conclusions, never hidden in these definitions. -/
def finiteLowerMass (m T r q : ℕ) : ℝ :=
  ((m : ℝ)-(layerRemainder m T r : ℝ))*(q : ℝ)+
    (r : ℝ)*((layerIndex m T r : ℝ)+1-(T : ℝ))

def finiteUpperMass (m T r q : ℕ) : ℝ :=
  (layerRemainder m T r : ℝ)*(q : ℝ)+(r : ℝ)*((T : ℝ)-(layerIndex m T r : ℝ))

def relaxedLowDegree (m T r q : ℕ) : ℝ :=
  ((T : ℝ)-(layerIndex m T r : ℝ))*finiteLowerMass m T r q /
    ((T : ℝ)*(lowSize m r : ℝ))

def relaxedHighDegree (m T r q : ℕ) : ℝ :=
  (layerIndex m T r : ℝ)*finiteLowerMass m T r q/((T : ℝ)*(r : ℝ))

def lowDegreeOffset (m T r : ℕ) : ℝ :=
  (r : ℝ)*((T : ℝ)-(layerIndex m T r : ℝ))*
    ((layerIndex m T r : ℝ)+1-(T : ℝ))/((T : ℝ)*(lowSize m r : ℝ))

def highDegreeOffset (m T r : ℕ) : ℝ :=
  (layerIndex m T r : ℝ)*((layerIndex m T r : ℝ)+1-(T : ℝ))/(T : ℝ)

theorem finite_layer_mass_sum (m T r q : ℕ) :
    finiteLowerMass m T r q+finiteUpperMass m T r q=(m : ℝ)*(q : ℝ)+(r : ℝ) := by
  unfold finiteLowerMass finiteUpperMass
  ring

theorem finite_high_incidence_identity (m T r q : ℕ) :
    (layerIndex m T r : ℝ)*finiteLowerMass m T r q+
      ((layerIndex m T r : ℝ)+1)*finiteUpperMass m T r q=
      (T : ℝ)*(r : ℝ)*((q : ℝ)+1) := by
  have hd := layer_division_real m T r
  unfold finiteLowerMass finiteUpperMass
  linear_combination -(q : ℝ)*hd

theorem relaxed_degree_row_total {m T r : ℕ} (hT : 0<T) (hr : 0<r) (hrm : r<m)
    (q : ℕ) :
    (lowSize m r : ℝ)*relaxedLowDegree m T r q+
      (r : ℝ)*relaxedHighDegree m T r q=finiteLowerMass m T r q := by
  have hTne : (T : ℝ)≠0 := by exact_mod_cast Nat.ne_of_gt hT
  have hrne : (r : ℝ)≠0 := by exact_mod_cast Nat.ne_of_gt hr
  have hlne : (lowSize m r : ℝ)≠0 := by exact_mod_cast Nat.ne_of_gt (low_size_pos hrm)
  unfold relaxedLowDegree relaxedHighDegree
  field_simp [hTne,hrne,hlne]
  ring

theorem relaxed_degree_global_high {m T r : ℕ} (hT : 0<T) (hr : 0<r) (q : ℕ) :
    (T : ℝ)*(r : ℝ)*relaxedHighDegree m T r q=
      (layerIndex m T r : ℝ)*finiteLowerMass m T r q := by
  unfold relaxedHighDegree
  have h : (T : ℝ)*(r : ℝ)≠0 := mul_ne_zero (by positivity) (by positivity)
  field_simp

theorem relaxed_low_degree_affine {m T r : ℕ} (hT : 0<T) (hrm : r<m) (q : ℕ) :
    relaxedLowDegree m T r q=lowSlope0 m T r*(q : ℝ)+lowDegreeOffset m T r := by
  have hTne : (T : ℝ)≠0 := by exact_mod_cast Nat.ne_of_gt hT
  have hlne : (lowSize m r : ℝ)≠0 := by exact_mod_cast Nat.ne_of_gt (low_size_pos hrm)
  unfold relaxedLowDegree finiteLowerMass lowSlope0 lowDegreeOffset
  field_simp [hTne,hlne]
  ring

theorem relaxed_high_degree_affine {m T r : ℕ} (hT : 0<T) (hr : 0<r) (q : ℕ) :
    relaxedHighDegree m T r q=highSlope0 m T r*(q : ℝ)+highDegreeOffset m T r := by
  have hTne : (T : ℝ)≠0 := by exact_mod_cast Nat.ne_of_gt hT
  have hrne : (r : ℝ)≠0 := by exact_mod_cast Nat.ne_of_gt hr
  unfold relaxedHighDegree finiteLowerMass highSlope0 highDegreeOffset
  field_simp [hTne,hrne]
  ring

/-- The standard CP finite threshold implies nonnegative layer masses.
    This includes h=0 and the outer layers k=0 and k=T-1. -/
theorem finite_layer_masses_nonnegative {m T r q : ℕ}
    (hm : 0<m) (hT : 0<T) (hr : 0<r) (hrm : r<m) (hq : 2*m*T≤q) :
    0≤finiteLowerMass m T r q ∧ 0≤finiteUpperMass m T r q := by
  have hh : (layerRemainder m T r : ℝ)+1≤(m : ℝ) := by
    exact_mod_cast Nat.succ_le_of_lt (layer_remainder_lt hm)
  have hk : (layerIndex m T r : ℝ)<(T : ℝ) := by
    exact_mod_cast layer_index_lt hm hT hrm
  have hq' : 2*(m : ℝ)*(T : ℝ)≤(q : ℝ) := by exact_mod_cast hq
  have hr' : (r : ℝ)≤(m : ℝ) := by exact_mod_cast hrm.le
  have hmT : 0≤(m : ℝ)*(T : ℝ) := by positivity
  have hrt : (r : ℝ)*(T : ℝ)≤(m : ℝ)*(T : ℝ) :=
    mul_le_mul_of_nonneg_right hr' (by positivity)
  have hmul : (q : ℝ)≤((m : ℝ)-(layerRemainder m T r : ℝ))*(q : ℝ) := by
    nlinarith [mul_nonneg (by linarith : 0≤(m : ℝ)-(layerRemainder m T r : ℝ)-1)
      (Nat.cast_nonneg q : (0 : ℝ)≤(q : ℝ))]
  have hoff : -((r : ℝ)*(T : ℝ))≤
      (r : ℝ)*((layerIndex m T r : ℝ)+1-(T : ℝ)) := by
    nlinarith [mul_nonneg (Nat.cast_nonneg r : (0 : ℝ)≤(r : ℝ))
      (by positivity : 0≤(layerIndex m T r : ℝ)+1)]
  constructor
  · unfold finiteLowerMass
    linarith
  · unfold finiteUpperMass
    exact add_nonneg (mul_nonneg (by positivity) (by positivity))
      (mul_nonneg (by positivity) (by linarith))

theorem relaxed_degrees_nonnegative {m T r q : ℕ}
    (hm : 0<m) (hT : 0<T) (hr : 0<r) (hrm : r<m) (hq : 2*m*T≤q) :
    0≤relaxedLowDegree m T r q ∧ 0≤relaxedHighDegree m T r q := by
  have ha := (finite_layer_masses_nonnegative hm hT hr hrm hq).1
  have hk : (layerIndex m T r : ℝ)≤(T : ℝ) := by
    exact_mod_cast (layer_index_lt hm hT hrm).le
  unfold relaxedLowDegree relaxedHighDegree
  exact ⟨div_nonneg (mul_nonneg (sub_nonneg.mpr hk) ha) (by positivity),
    div_nonneg (mul_nonneg (by positivity) ha) (by positivity)⟩

theorem complementary_degree_row_total {m T r : ℕ}
    (hT : 0<T) (hr : 0<r) (hrm : r<m) (q : ℕ) :
    (lowSize m r : ℝ)*((q : ℝ)-relaxedLowDegree m T r q)+
      (r : ℝ)*((q : ℝ)+1-relaxedHighDegree m T r q)=finiteUpperMass m T r q := by
  have hrow := relaxed_degree_row_total hT hr hrm q
  have hmass := finite_layer_mass_sum m T r q
  have hl := low_size_real hrm
  rw [hl] at hrow ⊢
  nlinarith

theorem complementary_degree_global_high {m T r : ℕ}
    (hT : 0<T) (hr : 0<r) (q : ℕ) :
    (T : ℝ)*(r : ℝ)*((q : ℝ)+1-relaxedHighDegree m T r q)=
      ((layerIndex m T r : ℝ)+1)*finiteUpperMass m T r q := by
  have hd := relaxed_degree_global_high (m := m) hT hr q
  have hi := finite_high_incidence_identity m T r q
  nlinarith

end DegreeSix.GeneralPopulation.IG

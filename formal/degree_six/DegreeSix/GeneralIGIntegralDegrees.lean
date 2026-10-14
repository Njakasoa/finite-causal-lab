import DegreeSix.GeneralIGAffineDegrees

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.IG

theorem nonnegative_integer_has_natural {x : ℝ}
    (hx : CP.IntegerValued x) (hn : 0≤x) : ∃ a : ℕ, (a : ℝ)=x := by
  obtain ⟨z,hz⟩ := hx
  have hzr : (0 : ℝ)≤(z : ℝ) := by rw [hz]; exact hn
  have hz0 : (0 : ℤ)≤z := by exact_mod_cast hzr
  refine ⟨z.toNat,?_⟩
  rw [← hz]
  exact_mod_cast Int.toNat_of_nonneg hz0

theorem finite_lower_mass_integer (m T r q : ℕ) : CP.IntegerValued (finiteLowerMass m T r q) := by
  refine ⟨((m : ℤ)-(layerRemainder m T r : ℤ))*(q : ℤ)+
    (r : ℤ)*((layerIndex m T r : ℤ)+1-(T : ℤ)),?_⟩
  simp only [Int.cast_add,Int.cast_mul,Int.cast_sub,Int.cast_natCast,Int.cast_one]
  rfl

theorem finite_upper_mass_integer (m T r q : ℕ) : CP.IntegerValued (finiteUpperMass m T r q) := by
  refine ⟨(layerRemainder m T r : ℤ)*(q : ℤ)+
    (r : ℤ)*((T : ℤ)-(layerIndex m T r : ℤ)),?_⟩
  simp only [Int.cast_add,Int.cast_mul,Int.cast_sub,Int.cast_natCast]
  rfl

/-- The true signed mass formulas have natural witnesses at the common CP
    threshold. No floor or truncation changes the prescribed real masses. -/
theorem finite_layer_masses_natural {m T r q : ℕ}
    (hm : 0<m) (hT : 0<T) (hr : 0<r) (hrm : r<m) (hq : 2*m*T≤q) :
    ∃ a b : ℕ, (a : ℝ)=finiteLowerMass m T r q ∧ (b : ℝ)=finiteUpperMass m T r q := by
  obtain ⟨ha,hb⟩ := finite_layer_masses_nonnegative hm hT hr hrm hq
  obtain ⟨a,ha⟩ := nonnegative_integer_has_natural (finite_lower_mass_integer m T r q) ha
  obtain ⟨b,hb⟩ := nonnegative_integer_has_natural (finite_upper_mass_integer m T r q) hb
  exact ⟨a,b,ha,hb⟩

theorem low_slope_period_integer {m T r P : ℕ} (hT : 0<T) (hrm : r<m)
    (hP : T*lowSize m r ∣ P) : CP.IntegerValued (lowSlope0 m T r*(P : ℝ)) := by
  obtain ⟨n,hn⟩ := hP
  refine ⟨((T : ℤ)-(layerIndex m T r : ℤ))*
    ((m : ℤ)-(layerRemainder m T r : ℤ))*(n : ℤ),?_⟩
  simp only [Int.cast_mul,Int.cast_sub,Int.cast_natCast]
  have hTne : (T : ℝ)≠0 := by exact_mod_cast Nat.ne_of_gt hT
  have hlne : (lowSize m r : ℝ)≠0 := by exact_mod_cast Nat.ne_of_gt (low_size_pos hrm)
  rw [hn]
  unfold lowSlope0
  push_cast
  field_simp [hTne,hlne]

theorem high_slope_period_integer {m T r P : ℕ} (hT : 0<T) (hr : 0<r)
    (hP : T*r ∣ P) : CP.IntegerValued (highSlope0 m T r*(P : ℝ)) := by
  obtain ⟨n,hn⟩ := hP
  refine ⟨(layerIndex m T r : ℤ)*((m : ℤ)-(layerRemainder m T r : ℤ))*(n : ℤ),?_⟩
  simp only [Int.cast_mul,Int.cast_sub,Int.cast_natCast]
  have hTne : (T : ℝ)≠0 := by exact_mod_cast Nat.ne_of_gt hT
  have hrne : (r : ℝ)≠0 := by exact_mod_cast Nat.ne_of_gt hr
  rw [hn]
  unfold highSlope0
  push_cast
  field_simp [hTne,hrne]

/-- A sufficient positive common slope period. No minimality is claimed. -/
theorem sufficient_degree_period {m T r : ℕ} (hT : 0<T) (hr : 0<r) (hrm : r<m) :
    0<T*lowSize m r*T*r ∧
      CP.IntegerValued (lowSlope0 m T r*(T*lowSize m r*T*r : ℕ)) ∧
      CP.IntegerValued (highSlope0 m T r*(T*lowSize m r*T*r : ℕ)) := by
  have hl : 0<lowSize m r := low_size_pos hrm
  refine ⟨by positivity,low_slope_period_integer hT hrm ?_,high_slope_period_integer hT hr ?_⟩
  · exact ⟨T*r,by ring⟩
  · exact ⟨T*lowSize m r,by ring⟩

end DegreeSix.GeneralPopulation.IG

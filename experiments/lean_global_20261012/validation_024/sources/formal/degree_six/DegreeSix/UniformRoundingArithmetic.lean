import Mathlib.Tactic

set_option autoImplicit false
noncomputable section

namespace DegreeSix.Tensor

def roundFloorLow (q : ℕ) : ℕ := (2*q-10)/1080
def roundFloorHigh (q : ℕ) : ℕ := (14*q+20)/1800
def roundResidueLow (q : ℕ) : ℕ := (2*q-10)%1080
def roundResidueHigh (q : ℕ) : ℕ := (14*q+20)%1800
def roundDeficitLow (q : ℕ) : ℕ := q-(120*roundFloorLow q+100*roundFloorHigh q)
def roundDeficitHigh (q : ℕ) : ℕ := q+1-(36*roundFloorLow q+120*roundFloorHigh q)

theorem rounding_residue_bounds (q : ℕ) :
    roundResidueLow q<1080 ∧ roundResidueHigh q<1800 ∧
      roundResidueLow q+roundResidueHigh q<2880 := by
  have h0 := Nat.mod_lt (2*q-10) (by decide : 0<1080)
  have h1 := Nat.mod_lt (14*q+20) (by decide : 0<1800)
  unfold roundResidueLow roundResidueHigh
  omega

/-- Exact natural arithmetic for every q≥5, without enumerating residues. -/
theorem rounding_degree_bounds (q : ℕ) (hq : 5≤q) :
    120*roundFloorLow q+100*roundFloorHigh q≤q ∧
      36*roundFloorLow q+120*roundFloorHigh q≤q+1 := by
  have h0 := Nat.mod_add_div (2*q-10) 1080
  have h1 := Nat.mod_add_div (14*q+20) 1800
  unfold roundFloorLow roundFloorHigh
  omega

theorem rounding_deficit_identities (q : ℕ) (hq : 5≤q) :
    roundResidueLow q+2*roundResidueHigh q=30*roundDeficitHigh q ∧
      6*roundDeficitLow q+10*roundDeficitHigh q=roundResidueLow q+roundResidueHigh q := by
  have h0 := Nat.mod_add_div (2*q-10) 1080
  have h1 := Nat.mod_add_div (14*q+20) 1800
  have hb := rounding_degree_bounds q hq
  unfold roundFloorLow roundFloorHigh at hb
  unfold roundResidueLow roundResidueHigh roundDeficitLow roundDeficitHigh
    roundFloorLow roundFloorHigh
  omega

theorem rounding_floor_mass_identity (q : ℕ) (hq : 5≤q) :
    1080*roundFloorLow q+1800*roundFloorHigh q+
      (roundResidueLow q+roundResidueHigh q)=16*q+10 := by
  have h0 := Nat.mod_add_div (2*q-10) 1080
  have h1 := Nat.mod_add_div (14*q+20) 1800
  unfold roundFloorLow roundFloorHigh roundResidueLow roundResidueHigh
  omega

/-- The coarse positive lower bound used by the manuscript, on the entire
    range q≥7200 rather than a congruence subclass. -/
theorem rounding_floor_positive (q : ℕ) (hq : 7200≤q) :
    q≤7200*roundFloorLow q ∧ q≤7200*roundFloorHigh q := by
  have h0 := Nat.mod_add_div (2*q-10) 1080
  have h1 := Nat.mod_add_div (14*q+20) 1800
  have hr0 := Nat.mod_lt (2*q-10) (by decide : 0<1080)
  have hr1 := Nat.mod_lt (14*q+20) (by decide : 0<1800)
  unfold roundFloorLow roundFloorHigh
  omega

end DegreeSix.Tensor

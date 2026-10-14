import Mathlib.FieldTheory.Finite.Extension
import Mathlib.RingTheory.Polynomial.GaussLemma
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.NormNum.Prime
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.ComputeDegree
import Mathlib.Tactic.IntervalCases

set_option autoImplicit false

/-!
Criteria for the D6 algebraic certificate. No optimization or asymptotic
hypothesis is used in this module. Finite fields and rational polynomial
factorization are connected by explicit degree and primitivity hypotheses.
-/

namespace DegreeSix
open Polynomial

instance prime53 : Fact (Nat.Prime 53) := ⟨by norm_num⟩

theorem char53 : (53 : (ZMod 53)[X]) = 0 := by
  simpa only [Nat.cast_ofNat, Polynomial.C_ofNat, Polynomial.C_0] using
    congrArg (Polynomial.C : ZMod 53 → (ZMod 53)[X]) (ZMod.natCast_self 53)

theorem residue_mul {R : Type*} [Field R]
    {f base r s t : R[X]} {a b : ℕ}
    (ha : f ∣ base ^ a - r) (hb : f ∣ base ^ b - s)
    (hc : f ∣ r * s - t) : f ∣ base ^ (a + b) - t := by
  have h := dvd_add (dvd_add (dvd_mul_of_dvd_left ha (base ^ b))
    (dvd_mul_of_dvd_right hb r)) hc
  rw [pow_add]
  convert h using 1; ring

theorem lift_residue_pow {R : Type*} [Field R] {f a r s : R[X]} {n : ℕ}
    (ha : f ∣ a - r) (hr : f ∣ r ^ n - s) : f ∣ a ^ n - s := by
  have h := dvd_add (dvd_trans ha (sub_dvd_pow_sub_pow a r n)) hr
  convert h using 1; ring

theorem coprime_of_residue {R : Type*} [Field R] {f a r x : R[X]}
    (ha : f ∣ a - r) (hc : IsCoprime f (r - x)) : IsCoprime f (a - x) := by
  obtain ⟨q, hq⟩ := ha
  have he : a - x = (r - x) + f * q := by rw [← hq]; ring
  rw [he]
  exact hc.add_mul_left_right q

/-- Degree six irreducibility by excluding every possible irreducible factor
of degree one, two, or three. This is a sufficient test, not an assumption
about a bounded search. -/
theorem irreducible_degree_six {f : (ZMod 53)[X]}
    (hd : f.natDegree = 6)
    (hc : ∀ d : ℕ, 1 ≤ d → d ≤ 3 → IsCoprime f (X ^ (53 ^ d) - X)) :
    Irreducible f := by
  have hf0 : f ≠ 0 := by intro h; simp [h] at hd
  have hfu : ¬ IsUnit f := not_isUnit_of_natDegree_pos f (by omega)
  apply (irreducible_iff_degree_lt f hf0 hfu).2
  intro q hqdeg hqf
  by_contra hqu
  have hq0 : q ≠ 0 := ne_zero_of_dvd_ne_zero hf0 hqf
  obtain ⟨r, hr, hrq⟩ := WfDvdMonoid.exists_irreducible_factor hqu hq0
  have hrd : r.natDegree ≤ 3 := by
    have h1 := natDegree_le_of_dvd hrq hq0
    have h2 : q.natDegree ≤ 3 := by
      rw [hd] at hqdeg
      exact (natDegree_le_iff_degree_le).2 hqdeg
    omega
  have hrpos : 1 ≤ r.natDegree := hr.natDegree_pos
  have hrf := dvd_trans hrq hqf
  have hrpow : r ∣ X ^ (53 ^ r.natDegree) - X := by
    simpa using (hr.natDegree_dvd_iff_dvd_X_pow_card_pow_sub_X).1
      (dvd_refl r.natDegree)
  exact hr.not_isUnit ((hc r.natDegree hrpos hrd).isUnit_of_dvd' hrf hrpow)

/-- Nonmonic reduction criterion: primitivity and preservation of degree
must both be supplied, unlike the monic special case. -/
theorem primitive_irreducible_of_map {R S : Type*}
    [CommRing R] [IsDomain R] [CommRing S] [IsDomain S]
    (φ : R →+* S) {f : R[X]} (hp : f.IsPrimitive)
    (hd : (f.map φ).natDegree = f.natDegree)
    (hi : Irreducible (f.map φ)) : Irreducible f := by
  refine ⟨fun h => hi.not_isUnit (h.map (mapRingHom φ)), ?_⟩
  intro a b hab
  have ha0 : a ≠ 0 := left_ne_zero_of_mul (hab ▸ hp.ne_zero)
  have hb0 : b ≠ 0 := right_ne_zero_of_mul (hab ▸ hp.ne_zero)
  have hma0 : a.map φ ≠ 0 := by
    intro h; apply hi.ne_zero; rw [hab, Polynomial.map_mul, h, zero_mul]
  have hmb0 : b.map φ ≠ 0 := by
    intro h; apply hi.ne_zero; rw [hab, Polynomial.map_mul, h, mul_zero]
  have hsum : (a.map φ).natDegree + (b.map φ).natDegree =
      a.natDegree + b.natDegree := by
    rw [← natDegree_mul hma0 hmb0, ← Polynomial.map_mul, ← hab, hd,
      hab, natDegree_mul ha0 hb0]
  have hla := natDegree_map_le (p := a) (f := φ)
  have hlb := natDegree_map_le (p := b) (f := φ)
  have unit_of_degree_zero (c : R[X]) (hpc : c.IsPrimitive)
      (hcd : c.natDegree = 0) : IsUnit c := by
    have he := eq_C_of_natDegree_eq_zero hcd
    have hu := hpc (c.coeff 0) (he ▸ dvd_refl c)
    rw [he]
    exact isUnit_C.mpr hu
  rcases hi.isUnit_or_isUnit (by rw [hab, Polynomial.map_mul]) with ha | hb
  · left
    apply unit_of_degree_zero a (isPrimitive_of_dvd hp (hab ▸ dvd_mul_right a b))
    have := natDegree_eq_zero_of_isUnit ha
    omega
  · right
    apply unit_of_degree_zero b (isPrimitive_of_dvd hp (hab ▸ dvd_mul_left b a))
    have := natDegree_eq_zero_of_isUnit hb
    omega

end DegreeSix

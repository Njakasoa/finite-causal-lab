import DegreeSix.TensorNearMarginOffsets
import Mathlib.Data.Fintype.Pi

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def integerMarginOffsets (q : ℕ) (A : IntegerTensor) : Fin 3 × Labels → ℤ :=
  fun v => (naturalMargin A v.1 v.2 : ℤ)-(q : ℤ)

def nearMarginOffsetFamily (K : ℝ) : Set (Fin 3 × Labels → ℤ) :=
  {z | ∀ v, (z v : ℝ)^2 ≤ marginOffsetSquareBound K}

/-- A finite family independent of q contains all the total-margin offset
    tables of near-minimizers. This is not the first-layer profile family. -/
theorem near_margin_offset_family_finite (K : ℝ) : (nearMarginOffsetFamily K).Finite := by
  obtain ⟨N,hN⟩ := exists_nat_gt (marginOffsetSquareBound K)
  apply (Set.Finite.pi' (fun _ : Fin 3 × Labels =>
    Set.finite_Icc (-((N : ℤ)+1)) ((N : ℤ)+1))).subset
  intro z hz v
  have hs : (z v : ℝ)^2 ≤ (N : ℝ) := (hz v).trans hN.le
  have hlo : -((N : ℝ)+1) ≤ (z v : ℝ) := by
    nlinarith only [hs,sq_nonneg ((z v : ℝ)+1/2)]
  have hhi : (z v : ℝ) ≤ (N : ℝ)+1 := by
    nlinarith only [hs,sq_nonneg ((z v : ℝ)-1/2)]
  constructor
  · exact_mod_cast hlo
  · exact_mod_cast hhi

theorem near_integer_margin_offsets_mem (K : ℝ) (hK : 0 ≤ K) (q : ℕ) (hq : 6 ≤ q)
    {A : IntegerTensor} (hA : A ∈ integerDomain q)
    (hnear : norm (castTensor A)-relaxedMinimum q ≤ K/(q : ℝ)^3) :
    integerMarginOffsets q A ∈ nearMarginOffsetFamily K := by
  intro v
  have h := near_integer_margin_offsets K hK q hq hA hnear v.1
  have hi : ((naturalMargin A v.1 v.2 : ℝ)-(q : ℝ))^2 ≤
      ∑ i, ((naturalMargin A v.1 i : ℝ)-(q : ℝ))^2 :=
    Finset.single_le_sum (s := Finset.univ)
      (f := fun i : Labels => ((naturalMargin A v.1 i : ℝ)-(q : ℝ))^2)
      (fun i _ => sq_nonneg _) (Finset.mem_univ v.2)
  simpa only [integerMarginOffsets,Int.cast_sub,Int.cast_natCast] using hi.trans h

/-- The finite family is common to every actual integer minimizer for all
    q≥7200. No chosen sequence or symmetry restriction is used. -/
theorem integer_minimizer_margin_offsets_mem (q : ℕ) (hq : 7200 ≤ q)
    {A : IntegerTensor} (hA : A ∈ integerDomain q) (hmin : norm (castTensor A)=integerMinimum q) :
    integerMarginOffsets q A ∈ nearMarginOffsetFamily integerGapConstant := by
  apply near_integer_margin_offsets_mem integerGapConstant
    (by norm_num [integerGapConstant,normGapConstant]) q (by omega) hA
  rw [hmin]
  exact (integer_norm_gap_upper q hq).2

end DegreeSix.Tensor

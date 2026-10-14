import DegreeSix.GeneralPBReturnCentered
import DegreeSix.GeneralPBCanonicalCP
import DegreeSix.GeneralPBCanonicalPeriodicity

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.PBGeneral
open scoped BigOperators
open Labeled

/-- The true labeled partial infimum of an actual canonical four-category
    profile at its own finite-q relaxed fractions. -/
def canonicalValue {m T r q : ℕ} (gcan : Fin T → Fin m → Fin 4)
    (allowed : Fin 2 × (Fin T → Fin 2) → Prop) (horizon : ℝ) : EReal :=
  labeledPartialEnergy (PBCanonical.canonicalSide gcan) (IG.sideSlope m T r)
    allowed horizon
    (PBCanonical.canonicalCharge
      (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q))
      (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q)) gcan)

/-- Starting from any genuine CP seed on its original labels, the full PB
    return gives a canonical CP seed whose actual extended infimum is no
    greater. The four counts, charges and feasibility all belong to the
    same canonical witness. -/
theorem ig_profile_to_canonical {m T r q : ℕ}
    (hm : 2≤m) (hT : 2≤T) (hr : 0<r) (hrm : r<m) (hq : 2*m*T≤q)
    (side : Fin T → Fin m → Fin 2) (δ : Fin T → Fin m → ℝ)
    (hside : ∀ t, (∑ i, (side t i).val)=r)
    (hseed : GeneralCP.IGProfileFeasible m T r q side δ)
    (allowed : Fin 2 × (Fin T → Fin 2) → Prop)
    (hallowed : ∀ (π : Equiv.Perm (Fin T)) z,
      allowed (cellPermutation π z) ↔ allowed z)
    {horizon : ℝ} (hh : 1≤horizon) :
    ∃ a : ℕ, ∃ H : Fin T → ℕ, ∃ gcan : Fin T → Fin m → Fin 4,
      (a : ℝ)=IG.finiteLowerMass m T r q ∧
      (∀ t, H t≤a) ∧ (∀ t v, H t≤H v+1) ∧
      (∑ t, H t)=IG.layerIndex m T r*a ∧
      (∀ t c, Partitions.count (gcan t) c =
        (Canonical.categoryCount T (IG.lowSize m r) r
          (PBCanonical.igTotalMark m T r q a)
          (PBCanonical.igHighTotalMark m T r q a) t c : ℝ)) ∧
      (∀ t, (∑ i, (PBCanonical.canonicalSide gcan t i).val)=r) ∧
      GeneralCP.IGProfileFeasible m T r q (PBCanonical.canonicalSide gcan)
        (PBCanonical.canonicalCharge
          (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q))
          (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q)) gcan) ∧
      canonicalValue (r := r) (q := q) gcan allowed horizon ≤
        labeledPartialEnergy side (IG.sideSlope m T r) allowed horizon δ := by
  classical
  have hm0 : 0<m := by omega
  have hT0 : 0<T := by omega
  obtain ⟨a,H,ha,hHa,hbal,hsum,hbound,hreturn⟩ :=
    PBReturn.ig_profile_return_sum hT0 hr hrm side δ hside hseed
      allowed hallowed hh
  obtain ⟨gcan,π,e,hcount,hcat,_,hcharge,hCP⟩ :=
    PBCanonical.ig_balanced_quotient_cp_seed hm hT hr hrm hq ha H hbal hsum hbound
  have hoff (c : Fin 2) : PBEncoding.igOffset m T r q c =
      (if c=0 then IG.relaxedLowDegree m T r q
        else IG.relaxedHighDegree m T r q) := by
    fin_cases c <;> rfl
  have hcharge' : ∀ t (i : Fin (IG.lowSize m r) ⊕ Fin r),
      (PBCanonical.quotientProfileDegree (IG.lowSize m r) r a (H t) i : ℝ)-
        PBEncoding.igOffset m T r q (PBCanonical.labelSide i) =
      Canonical.categoryCharge
        (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q))
        (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q))
        (gcan (π t) (e t i)) := by
    intro t i
    rw [hoff]
    exact hcharge t i
  have hu : ∀ c, ∑ b, IG.sideSlope m T r b c=1 := by
    intro c
    simpa only [Fin.sum_univ_two] using IG.side_slopes_sum hT0 hr hrm c
  have hcat' : ∀ t (i : Fin (IG.lowSize m r) ⊕ Fin r),
      gcan (π t) (e t i) =
      PBCanonical.quotientCategory (IG.lowSize m r) r
        (PBCanonical.igTotalMark m T r q a)
        (PBCanonical.modeMark r
          (PBCanonical.degreeFloor (IG.relaxedHighDegree m T r q)) H t) i := by
    intro t i
    simpa only [PBCanonical.igTotalMark] using hcat t i
  have heq := PBCanonical.profile_identification_energy
    (fun t i => PBCanonical.quotientCategory (IG.lowSize m r) r
      (PBCanonical.igTotalMark m T r q a)
      (PBCanonical.modeMark r
        (PBCanonical.degreeFloor (IG.relaxedHighDegree m T r q)) H t) i)
    gcan π e hcat' PBCanonical.categorySide
    (Canonical.categoryCharge
      (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q))
      (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q)))
    (IG.sideSlope m T r) allowed hu hh hallowed
  have hqside :
      (fun t i => PBCanonical.categorySide
        (PBCanonical.quotientCategory (IG.lowSize m r) r
          (PBCanonical.igTotalMark m T r q a)
          (PBCanonical.modeMark r
            (PBCanonical.degreeFloor (IG.relaxedHighDegree m T r q)) H t) i)) =
      (fun (_ : Fin T) (i : Fin (IG.lowSize m r) ⊕ Fin r) =>
        PBCanonical.labelSide i) := by
    funext t i
    exact PBCanonical.category_side_quotient _ _ _ _ _
  have hqcharge :
      (fun t i => Canonical.categoryCharge
        (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q))
        (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q))
        (PBCanonical.quotientCategory (IG.lowSize m r) r
          (PBCanonical.igTotalMark m T r q a)
          (PBCanonical.modeMark r
            (PBCanonical.degreeFloor (IG.relaxedHighDegree m T r q)) H t) i)) =
      (fun t i => (PBCanonical.quotientProfileDegree (IG.lowSize m r) r a
        (H t) i : ℝ)-PBEncoding.igOffset m T r q (PBCanonical.labelSide i)) := by
    funext t i
    rw [← hcat' t i]
    exact (hcharge' t i).symm
  rw [hqside,hqcharge] at heq
  refine ⟨a,H,gcan,ha,hHa,hbal,hsum,?_,hCP.1,hCP.2,?_⟩
  · simpa only [PBCanonical.igTotalMark,PBCanonical.igHighTotalMark] using hcount
  · exact heq.le.trans hreturn

end DegreeSix.GeneralPopulation.PBGeneral

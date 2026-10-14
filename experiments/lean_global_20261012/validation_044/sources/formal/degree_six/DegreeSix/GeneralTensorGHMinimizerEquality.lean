import DegreeSix.GeneralTensorStrictChord
import DegreeSix.GeneralTensorGHMinimum

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

def rowHighGroupMass {m T : ℕ} (A : RealTensor m T)
    (high : Fin T → Fin m → Bool) (t : Fin T) : ℝ :=
  ∑ i, if high t i = true then margin A t i else 0

theorem row_scalar_coordinate_pos {m T : ℕ} (hm : 0 < m)
    (high : Fin T → Fin m → Bool) {z : ℝ} (hz : 0 < z) (t : Fin T) (i : Fin m) :
    0 < rowScalarPotential high z t i := by
  unfold rowScalarPotential scalarPotential
  exact div_pos (by split_ifs <;> positivity) (scalar_root_pos hm _ hz)

theorem evaluate_row_scalar {m T r : ℕ} (hm : 0 < m) (hT : 0 < T)
    (hrm : r ≤ m) (A : RealTensor m T) (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r) {z : ℝ} (hz : 0 < z) :
    evaluate A (rowScalarPotential high z) =
      (∑ e, A e*z^(rowHighCount high e)) / (((m-r : ℕ) : ℝ)+(r : ℝ)*z^T) := by
  unfold evaluate
  simp_rw [row_scalar_product hm hT hrm high hh hz, ← mul_div_assoc]
  exact (Finset.sum_div ..).symm

theorem chord_sum_exact {α : Type*} [Fintype α]
    (A : α → ℝ) (j : α → ℕ) (z : ℝ) (k : ℕ) :
    (∑ e, A e*layerChordAt z k (j e)) =
      (∑ e, A e)*z^k+((∑ e, A e*(j e : ℝ))-(k : ℝ)*(∑ e, A e))*(z^(k+1)-z^k) := by
  calc
    _ = ∑ e, (A e*z^k+(A e*(j e : ℝ)-(k : ℝ)*A e)*(z^(k+1)-z^k)) := by
      apply Finset.sum_congr rfl
      intro e _
      unfold layerChordAt
      ring
    _ = _ := by
      rw [Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.sum_mul,
        Finset.sum_sub_distrib, ← Finset.mul_sum]

theorem exists_row_high_groups {m T q r : ℕ} (hrm : r ≤ m)
    (A : RealTensor m T) (hints : ∀ t i, ∃ d : ℕ, margin A t i = (d : ℝ))
    (hmass : mass A = ((m*q+r : ℕ) : ℝ)) :
    ∃ high : Fin T → Fin m → Bool,
      (∀ t, highSize (high t) = r) ∧
      (∀ t, ((r*(q+1) : ℕ) : ℝ) ≤ rowHighGroupMass A high t) := by
  classical
  choose d hd using hints
  have hdsum (t : Fin T) : (∑ i, d t i)=m*q+r := by
    have hs := sum_margins A t
    simp_rw [hd] at hs
    rw [hmass] at hs
    exact_mod_cast hs
  choose s hsCard hsMass using (fun t => exists_high_subset hrm (d t) (hdsum t))
  let high : Fin T → Fin m → Bool := fun t i => decide (i ∈ s t)
  have hh : ∀ t, highSize (high t)=r := by
    intro t
    have hf : Finset.univ.filter (fun i : Fin m => high t i=true)=s t := by
      ext i
      simp [high]
    simpa only [highSize, hf] using hsCard t
  refine ⟨high, hh, ?_⟩
  intro t
  have he : rowHighGroupMass A high t = ∑ i ∈ s t, (d t i : ℝ) := by
    unfold rowHighGroupMass
    simp_rw [hd]
    simp [high]
  rw [he]
  exact_mod_cast hsMass t

/-- A tight true scalar test leaves neither excess high mass nor outer
    cells. The conclusion is derived from the equality, not assumed. -/
theorem tight_scalar_forces_structure {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r ≤ m)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (high : Fin T → Fin m → Bool) (hh : ∀ t, highSize (high t)=r)
    (H : ℝ) (hrows : ∀ t, H ≤ rowHighGroupMass A high t)
    (k : ℕ) (a b : ℝ) (hab : mass A=a+b)
    (hinc : (k : ℝ)*a+((k : ℝ)+1)*b=(T : ℝ)*H)
    {z : ℝ} (hz : 1 < z)
    (hvalue : norm A=(a*z^k+b*z^(k+1))/(((m-r : ℕ) : ℝ)+(r : ℝ)*z^T)) :
    (∀ t, rowHighGroupMass A high t=H) ∧
    (∀ e, rowHighCount high e ≠ k → rowHighCount high e ≠ k+1 → A e=0) ∧
    evaluate A (rowScalarPotential high z)=norm A := by
  classical
  let M : ℝ := ∑ e, A e*(rowHighCount high e : ℝ)
  let N : ℝ := a*z^k+b*z^(k+1)
  let D : ℝ := ((m-r : ℕ) : ℝ)+(r : ℝ)*z^T
  let G : ℝ := z^(k+1)-z^k
  have hD : 0 < D := by
    rw [show D=scalarDenominator (T := T) (high ⟨0,hT⟩) z from
      (row_scalar_denominator hrm high hh z ⟨0,hT⟩).symm]
    exact scalar_denominator_pos hm _ (by linarith)
  have hG : 0 < G := sub_pos.mpr (pow_lt_pow_right₀ hz (by omega))
  have hM : (T : ℝ)*H ≤ M := by
    change _ ≤ ∑ e, A e*(rowHighCount high e : ℝ)
    rw [row_high_moment hT A high]
    have hs := Finset.sum_le_sum (s := (Finset.univ : Finset (Fin T))) (fun t _ => hrows t)
    simpa only [rowHighGroupMass, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, nsmul_eq_mul] using hs
  have hChord : (∑ e, A e*layerChordAt z k (rowHighCount high e)) = N+(M-(T : ℝ)*H)*G := by
    rw [chord_sum_exact, ← mass, hab]
    change (a+b)*z^k+(M-(k : ℝ)*(a+b))*G=N+(M-(T : ℝ)*H)*G
    rw [← hinc]
    dsimp [N, G]
    ring
  have hle : (∑ e, A e*layerChordAt z k (rowHighCount high e)) ≤
      ∑ e, A e*z^(rowHighCount high e) :=
    Finset.sum_le_sum (fun e _ => mul_le_mul_of_nonneg_left
      (power_chord_lower hz.le k (rowHighCount high e)) (hA e))
  have hupper : (∑ e, A e*z^(rowHighCount high e)) ≤ N := by
    have ht := (div_le_iff₀ hD).mp (row_scalar_test_le_norm hm hT hrm A high hh
      (by linarith : 0 < z))
    have hv : N=norm A*D := (div_eq_iff (ne_of_gt hD)).mp hvalue.symm
    rwa [← hv] at ht
  have hMeq : M=(T : ℝ)*H := by
    rw [hChord] at hle
    nlinarith only [hle, hupper, hG, hM]
  have hChordEq : (∑ e, A e*layerChordAt z k (rowHighCount high e))=N := by
    rw [hChord, hMeq]
    ring
  have hPowEq : (∑ e, A e*z^(rowHighCount high e))=N :=
    le_antisymm hupper (by rw [← hChordEq]; exact hle)
  have hZero : (∑ e, A e*layerChordDefectAt z k (rowHighCount high e))=0 := by
    simp only [layerChordDefectAt, mul_sub, Finset.sum_sub_distrib]
    rw [hPowEq, hChordEq, sub_self]
  have hrowzero : (∑ t, (rowHighGroupMass A high t-H))=0 := by
    rw [Finset.sum_sub_distrib]
    have hs : (∑ t, rowHighGroupMass A high t)=M :=
      (row_high_moment hT A high).symm
    rw [hs, hMeq]
    simp
  refine ⟨?_, zero_chord_defect_forces_support A hA _ hz k hZero, ?_⟩
  · intro t
    have ht : rowHighGroupMass A high t-H ≤ 0 := by
      rw [← hrowzero]
      exact Finset.single_le_sum (fun s _ => sub_nonneg.mpr (hrows s)) (Finset.mem_univ t)
    linarith [hrows t]
  · rw [evaluate_row_scalar hm hT hrm A high hh (by linarith), hPowEq]
    exact hvalue.symm

/-- Every actual relaxed minimizer yields a positive scalar maximizer and
    exact groups/support in its original coordinates. -/
theorem all_relaxed_minimizers_scalar_structure {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q) (hr : 0 < r) (hrm : r < m)
    (A : RealTensor m T) (hA : A ∈ relaxedDomain m T q r)
    (hmin : norm A=relaxedMinimum m T q r) :
    ∃ (high : Fin T → Fin m → Bool) (z : ℝ),
      (∀ t, highSize (high t)=r) ∧ 1 < z ∧
      ghStationarity T (finiteGHK m T r q) (m-r) r
        (finiteGHA m T r q) (finiteGHB m T r q) z=0 ∧
      norm A=finiteGHScalar m T r q z ∧
      (∀ t, rowHighGroupMass A high t=((r*(q+1) : ℕ) : ℝ)) ∧
      (∀ e, rowHighCount high e ≠ finiteGHK m T r q →
        rowHighCount high e ≠ finiteGHK m T r q+1 → A e=0) ∧
      evaluate A (rowScalarPotential high z)=norm A := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  obtain ⟨hA0, hmass, hints⟩ := (relaxed_iff_integer_margins m T q r A).mp hA
  obtain ⟨high, hh, hrows⟩ := exists_row_high_groups hrm.le A hints hmass
  obtain ⟨z, B, _, _, heq, hz, hroot, hnorm, _⟩ := finite_gh_relaxed_minimum hm hT hq hr hrm
  have hvalue : norm A=finiteGHScalar m T r q z := hmin.trans (heq.trans hnorm)
  have hab : mass A=(finiteGHA m T r q : ℝ)+(finiteGHB m T r q : ℝ) := by
    rw [hmass]
    have hs := finite_gh_mass_sum (T := T) (r := r) hm0 (by omega : 0 < q)
    unfold finiteGHN at hs
    exact_mod_cast hs.symm
  have hinc : (finiteGHK m T r q : ℝ)*(finiteGHA m T r q : ℝ)+
      ((finiteGHK m T r q : ℝ)+1)*(finiteGHB m T r q : ℝ)=
        (T : ℝ)*((r*(q+1) : ℕ) : ℝ) := by
    have hs := finite_gh_high_incidence (T := T) (r := r) hm0 (by omega : 0 < q)
    unfold finiteGHH at hs
    exact_mod_cast hs
  obtain ⟨hrowsEq, hsupport, heval⟩ := tight_scalar_forces_structure hm0 hT0 hrm.le A hA0
    high hh ((r*(q+1) : ℕ) : ℝ) hrows (finiteGHK m T r q)
    (finiteGHA m T r q : ℝ) (finiteGHB m T r q : ℝ) hab hinc hz hvalue
  exact ⟨high, z, hh, hz, by simpa only [DegreeSix.GeneralPopulation.IG.lowSize] using hroot,
    hvalue, hrowsEq, hsupport, heval⟩

end DegreeSix.GeneralTensor

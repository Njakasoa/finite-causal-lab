import DegreeSix.SwitchedTwoUseSame
import DegreeSix.SwitchedTwoUseMixed
import DegreeSix.SwitchedTwoUseTV

/-! Physical ternary stochastic kernels for two uses. In a same-edge mode
two active registers have four possible observations and the idle register
has one. In a crossed mode the two end registers have two observations each
and the central register has four. Local draws are conditionally independent. -/

set_option autoImplicit false
noncomputable section
namespace DegreeSix.SwitchedTwoUseCertified

open SwitchedTwoUseTV
open scoped BigOperators

structure Prob where
  val : Row
  nn : ∀ i, 0 ≤ val i
  norm : score val = 1

private theorem sum3 (f : Row) : ∑ i, f i = f 0 + (f 1 + f 2) := by
  rw [show (Finset.univ : Finset (Fin 3)) = {0,1,2} by decide]
  simp

private theorem cases3 (i : Fin 3) : i = 0 ∨ i = 1 ∨ i = 2 := by decide +revert

private theorem Prob.other {i j : Fin 3} (p : Prob) (h : j ≠ i) :
    p.val j ≤ 1 - p.val i := by
  have hu := p.norm
  rw [score, sum3] at hu
  rcases cases3 i with rfl | rfl | rfl <;> rcases cases3 j with rfl | rfl | rfl <;>
    first | exact (h rfl).elim | linarith [p.nn 0, p.nn 1, p.nn 2]

private theorem Prob.le (p : Prob) (i : Fin 3) : p.val i ≤ 1 := by
  have h := p.norm
  rw [score, sum3] at h
  rcases cases3 i with rfl | rfl | rfl <;> linarith [p.nn 0, p.nn 1, p.nn 2]

structure Atom where
  left : Prob
  right : Prob
  middle : Prob

private def primary (s : Atom) (i : Fin 3) : ℝ :=
  s.left.val i * s.right.val i * s.middle.val i

private def secondary (s : Atom) (i : Fin 3) : ℝ :=
  (1-s.left.val i) * (1-s.right.val i) * (1-s.middle.val i)

private theorem collapsed (s : Atom) (i : Fin 3) :
    score (primary s) - primary s i ≤ secondary s i := by
  let h := (1 - s.right.val i) * (1 - s.middle.val i)
  have point (j : Fin 3) (hj : j ≠ i) : primary s j ≤ s.left.val j * h := by
    have h' := mul_le_mul (s.right.other hj) (s.middle.other hj) (s.middle.nn j)
      (sub_nonneg.mpr (s.right.le i))
    exact (mul_assoc _ _ _).le.trans (mul_le_mul_of_nonneg_left h' (s.left.nn j))
  have he := Finset.sum_le_sum (s := Finset.univ.erase i)
    (fun j hj => point j (Finset.ne_of_mem_erase hj))
  rw [← Finset.sum_mul] at he
  have hl := Finset.sum_erase_add (s := Finset.univ) (f := s.left.val) (Finset.mem_univ i)
  have hp := Finset.sum_erase_add (s := Finset.univ) (f := primary s) (Finset.mem_univ i)
  have hn := s.left.norm
  change (∑ j, s.left.val j) = 1 at hn
  rw [show ∑ j ∈ Finset.univ.erase i, s.left.val j = 1 - s.left.val i by linarith] at he
  unfold secondary
  rw [mul_assoc]
  change (∑ j, primary s j) - primary s i ≤ (1-s.left.val i)*h
  linarith

inductive Mode where
  | same (active center : Fin 4 → Prob) (idle : Prob)
  | crossed (left right : Fin 2 → Prob) (center : Fin 2 → Fin 2 → Prob)

private def avg (u v w z : ℝ) : ℝ := (u+v+w+z)/4

private def pool (m : Mode) (f : Atom → ℝ) : ℝ :=
  match m with
  | .same p h c => avg (f ⟨p 0,c,h 0⟩) (f ⟨p 1,c,h 1⟩) (f ⟨p 2,c,h 2⟩) (f ⟨p 3,c,h 3⟩)
  | .crossed p q h => avg (f ⟨p 0,q 0,h 0 0⟩) (f ⟨p 0,q 1,h 0 1⟩)
                           (f ⟨p 1,q 0,h 1 0⟩) (f ⟨p 1,q 1,h 1 1⟩)

def diagonal (m : Mode) (i : Fin 3) : ℝ := pool m (fun s => primary s i)
private def leftMarg (m : Mode) (i : Fin 3) : ℝ := pool m (fun s => s.left.val i)
private def rightMarg (m : Mode) (i : Fin 3) : ℝ := pool m (fun s => s.right.val i)

private theorem pool_le (m : Mode) {f g : Atom → ℝ} (h : ∀ s, f s ≤ g s) :
    pool m f ≤ pool m g := by
  cases m with
  | same p h' c =>
    unfold pool avg
    linarith only [h ⟨p 0,c,h' 0⟩,h ⟨p 1,c,h' 1⟩,h ⟨p 2,c,h' 2⟩,h ⟨p 3,c,h' 3⟩]
  | crossed p q h' =>
    unfold pool avg
    linarith only [h ⟨p 0,q 0,h' 0 0⟩,h ⟨p 0,q 1,h' 0 1⟩,
      h ⟨p 1,q 0,h' 1 0⟩,h ⟨p 1,q 1,h' 1 1⟩]

private theorem pool_const (m : Mode) (c : ℝ) : pool m (fun _ => c) = c := by
  cases m <;> unfold pool avg <;> ring

private theorem pool_score (m : Mode) (f : Atom → Row) :
    score (fun i => pool m (fun s => f s i)) = pool m (fun s => score (f s)) := by
  cases m <;> simp only [score,sum3,pool,avg] <;> ring

private theorem pool_sub (m : Mode) (f g : Atom → ℝ) :
    pool m (fun s => f s - g s) = pool m f - pool m g := by
  cases m <;> unfold pool avg <;> ring

private theorem other_agreements (m : Mode) (i : Fin 3) :
    score (diagonal m) - diagonal m i ≤ pool m (fun s => secondary s i) := by
  have h := pool_le m (fun s => collapsed s i)
  rw [pool_sub] at h
  unfold diagonal
  rw [pool_score]
  exact h

private theorem marginal_norm (m : Mode) (e : Atom → Prob) :
    score (fun i => pool m (fun s => (e s).val i)) = 1 := by
  rw [pool_score]
  simpa only [Prob.norm] using pool_const m 1

private theorem pool_nn (m : Mode) {f : Atom → ℝ} (hf : ∀ s, 0 ≤ f s) : 0 ≤ pool m f := by
  have h := pool_le m (f := fun _ => 0) hf
  rwa [pool_const] at h

private theorem endpoint_product (m : Mode) (i : Fin 3) :
    diagonal m i ≤ leftMarg m i * rightMarg m i := by
  have h := pool_le m (fun s : Atom => mul_le_of_le_one_right
    (mul_nonneg (s.left.nn i) (s.right.nn i)) (s.middle.le i))
  change pool m (fun s => s.left.val i * s.right.val i * s.middle.val i) ≤ _
  refine h.trans (le_of_eq ?_)
  cases m <;> simp only [pool,avg,leftMarg,rightMarg] <;> ring

private theorem majorities (m : Mode) (i : Fin 3) (hscore : 1/2 < score (diagonal m))
    (hi : 1 < leftMarg m i + rightMarg m i) :
    1/2 ≤ leftMarg m i ∧ 1/2 ≤ rightMarg m i := by
  let x := leftMarg m
  let y := rightMarg m
  have hx (j) : 0 ≤ x j := pool_nn m (fun s => s.left.nn j)
  have hy (j) : 0 ≤ y j := pool_nn m (fun s => s.right.nn j)
  have hxnorm : score x = 1 := marginal_norm m Atom.left
  have hynorm : score y = 1 := marginal_norm m Atom.right
  let yp : Prob := ⟨y,hy,hynorm⟩
  have h (j : Fin 3) (hj : j ∈ Finset.univ.erase i) :
      diagonal m j ≤ x j * (1-y i) :=
    (endpoint_product m j).trans (mul_le_mul_of_nonneg_left
      (yp.other (Finset.ne_of_mem_erase hj)) (hx j))
  have he := Finset.sum_le_sum h
  rw [← Finset.sum_mul] at he
  have hl := Finset.sum_erase_add (s := Finset.univ) (f := x) (Finset.mem_univ i)
  have hd := Finset.sum_erase_add (s := Finset.univ) (f := diagonal m) (Finset.mem_univ i)
  change (∑ j, x j) = 1 at hxnorm
  change 1/2 < ∑ j, diagonal m j at hscore
  rw [show ∑ j ∈ Finset.univ.erase i, x j = 1-x i by linarith] at he
  have hp : 1/2 < x i * y i + (1-x i)*(1-y i) := by linarith [endpoint_product m i]
  change 1 < x i + y i at hi
  change 1/2 ≤ x i ∧ 1/2 ≤ y i
  constructor
  · by_contra! h
    have hy' : 0 ≤ y i - 1/2 := by linarith
    nlinarith [mul_nonpos_of_nonpos_of_nonneg (show x i - 1/2 ≤ 0 by linarith) hy']
  · by_contra! h
    have hx' : 0 ≤ x i - 1/2 := by linarith
    nlinarith [mul_nonpos_of_nonneg_of_nonpos hx' (show y i - 1/2 ≤ 0 by linarith)]

private theorem local_envelope (m : Mode) (i : Fin 3)
    (hs : 73/144 < score (diagonal m)) (hi : 1 < leftMarg m i + rightMarg m i) :
    96*(score (diagonal m)-diagonal m i) ≤ 25*(1-diagonal m i) := by
  have hm := majorities m i (by linarith) hi
  have hr := other_agreements m i
  cases m with
  | same p w c =>
    have hc : (1/2:ℝ) ≤ c.val i := by
      have hc0 := hm.2
      change 1/2 ≤ (c.val i+c.val i+c.val i+c.val i)/4 at hc0
      linarith
    let P := fun s => (p s).val i
    let W := fun s => (w s).val i
    let a := c.val i * SwitchedTwoUseSame.agreement P W
    let b := (1-c.val i) * SwitchedTwoUseSame.agreement (fun s => 1-P s) (fun s => 1-W s)
    have ha : diagonal (.same p w c) i = a := by
      simp only [diagonal,pool,avg,primary,a,P,W,SwitchedTwoUseSame.agreement]
      ring
    have hb : pool (.same p w c) (fun s => secondary s i) = b := by
      simp only [pool,avg,secondary,b,P,W,SwitchedTwoUseSame.agreement]
      ring
    rw [ha,hb] at hr
    have h := SwitchedTwoUseSame.same_mode_affine P W
      (fun s => ⟨(p s).nn i,(p s).le i⟩) (fun s => ⟨(w s).nn i,(w s).le i⟩)
      ⟨hc,c.le i⟩
    change 73/144 < a+b → 96*b ≤ 25*(1-a) at h
    rw [ha]
    linarith [h (by linarith)]
  | crossed p q w =>
    let P := fun s => (p s).val i
    let Q := fun s => (q s).val i
    let W := fun s t => (w s t).val i
    have hd : diagonal (.crossed p q w) i = SwitchedTwoUseMixed.primaryMass P Q W := rfl
    have hb : pool (.crossed p q w) (fun s => secondary s i) =
        SwitchedTwoUseMixed.secondaryMass P Q W := rfl
    have hp : 1 ≤ P 0 + P 1 := by
      have hx := hm.1
      change 1/2 ≤ (P 0 + P 0 + P 1 + P 1)/4 at hx
      linarith
    have hq : 1 ≤ Q 0 + Q 1 := by
      have hx := hm.2
      change 1/2 ≤ (Q 0 + Q 1 + Q 0 + Q 1)/4 at hx
      linarith
    have h := SwitchedTwoUseMixed.mixed_mode_bound P Q W
      (fun s => ⟨(p s).nn i,(p s).le i⟩) (fun s => ⟨(q s).nn i,(q s).le i⟩)
      (fun s t => ⟨(w s t).nn i,(w s t).le i⟩) hp hq _ _ hd.le (hb ▸ hr)
    rcases h with h | h <;> linarith

/-- The bound holds for arbitrary local ternary kernels on each mode. The
actual schedule LL, LR, RL, RR is a special case of the mode family. -/
theorem all_kernels_lower (kernel : Fin 4 → Mode) :
    71/576 ≤ error (fun m => diagonal (kernel m)) := by
  apply bound_from_endpoint_marginals _ (fun m => leftMarg (kernel m)) (fun m => rightMarg (kernel m))
  · intro m i
    exact pool_nn _ (fun s => mul_nonneg (mul_nonneg (s.left.nn i) (s.right.nn i)) (s.middle.nn i))
  · intro m
    have h := pool_le (kernel m) (fun s : Atom =>
      show score (primary s) ≤ 1 by
        calc score (primary s) ≤ score s.left.val := Finset.sum_le_sum
              (fun i _ => (mul_le_of_le_one_right (mul_nonneg (s.left.nn i) (s.right.nn i))
                (s.middle.le i)).trans (mul_le_of_le_one_right (s.left.nn i) (s.right.le i)))
          _ = 1 := s.left.norm)
    rw [pool_const] at h
    unfold diagonal
    rwa [pool_score]
  · exact fun m i => pool_nn _ (fun s => s.left.nn i)
  · exact fun m i => pool_nn _ (fun s => s.right.nn i)
  · exact fun m => marginal_norm _ Atom.left
  · exact fun m => marginal_norm _ Atom.right
  · exact fun m => endpoint_product _
  · exact fun m => local_envelope _

private def fixed (k : Fin 3) : Prob :=
  ⟨fun i => if i = k then 1 else 0, fun i => by split <;> norm_num, by simp [score]⟩

private def biased : Prob :=
  ⟨fun i => if i = 0 then 1/6 else if i = 1 then 5/6 else 0,
    fun i => by rcases cases3 i with rfl | rfl | rfl <;> norm_num,
    by norm_num [score,sum3]⟩

/-- LL outputs 0, LR uses two independent private coins on endpoint bit 1,
RL outputs 2 and RR outputs 1. The center sees both bits in LR. -/
def protocol (m : Fin 4) : Mode :=
  if m = 0 then .same (fun _ => fixed 0) (fun _ => fixed 0) (fixed 0)
  else if m = 1 then
    let endpoint := fun s : Fin 2 => if s = 0 then fixed 0 else biased
    .crossed endpoint endpoint (fun s t => if s = 1 ∧ t = 1 then fixed 1 else fixed 0)
  else if m = 2 then .crossed (fun _ => fixed 2) (fun _ => fixed 2) (fun _ _ => fixed 2)
  else .same (fun _ => fixed 1) (fun _ => fixed 1) (fixed 1)

theorem protocol_diagonal : (fun m => diagonal (protocol m)) = protocolDiagonal := by
  funext m i
  have cases4 (k : Fin 4) : k = 0 ∨ k = 1 ∨ k = 2 ∨ k = 3 := by decide +revert
  rcases cases4 m with rfl | rfl | rfl | rfl <;> rcases cases3 i with rfl | rfl | rfl <;>
    norm_num [protocolDiagonal,protocol,diagonal,pool,avg,primary,fixed,biased]

theorem attained_minimum :
    (∀ kernel : Fin 4 → Mode, 71/576 ≤ error (fun m => diagonal (kernel m))) ∧
      error (fun m => diagonal (protocol m)) = 71/576 :=
  ⟨all_kernels_lower, protocol_diagonal ▸ protocol_error⟩

end DegreeSix.SwitchedTwoUseCertified

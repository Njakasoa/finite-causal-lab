import DegreeSix.TensorInverseCubeLimits

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators
universe u v w

/-- A finite real probability law. Non-negativity and normalization are
    data checked by Lean, not assumptions left to a floating solver. -/
structure Distribution (α : Type u) [Fintype α] where
  weight : α → ℝ
  nonnegative : ∀ a, 0 ≤ weight a
  normalized : ∑ a, weight a=1

instance {α : Type u} [Fintype α] : CoeFun (Distribution α) (fun _ => α → ℝ) :=
  ⟨Distribution.weight⟩

variable {α : Type u} {β : Type v} {γ : Type w}
variable [Fintype α] [Fintype β] [Fintype γ]

@[ext]
theorem distribution_ext {d e : Distribution α} (h : ∀ a, d a=e a) : d=e := by
  cases d with
  | mk f hf hn =>
    cases e with
    | mk g hg hm =>
      have he : f=g := funext h
      cases he
      rfl

/-- One fresh draw from the displayed law. Composition below multiplies
    the displayed conditional probabilities; it carries no hidden seed. -/
def pure (a : α) : Distribution α := by
  classical
  exact ⟨fun x => if x=a then 1 else 0,
    fun x => by split <;> norm_num,by simp⟩

def bind (d : Distribution α) (k : α → Distribution β) : Distribution β :=
  ⟨fun b => ∑ a, d a*k a b,
    fun b => Finset.sum_nonneg (fun a _ => mul_nonneg (d.nonnegative a) ((k a).nonnegative b)),
    by
      rw [Finset.sum_comm]
      simp only [← Finset.mul_sum,Distribution.normalized,mul_one]
      exact d.normalized⟩

def map (f : α → β) (d : Distribution α) : Distribution β := bind d (fun a => pure (f a))

theorem distribution_weight_le_one (d : Distribution α) (a : α) : d a ≤ 1 := by
  rw [← d.normalized]
  exact Finset.single_le_sum (fun x _ => d.nonnegative x) (Finset.mem_univ a)

@[simp]
theorem pure_bind (a : α) (k : α → Distribution β) : bind (pure a) k=k a := by
  classical
  apply distribution_ext
  intro b
  simp [bind,pure]

@[simp]
theorem bind_pure (d : Distribution α) : bind d pure=d := by
  classical
  apply distribution_ext
  intro a
  simp [bind,pure,eq_comm]

@[simp]
theorem map_pure (f : α → β) (a : α) : map f (pure a)=pure (f a) := by
  exact pure_bind a _

/-- Reassociation changes only the order of finite sums. -/
theorem bind_assoc (d : Distribution α) (k : α → Distribution β) (h : β → Distribution γ) :
    bind (bind d k) h=bind d (fun a => bind (k a) h) := by
  apply distribution_ext
  intro c
  simp only [bind,Finset.sum_mul,Finset.mul_sum,mul_assoc]
  rw [Finset.sum_comm]

/-- Total variation of the complete finite observable transcript. -/
def tv (d e : Distribution α) : ℝ := (∑ a, |d a-e a|)/2

theorem tv_nonnegative (d e : Distribution α) : 0 ≤ tv d e := by
  exact div_nonneg (Finset.sum_nonneg (fun a _ => abs_nonneg _)) (by norm_num)

theorem tv_le_one (d e : Distribution α) : tv d e ≤ 1 := by
  have hb : (∑ a, |d a-e a|) ≤ ∑ a, (d a+e a) := by
    apply Finset.sum_le_sum
    intro a _
    exact (abs_sub_le _ _).trans (by rw [abs_of_nonneg (d.nonnegative a),abs_of_nonneg (e.nonnegative a)])
  rw [Finset.sum_add_distrib,d.normalized,e.normalized] at hb
  unfold tv
  linarith

/-- A deterministic ideal transcript has TV error one minus its actual
    probability. No claim is made here that a randomized ideal is a point. -/
theorem tv_pure (d : Distribution α) (a : α) : tv d (pure a)=1-d a := by
  classical
  have hs : (∑ x ∈ Finset.univ.erase a, d x)+d a=1 := by
    simpa using (Finset.sum_erase_add (s := Finset.univ) (f := fun x => d x) (Finset.mem_univ a)).trans d.normalized
  have he : (∑ x, |d x-pure a x|)=(∑ x ∈ Finset.univ.erase a, d x)+(1-d a) := by
    rw [← Finset.sum_erase_add (s := Finset.univ) (f := fun x => |d x-pure a x|) (Finset.mem_univ a)]
    congr 1
    · apply Finset.sum_congr rfl
      intro x hx
      have hxa : x ≠ a := (Finset.mem_erase.mp hx).1
      simp only [pure,hxa,ite_false,sub_zero,abs_of_nonneg (d.nonnegative x)]
    · simp only [pure,ite_true]
      rw [abs_of_nonpos (sub_nonpos.mpr (distribution_weight_le_one d a))]
      ring
  unfold tv
  rw [he]
  linarith

/-- Mixing preparations uses the same simulator and policy for each
    preparation. A common per-label TV bound survives every mixture. -/
theorem tv_common_mixture_bound (ρ : Distribution α) (F G : α → Distribution β)
    {R : ℝ} (hR : ∀ a, tv (F a) (G a) ≤ R) : tv (bind ρ F) (bind ρ G) ≤ R := by
  have hcell (b : β) : |bind ρ F b-bind ρ G b| ≤ ∑ a, ρ a*|F a b-G a b| := by
    simp only [bind,← Finset.sum_sub_distrib,← mul_sub]
    calc
      |∑ a, ρ a*(F a b-G a b)| ≤ ∑ a, |ρ a*(F a b-G a b)| := Finset.abs_sum_le_sum_abs _ _
      _ = _ := by simp only [abs_mul,abs_of_nonneg (ρ.nonnegative _)]
  have hs := Finset.sum_le_sum (fun b (_ : b ∈ Finset.univ) => hcell b)
  rw [Finset.sum_comm] at hs
  have hr : (∑ a, ρ a*(∑ b, |F a b-G a b|)) ≤ 2*R := by
    calc
      _ ≤ ∑ a, ρ a*(2*R) := by
        apply Finset.sum_le_sum
        intro a _
        apply mul_le_mul_of_nonneg_left _ (ρ.nonnegative a)
        have hh := hR a
        unfold tv at hh
        linarith
      _ = 2*R := by rw [← Finset.sum_mul,ρ.normalized,one_mul]
  simp only [← Finset.mul_sum] at hs
  unfold tv
  linarith

end DegreeSix.Causal

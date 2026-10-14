import DegreeSix.GeneralTensorGHIntegerDomain
import DegreeSix.TensorMinima
import Mathlib.Algebra.BigOperators.Fin

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- The same three temporal coordinates, represented as a function or as
    the historical nested triple. No symmetry quotient is taken. -/
def d6CellEquiv : Cell 16 3 ≃ DegreeSix.Tensor.Cell where
  toFun e := (e 0,e 1,e 2)
  invFun e := ![e.1,e.2.1,e.2.2]
  left_inv e := by funext t; fin_cases t <;> rfl
  right_inv e := rfl

def toD6Tensor {R : Type*} (A : Cell 16 3 → R) : DegreeSix.Tensor.Cell → R :=
  fun e => A (d6CellEquiv.symm e)

def fromD6Tensor {R : Type*} (A : DegreeSix.Tensor.Cell → R) : Cell 16 3 → R :=
  fun e => A (d6CellEquiv e)

theorem to_from_d6_tensor {R : Type*} (A : DegreeSix.Tensor.Cell → R) :
    toD6Tensor (fromD6Tensor A)=A := by
  funext e
  simp [toD6Tensor,fromD6Tensor]

theorem from_to_d6_tensor {R : Type*} (A : Cell 16 3 → R) :
    fromD6Tensor (toD6Tensor A)=A := by
  funext e
  simp [toD6Tensor,fromD6Tensor]

def d6TensorEquiv (R : Type*) : (Cell 16 3 → R) ≃ (DegreeSix.Tensor.Cell → R) :=
  ⟨toD6Tensor,fromD6Tensor,from_to_d6_tensor,to_from_d6_tensor⟩

theorem d6_sum_identification {R : Type*} [AddCommMonoid R] (A : Cell 16 3 → R) :
    (∑ e, A e)=∑ e, toD6Tensor A e :=
  (d6CellEquiv.symm.sum_comp A).symm

/-- The independent nonnegative l3 domains coincide, including boundary
    points; this is not a comparison to a diagonal symmetric domain. -/
theorem d6_unit_domain_identification :
    unitDomain 16 3=DegreeSix.Tensor.unitDomain := rfl

theorem d6_evaluate_identification (A : RealTensor 16 3) (p : Potential 16 3) :
    evaluate A p=DegreeSix.Tensor.evaluate (toD6Tensor A) p := by
  unfold evaluate DegreeSix.Tensor.evaluate
  rw [d6_sum_identification]
  apply Finset.sum_congr rfl
  intro e _
  change A (d6CellEquiv.symm e) * (∏ t, p t (d6CellEquiv.symm e t))=
    A (d6CellEquiv.symm e) * (p 0 e.1*p 1 e.2.1*p 2 e.2.2)
  rw [Fin.prod_univ_three]
  rfl

/-- Equality of the true suprema, for arbitrary signed arrays as well. -/
theorem d6_norm_identification (A : RealTensor 16 3) :
    norm A=DegreeSix.Tensor.norm (toD6Tensor A) := by
  have he : evaluate A=DegreeSix.Tensor.evaluate (toD6Tensor A) :=
    funext (d6_evaluate_identification A)
  rw [norm,DegreeSix.Tensor.norm,he,d6_unit_domain_identification]

theorem d6_integer_to_real_identification (A : IntegerTensor 16 3) :
    toD6Tensor (integerToReal A)=DegreeSix.Tensor.castTensor (toD6Tensor A) := rfl

theorem d6_integer_norm_identification (A : IntegerTensor 16 3) :
    norm (integerToReal A)=DegreeSix.Tensor.norm (DegreeSix.Tensor.castTensor (toD6Tensor A)) :=
  d6_norm_identification (integerToReal A)

/-- Both integer domains impose only natural cells and the same mass.
    No balance, profile, layer, or large-q assumption is added. -/
theorem d6_integer_domain_identification (q : ℕ) (A : IntegerTensor 16 3) :
    A ∈ integerDomain 16 3 q 10 ↔ toD6Tensor A ∈ DegreeSix.Tensor.integerDomain q := by
  change (∑ e, A e)=16*q+10 ↔ (∑ e, toD6Tensor A e)=16*q+10
  rw [d6_sum_identification]

theorem d6_integer_value_set_identification (q : ℕ) :
    ((fun A : IntegerTensor 16 3 => norm (integerToReal A)) '' integerDomain 16 3 q 10)=
      ((fun A => DegreeSix.Tensor.norm (DegreeSix.Tensor.castTensor A)) ''
        DegreeSix.Tensor.integerDomain q) := by
  ext r
  constructor
  · rintro ⟨A,hA,rfl⟩
    exact ⟨toD6Tensor A,(d6_integer_domain_identification q A).mp hA,
      (d6_integer_norm_identification A).symm⟩
  · rintro ⟨A,hA,rfl⟩
    refine ⟨fromD6Tensor A,?_,?_⟩
    · rw [d6_integer_domain_identification,to_from_d6_tensor]
      exact hA
    · change norm (integerToReal (fromD6Tensor A))=DegreeSix.Tensor.norm (DegreeSix.Tensor.castTensor A)
      rw [d6_integer_norm_identification,to_from_d6_tensor]

/-- The genuine minima over all natural tensors agree for every q. -/
theorem d6_integer_minimum_identification (q : ℕ) :
    integerMinimum 16 3 q 10=DegreeSix.Tensor.integerMinimum q := by
  unfold integerMinimum DegreeSix.Tensor.integerMinimum
  rw [d6_integer_value_set_identification]

end DegreeSix.GeneralTensor

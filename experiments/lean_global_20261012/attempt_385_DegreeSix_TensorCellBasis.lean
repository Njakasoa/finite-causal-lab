import DegreeSix.TensorDomains

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Classical
open DegreeSix.Coupling

def cellBasis (e : Cell) : Potential := fun r i => if i=coordinate e r then 1 else 0

theorem cell_basis_mem (e : Cell) : cellBasis e∈unitDomain := by
  constructor
  · intro r i; unfold cellBasis; split <;> norm_num
  · intro r; simp [cellBasis,ite_pow]

theorem evaluate_cell_basis (A : RealTensor) (e : Cell) : evaluate A (cellBasis e)=A e := by
  rcases e with ⟨i,j,k⟩
  simp [evaluate,cellBasis,coordinate,Fintype.sum_prod_type,mul_ite,ite_mul]

theorem cell_le_norm (A : RealTensor) (e : Cell) : A e ≤ norm A := by
  simpa only [evaluate_cell_basis] using evaluate_le_norm A (cell_basis_mem e)

theorem norm_positive_of_cell (A : RealTensor) (e : Cell) (he : 0 < A e) : 0 < norm A :=
  he.trans_le (cell_le_norm A e)

theorem unit_mode_positive_coordinate (p : Potential) (hp : p∈unitDomain) (r : Fin 3) :
    ∃ i, 0 < p r i := by
  by_contra h
  push Not at h
  have hz (i : Labels) : p r i=0 := le_antisymm (h i) (hp.1 r i)
  have hh := hp.2 r
  simp only [hz,zero_pow (by decide : (3 : ℕ) ≠ 0),Finset.sum_const_zero] at hh
  norm_num at hh

end DegreeSix.Tensor

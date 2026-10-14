import DegreeSix.GeneralTensorMarginBalancing
import DegreeSix.GeneralTensorCenteredProfileLattice
import DegreeSix.GeneralTensorIGRecovery

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- Independent changes of labels act on the high sets in every mode. -/
def relabelHigh {m T : ℕ} (σ : Fin T → Equiv.Perm (Fin m))
    (high : Fin T → Fin m → Bool) : Fin T → Fin m → Bool :=
  fun t i => high t (σ t i)

/-- The same cell bijection acts on natural tensors, without changing entries. -/
def permuteIntegerTensor {m T : ℕ} (σ : Fin T → Equiv.Perm (Fin m))
    (A : IntegerTensor m T) : IntegerTensor m T :=
  fun e => A (cellRelabel σ e)

@[simp] theorem cell_relabel_apply {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (e : Cell m T) (t : Fin T) :
    cellRelabel σ e t = σ t (e t) := rfl

@[simp] theorem relabel_high_inverse {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (high : Fin T → Fin m → Bool) :
    relabelHigh (fun t => (σ t).symm) (relabelHigh σ high) = high := by
  funext t i
  simp [relabelHigh]

@[simp] theorem relabel_high_inverse_right {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (high : Fin T → Fin m → Bool) :
    relabelHigh σ (relabelHigh (fun t => (σ t).symm) high) = high := by
  funext t i
  simp [relabelHigh]

@[simp] theorem relabel_potential_inverse {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (x : Potential m T) :
    relabelPotential (fun t => (σ t).symm) (relabelPotential σ x) = x := by
  funext t i
  simp [relabelPotential]

@[simp] theorem relabel_potential_inverse_right {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (x : Potential m T) :
    relabelPotential σ (relabelPotential (fun t => (σ t).symm) x) = x := by
  funext t i
  simp [relabelPotential]

@[simp] theorem permute_tensor_inverse {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (A : RealTensor m T) :
    permuteTensor (fun t => (σ t).symm) (permuteTensor σ A) = A := by
  funext e
  unfold permuteTensor
  congr 1
  funext t
  simp

@[simp] theorem permute_tensor_inverse_right {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (A : RealTensor m T) :
    permuteTensor σ (permuteTensor (fun t => (σ t).symm) A) = A := by
  funext e
  unfold permuteTensor
  congr 1
  funext t
  simp

@[simp] theorem permute_integer_tensor_inverse {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (A : IntegerTensor m T) :
    permuteIntegerTensor (fun t => (σ t).symm) (permuteIntegerTensor σ A) = A := by
  funext e
  unfold permuteIntegerTensor
  congr 1
  funext t
  simp

@[simp] theorem permute_integer_tensor_inverse_right {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (A : IntegerTensor m T) :
    permuteIntegerTensor σ (permuteIntegerTensor (fun t => (σ t).symm) A) = A := by
  funext e
  unfold permuteIntegerTensor
  congr 1
  funext t
  simp

@[simp] theorem integer_to_real_permute {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (A : IntegerTensor m T) :
    integerToReal (permuteIntegerTensor σ A) = permuteTensor σ (integerToReal A) := rfl

/-- High-count layers transform through the existing cell bijection. -/
theorem row_high_count_relabel {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (high : Fin T → Fin m → Bool)
    (e : Cell m T) :
    rowHighCount (relabelHigh σ high) e = rowHighCount high (cellRelabel σ e) := rfl

theorem high_size_relabel {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (high : Fin T → Fin m → Bool) (t : Fin T) :
    highSize (relabelHigh σ high t) = highSize (high t) := by
  unfold highSize
  apply Finset.card_bijective (σ t) (σ t).bijective
  intro i
  constructor
  · intro hi
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, (Finset.mem_filter.mp hi).2⟩
  · intro hi
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, (Finset.mem_filter.mp hi).2⟩

theorem natural_mass_permute {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (A : IntegerTensor m T) :
    (∑ e, permuteIntegerTensor σ A e) = ∑ e, A e := by
  exact Equiv.sum_comp (cellRelabel σ) A

theorem natural_margin_permute {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (A : IntegerTensor m T)
    (t : Fin T) (i : Fin m) :
    naturalMargin (permuteIntegerTensor σ A) t i = naturalMargin A t (σ t i) := by
  unfold naturalMargin permuteIntegerTensor
  calc
    (∑ e, if e t = i then A (cellRelabel σ e) else 0) =
        ∑ e, if (cellRelabel σ e) t = σ t i then A (cellRelabel σ e) else 0 := by
      apply Finset.sum_congr rfl
      intro e _
      simp
    _ = _ := Equiv.sum_comp (cellRelabel σ)
      (fun e => if e t = σ t i then A e else 0)

theorem row_layer_mass_permute {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (A : RealTensor m T)
    (high : Fin T → Fin m → Bool) (j : ℕ) :
    rowLayerMass (permuteTensor σ A) (relabelHigh σ high) j = rowLayerMass A high j := by
  unfold rowLayerMass permuteTensor
  simp_rw [row_high_count_relabel]
  exact Equiv.sum_comp (cellRelabel σ)
    (fun e => if rowHighCount high e = j then A e else 0)

theorem row_layer_margin_permute {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (A : RealTensor m T)
    (high : Fin T → Fin m → Bool) (j : ℕ) (t : Fin T) (i : Fin m) :
    rowLayerMargin (permuteTensor σ A) (relabelHigh σ high) j t i =
      rowLayerMargin A high j t (σ t i) := by
  unfold rowLayerMargin permuteTensor
  simp_rw [row_high_count_relabel]
  calc
    (∑ e, if rowHighCount high (cellRelabel σ e) = j then
      (if e t = i then A (cellRelabel σ e) else 0) else 0) =
        ∑ e, if rowHighCount high (cellRelabel σ e) = j then
          (if (cellRelabel σ e) t = σ t i then A (cellRelabel σ e) else 0) else 0 := by
      apply Finset.sum_congr rfl
      intro e _
      simp
    _ = _ := Equiv.sum_comp (cellRelabel σ)
      (fun e => if rowHighCount high e = j then (if e t = σ t i then A e else 0) else 0)

theorem natural_row_layer_margin_permute {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (A : IntegerTensor m T)
    (high : Fin T → Fin m → Bool) (j : ℕ) (t : Fin T) (i : Fin m) :
    naturalRowLayerMargin (permuteIntegerTensor σ A) (relabelHigh σ high) j t i =
      naturalRowLayerMargin A high j t (σ t i) := by
  have h := row_layer_margin_permute σ (integerToReal A) high j t i
  rw [← integer_to_real_permute, integer_to_real_row_layer_margin,
    integer_to_real_row_layer_margin] at h
  exact_mod_cast h

theorem gh_lower_layer_degree_relabel {m T r q : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (high : Fin T → Fin m → Bool)
    (t : Fin T) (i : Fin m) :
    ghLowerLayerDegree m T r q (relabelHigh σ high) t i =
      ghLowerLayerDegree m T r q high t (σ t i) := rfl

theorem gh_upper_layer_degree_relabel {m T r q : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (high : Fin T → Fin m → Bool)
    (t : Fin T) (i : Fin m) :
    ghUpperLayerDegree m T r q (relabelHigh σ high) t i =
      ghUpperLayerDegree m T r q high t (σ t i) := rfl

theorem ig_lower_degree_slope_relabel {m T r : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (high : Fin T → Fin m → Bool)
    (t : Fin T) (i : Fin m) :
    igLowerDegreeSlope m T r (relabelHigh σ high) t i =
      igLowerDegreeSlope m T r high t (σ t i) := rfl

theorem centered_layer_deviation_permute {m T r q : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (A : IntegerTensor m T)
    (high : Fin T → Fin m → Bool) (t : Fin T) (i : Fin m) :
    centeredLayerDeviation r q (permuteIntegerTensor σ A) (relabelHigh σ high) t i =
      centeredLayerDeviation r q A high t (σ t i) := by
  unfold centeredLayerDeviation
  rw [integer_to_real_permute, row_layer_margin_permute, gh_lower_layer_degree_relabel]

theorem centered_upper_layer_deviation_permute {m T r q : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (A : IntegerTensor m T)
    (high : Fin T → Fin m → Bool) (t : Fin T) (i : Fin m) :
    centeredUpperLayerDeviation r q (permuteIntegerTensor σ A) (relabelHigh σ high) t i =
      centeredUpperLayerDeviation r q A high t (σ t i) := by
  unfold centeredUpperLayerDeviation
  rw [integer_to_real_permute, row_layer_margin_permute, gh_lower_layer_degree_relabel]
  rfl

end DegreeSix.GeneralTensor

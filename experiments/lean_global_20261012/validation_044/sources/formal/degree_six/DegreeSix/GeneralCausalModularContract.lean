import DegreeSix.GeneralCausalOptimalSuccess

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical

/-- Action before observation, with addition modulo the number of labels. -/
def modularResponse {n : ℕ} (i a : Fin n) : Fin n := i + a

theorem modular_response_zero {n : ℕ} (hn : 0 < n) (i : Fin n) :
    modularResponse i ⟨0, hn⟩ = i := by
  apply Fin.ext
  simp [modularResponse, Fin.val_add, Nat.mod_eq_of_lt i.isLt]

def modularMinimax (m T q r : ℕ) : ℝ :=
  minimaxError (S := Fin m) (T := T) (modularResponse (n := m * q + r))

/-- Actual supremum over common machines of their worst point-preparation
    constant-word probability; positive r keeps all label types nonempty. -/
def modularSuccess (m T r : ℕ) (hr : 0 < r) (q : ℕ) : ℝ :=
  optimalConstantSuccess T (Fin (m * q + r)) (Fin m) (Fin (m * q + r))
    ⟨0, by omega⟩

theorem modular_minimax_spectral_formula {m T q r : ℕ}
    (hm : 0 < m) (hT : 2 ≤ T) (hn : 0 < m * q + r) :
    modularMinimax m T q r =
      1 - 1 / (DegreeSix.GeneralTensor.integerMinimum m T q r) ^ T := by
  let : Nonempty (Fin (m * q + r)) := ⟨⟨0, hn⟩⟩
  exact minimax_spectral_formula hm hT (by simp) modularResponse ⟨0, hn⟩
    (modular_response_zero hn)

theorem modular_success_spectral_formula {m T r : ℕ}
    (hm : 0 < m) (hT : 2 ≤ T) (hr : 0 < r) (q : ℕ) :
    modularSuccess m T r hr q =
      1 / (DegreeSix.GeneralTensor.integerMinimum m T q r) ^ T := by
  let : Nonempty (Fin (m * q + r)) := ⟨⟨0, by omega⟩⟩
  exact optimal_constant_success_spectral_formula hm hT (by simp) _

theorem modular_minimax_eq_one_sub_success {m T r : ℕ}
    (hm : 0 < m) (hT : 2 ≤ T) (hr : 0 < r) (q : ℕ) :
    modularMinimax m T q r = 1 - modularSuccess m T r hr q := by
  rw [modular_minimax_spectral_formula hm hT (by omega),
    modular_success_spectral_formula hm hT hr q]

/-- A single m-state machine is chosen before every preparation law and
    every adaptive randomized policy of the modular interface. -/
theorem modular_minimax_uniform_attainment {m T q r : ℕ}
    (hm : 0 < m) (hT : 2 ≤ T) (hn : 0 < m * q + r) :
    ∃ M : Machine T (Fin (m * q + r)) (Fin m) (Fin (m * q + r)) (Fin (m * q + r)),
      worstCaseError modularResponse M = modularMinimax m T q r ∧
      ∀ (ρ : DegreeSix.Causal.Distribution (Fin (m * q + r)))
        (π : Policy T (Fin (m * q + r)) (Fin (m * q + r))),
        DegreeSix.Causal.tv (preparationLaw M π ρ)
          (preparationLaw (idealMachine modularResponse) π ρ) ≤ modularMinimax m T q r := by
  let : Nonempty (Fin (m * q + r)) := ⟨⟨0, hn⟩⟩
  obtain ⟨M, he, hbound⟩ := exists_machine_spectral_worst (q := q) (r := r) hm hT (by simp)
    modularResponse ⟨0, hn⟩ (modular_response_zero hn)
  refine ⟨M, ?_, ?_⟩
  · exact he.trans (modular_minimax_spectral_formula hm hT hn).symm
  · intro ρ π
    simpa only [modular_minimax_spectral_formula hm hT hn] using hbound ρ π

end DegreeSix.GeneralCausal

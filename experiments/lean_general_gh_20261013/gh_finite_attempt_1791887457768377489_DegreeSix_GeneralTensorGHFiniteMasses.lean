import DegreeSix.GeneralTensorGHMasses

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor

open DegreeSix.GeneralPopulation.IG

/-- Total finite-q mass in the GH.1 profile. -/
def finiteGHN (m r q : ℕ) : ℕ := m * q + r

/-- Total high-coordinate incidence per mode, summed over all modes. -/
def finiteGHH (r q : ℕ) : ℕ := r * (q + 1)

/-- Lower adjacent layer index from exact Euclidean division. -/
def finiteGHK (m T r q : ℕ) : ℕ :=
  T * finiteGHH r q / finiteGHN m r q

/-- Upper-layer mass, possibly zero. -/
def finiteGHB (m T r q : ℕ) : ℕ :=
  T * finiteGHH r q % finiteGHN m r q

/-- Lower-layer mass. -/
def finiteGHA (m T r q : ℕ) : ℕ :=
  finiteGHN m r q - finiteGHB m T r q

theorem finite_gh_n_pos {m r q : ℕ} (hm : 0 < m) (hq : 0 < q) :
    0 < finiteGHN m r q := by
  unfold finiteGHN
  have hmq : 0 < m * q := Nat.mul_pos hm hq
  omega

theorem finite_gh_H_lt_n {m r q : ℕ} (hrm : r < m) (hq : 0 < q) :
    finiteGHH r q < finiteGHN m r q := by
  have hmul : r * q < m * q := Nat.mul_lt_mul_of_pos_right hrm hq
  unfold finiteGHH finiteGHN
  nlinarith

theorem finite_gh_k_lt {m T r q : ℕ} (hT : 0 < T)
    (hm : 0 < m) (hrm : r < m) (hq : 0 < q) :
    finiteGHK m T r q < T := by
  have hn := finite_gh_n_pos (r := r) hm hq
  have hH := finite_gh_H_lt_n hrm hq
  unfold finiteGHK
  exact (Nat.div_lt_iff_lt_mul hn).mpr
    (Nat.mul_lt_mul_of_pos_left hH hT)

theorem finite_gh_b_lt_n {m T r q : ℕ} (hm : 0 < m) (hq : 0 < q) :
    finiteGHB m T r q < finiteGHN m r q := by
  exact Nat.mod_lt _ (finite_gh_n_pos hm hq)

theorem finite_gh_a_pos {m T r q : ℕ} (hm : 0 < m) (hq : 0 < q) :
    0 < finiteGHA m T r q := by
  exact Nat.sub_pos_of_lt (finite_gh_b_lt_n (T := T) (r := r) hm hq)

theorem finite_gh_mass_sum {m T r q : ℕ} (hm : 0 < m) (hq : 0 < q) :
    finiteGHA m T r q + finiteGHB m T r q = finiteGHN m r q := by
  exact Nat.sub_add_cancel (finite_gh_b_lt_n (T := T) (r := r) hm hq).le

theorem finite_gh_high_incidence {m T r q : ℕ} (hm : 0 < m) (hq : 0 < q) :
    finiteGHK m T r q * finiteGHA m T r q +
      (finiteGHK m T r q + 1) * finiteGHB m T r q =
        T * finiteGHH r q := by
  have hsum := finite_gh_mass_sum (T := T) (r := r) hm hq
  have hdiv : T * finiteGHH r q =
      finiteGHK m T r q * finiteGHN m r q + finiteGHB m T r q := by
    simpa [finiteGHK, finiteGHB, Nat.mul_comm] using
      (Nat.div_add_mod (T * finiteGHH r q) (finiteGHN m r q)).symm
  calc
    _ = finiteGHK m T r q *
          (finiteGHA m T r q + finiteGHB m T r q) +
          finiteGHB m T r q := by ring
    _ = finiteGHK m T r q * finiteGHN m r q + finiteGHB m T r q := by
      rw [hsum]
    _ = T * finiteGHH r q := hdiv.symm

end DegreeSix.GeneralTensor

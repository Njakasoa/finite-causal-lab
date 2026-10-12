import DegreeSix.Criteria
import Mathlib.Tactic.LinearCombination

/-! Generated untrusted witnesses. Every identity is checked by `ring`
and the Lean kernel. No native_decide, external oracle, or new axiom. -/

noncomputable section
set_option maxHeartbeats 4000000
set_option maxRecDepth 4096

namespace DegreeSix
open Polynomial

def theta53 : (ZMod 53)[X] := 18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6

theorem theta53_degree : theta53.natDegree = 6 := by
  unfold theta53
  compute_degree!

def theta53r1_2 : (ZMod 53)[X] := X ^ 2
def theta53r1_4 : (ZMod 53)[X] := X ^ 4
def theta53r1_8 : (ZMod 53)[X] := 20 + 49 * X + 43 * X ^ 2 + 2 * X ^ 3 + 34 * X ^ 4 + 20 * X ^ 5
def theta53r1_16 : (ZMod 53)[X] := 23 + 40 * X + 45 * X ^ 2 + 50 * X ^ 3 + 37 * X ^ 4 + 21 * X ^ 5
def theta53r1_32 : (ZMod 53)[X] := 30 + 24 * X + 31 * X ^ 2 + 2 * X ^ 3 + 13 * X ^ 4 + 32 * X ^ 5
def theta53r1_48 : (ZMod 53)[X] := 28 + 47 * X + X ^ 2 + 41 * X ^ 3 + 48 * X ^ 4 + 4 * X ^ 5
def theta53r1_52 : (ZMod 53)[X] := 52 + 27 * X + 47 * X ^ 2 + 46 * X ^ 3 + 9 * X ^ 4 + 2 * X ^ 5
def theta53r1 : (ZMod 53)[X] := 40 + 29 * X + 22 * X ^ 2 + 3 * X ^ 3 + 3 * X ^ 4 + 23 * X ^ 5

theorem theta53_residue_1 : theta53 ∣
    X ^ 53 - theta53r1 := by
  have h1_1 : theta53 ∣ X ^ 1 - X := by simp
  have h1_2 : theta53 ∣ X ^ 2 - theta53r1_2 := by
    apply residue_mul (a := 1) (b := 1) h1_1 h1_1
    refine ⟨0, ?_⟩
    unfold theta53   theta53r1_2
    calc
      ((X) * (X) - (X ^ 2) : (ZMod 53)[X]) = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (0) + 53 * (0) := by ring
      _ = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (0) := by rw [char53]; ring
  have h1_4 : theta53 ∣ X ^ 4 - theta53r1_4 := by
    apply residue_mul (a := 2) (b := 2) h1_2 h1_2
    refine ⟨0, ?_⟩
    unfold theta53 theta53r1_2  theta53r1_4
    calc
      ((X ^ 2) * (X ^ 2) - (X ^ 4) : (ZMod 53)[X]) = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (0) + 53 * (0) := by ring
      _ = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (0) := by rw [char53]; ring
  have h1_8 : theta53 ∣ X ^ 8 - theta53r1_8 := by
    apply residue_mul (a := 4) (b := 4) h1_4 h1_4
    refine ⟨46 + 4 * X + 46 * X ^ 2, ?_⟩
    unfold theta53 theta53r1_4  theta53r1_8
    calc
      ((X ^ 4) * (X ^ 4) - (20 + 49 * X + 43 * X ^ 2 + 2 * X ^ 3 + 34 * X ^ 4 + 20 * X ^ 5) : (ZMod 53)[X]) = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (46 + 4 * X + 46 * X ^ 2) + 53 * ((-16) + (-37) * X + (-29) * X ^ 2 + (-46) * X ^ 3 + (-38) * X ^ 4 + (-14) * X ^ 5 + (-40) * X ^ 6 + (-2) * X ^ 7 + (-13) * X ^ 8) := by ring
      _ = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (46 + 4 * X + 46 * X ^ 2) := by rw [char53]; ring
  have h1_16 : theta53 ∣ X ^ 16 - theta53r1_16 := by
    apply residue_mul (a := 8) (b := 8) h1_8 h1_8
    refine ⟨18 + 49 * X + 30 * X ^ 2 + 30 * X ^ 3 + 9 * X ^ 4, ?_⟩
    unfold theta53 theta53r1_8  theta53r1_16
    calc
      ((20 + 49 * X + 43 * X ^ 2 + 2 * X ^ 3 + 34 * X ^ 4 + 20 * X ^ 5) * (20 + 49 * X + 43 * X ^ 2 + 2 * X ^ 3 + 34 * X ^ 4 + 20 * X ^ 5) - (23 + 40 * X + 45 * X ^ 2 + 50 * X ^ 3 + 37 * X ^ 4 + 21 * X ^ 5) : (ZMod 53)[X]) = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (18 + 49 * X + 30 * X ^ 2 + 30 * X ^ 3 + 9 * X ^ 4) + 53 * (1 + 6 * X + 26 * X ^ 2 + 33 * X ^ 3 + 10 * X ^ 4 + 32 * X ^ 5 + 60 * X ^ 6 + X ^ 7 + 9 * X ^ 8 + 17 * X ^ 9 + 5 * X ^ 10) := by ring
      _ = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (18 + 49 * X + 30 * X ^ 2 + 30 * X ^ 3 + 9 * X ^ 4) := by rw [char53]; ring
  have h1_32 : theta53 ∣ X ^ 32 - theta53r1_32 := by
    apply residue_mul (a := 16) (b := 16) h1_16 h1_16
    refine ⟨13 + 19 * X + 46 * X ^ 2 + 2 * X ^ 3 + 40 * X ^ 4, ?_⟩
    unfold theta53 theta53r1_16  theta53r1_32
    calc
      ((23 + 40 * X + 45 * X ^ 2 + 50 * X ^ 3 + 37 * X ^ 4 + 21 * X ^ 5) * (23 + 40 * X + 45 * X ^ 2 + 50 * X ^ 3 + 37 * X ^ 4 + 21 * X ^ 5) - (30 + 24 * X + 31 * X ^ 2 + 2 * X ^ 3 + 13 * X ^ 4 + 32 * X ^ 5) : (ZMod 53)[X]) = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (13 + 19 * X + 46 * X ^ 2 + 2 * X ^ 3 + 40 * X ^ 4) + 53 * (5 + 18 * X + 36 * X ^ 2 + 69 * X ^ 3 + 109 * X ^ 4 + 106 * X ^ 5 + 102 * X ^ 6 + 89 * X ^ 7 + 29 * X ^ 8 + 28 * X ^ 9 + (-3) * X ^ 10) := by ring
      _ = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (13 + 19 * X + 46 * X ^ 2 + 2 * X ^ 3 + 40 * X ^ 4) := by rw [char53]; ring
  have h1_48 : theta53 ∣ X ^ 48 - theta53r1_48 := by
    apply residue_mul (a := 32) (b := 16) h1_32 h1_16
    refine ⟨25 + 48 * X + 43 * X ^ 2 + 15 * X ^ 3 + 13 * X ^ 4, ?_⟩
    unfold theta53 theta53r1_32 theta53r1_16 theta53r1_48
    calc
      ((30 + 24 * X + 31 * X ^ 2 + 2 * X ^ 3 + 13 * X ^ 4 + 32 * X ^ 5) * (23 + 40 * X + 45 * X ^ 2 + 50 * X ^ 3 + 37 * X ^ 4 + 21 * X ^ 5) - (28 + 47 * X + X ^ 2 + 41 * X ^ 3 + 48 * X ^ 4 + 4 * X ^ 5) : (ZMod 53)[X]) = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (25 + 48 * X + 43 * X ^ 2 + 15 * X ^ 3 + 13 * X ^ 4) + 53 * (4 + (-3) * X + X ^ 2 + 19 * X ^ 3 + 26 * X ^ 4 + 32 * X ^ 5 + 29 * X ^ 6 + 27 * X ^ 7 + 20 * X ^ 8 + 23 * X ^ 9 + 9 * X ^ 10) := by ring
      _ = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (25 + 48 * X + 43 * X ^ 2 + 15 * X ^ 3 + 13 * X ^ 4) := by rw [char53]; ring
  have h1_52 : theta53 ∣ X ^ 52 - theta53r1_52 := by
    apply residue_mul (a := 48) (b := 4) h1_48 h1_4
    refine ⟨3 + 36 * X + 51 * X ^ 2 + 25 * X ^ 3, ?_⟩
    unfold theta53 theta53r1_48 theta53r1_4 theta53r1_52
    calc
      ((28 + 47 * X + X ^ 2 + 41 * X ^ 3 + 48 * X ^ 4 + 4 * X ^ 5) * (X ^ 4) - (52 + 27 * X + 47 * X ^ 2 + 46 * X ^ 3 + 9 * X ^ 4 + 2 * X ^ 5) : (ZMod 53)[X]) = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (3 + 36 * X + 51 * X ^ 2 + 25 * X ^ 3) + 53 * ((-2) + (-15) * X + (-46) * X ^ 2 + (-56) * X ^ 3 + (-39) * X ^ 4 + (-37) * X ^ 5 + (-37) * X ^ 6 + (-25) * X ^ 7 + (-14) * X ^ 8 + (-7) * X ^ 9) := by ring
      _ = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (3 + 36 * X + 51 * X ^ 2 + 25 * X ^ 3) := by rw [char53]; ring
  have h1_53 : theta53 ∣ X ^ 53 - theta53r1 := by
    apply residue_mul (a := 52) (b := 1) h1_52 h1_1
    refine ⟨39, ?_⟩
    unfold theta53 theta53r1_52  theta53r1
    calc
      ((52 + 27 * X + 47 * X ^ 2 + 46 * X ^ 3 + 9 * X ^ 4 + 2 * X ^ 5) * (X) - (40 + 29 * X + 22 * X ^ 2 + 3 * X ^ 3 + 3 * X ^ 4 + 23 * X ^ 5) : (ZMod 53)[X]) = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (39) + 53 * ((-14) + (-29) * X + (-8) * X ^ 2 + (-8) * X ^ 3 + (-22) * X ^ 4 + (-1) * X ^ 5 + (-11) * X ^ 6) := by ring
      _ = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (39) := by rw [char53]; ring
  exact h1_53

theorem theta53_coprime_1 : IsCoprime theta53 (X ^ (53 ^ 1) - X) := by
  have hc : IsCoprime theta53 (theta53r1 - X) := by
    refine ⟨35 + 12 * X + 26 * X ^ 2 + 46 * X ^ 3 + 45 * X ^ 4, 28 + 46 * X + 37 * X ^ 2 + 24 * X ^ 3 + 40 * X ^ 4 + 49 * X ^ 5, ?_⟩
    unfold theta53 theta53r1
    calc
      ((35 + 12 * X + 26 * X ^ 2 + 46 * X ^ 3 + 45 * X ^ 4) * (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) + (28 + 46 * X + 37 * X ^ 2 + 24 * X ^ 3 + 40 * X ^ 4 + 49 * X ^ 5) * ((40 + 29 * X + 22 * X ^ 2 + 3 * X ^ 3 + 3 * X ^ 4 + 23 * X ^ 5) - X) : (ZMod 53)[X]) = 1 + 53 * (33 + 80 * X + 89 * X ^ 2 + 104 * X ^ 3 + 141 * X ^ 4 + 142 * X ^ 5 + 111 * X ^ 6 + 81 * X ^ 7 + 50 * X ^ 8 + 34 * X ^ 9 + 34 * X ^ 10) := by ring
      _ = 1 := by rw [char53]; ring
  obtain ⟨q, hq⟩ := theta53_residue_1
  have he : X ^ (53 ^ 1) - X = (theta53r1 - X) + theta53 * q := by
    linear_combination hq
  rw [he]
  exact hc.add_mul_left_right q

def theta53r2_2 : (ZMod 53)[X] := 46 + 42 * X + 13 * X ^ 2 + X ^ 3 + 37 * X ^ 4 + 19 * X ^ 5
def theta53r2_4 : (ZMod 53)[X] := 33 + 38 * X + 29 * X ^ 2 + 38 * X ^ 3 + 52 * X ^ 4 + 33 * X ^ 5
def theta53r2_8 : (ZMod 53)[X] := 48 + 23 * X + 48 * X ^ 2 + 9 * X ^ 3 + 34 * X ^ 4 + 32 * X ^ 5
def theta53r2_16 : (ZMod 53)[X] := 52 + 27 * X + 37 * X ^ 2 + 50 * X ^ 3 + 27 * X ^ 4 + 17 * X ^ 5
def theta53r2_32 : (ZMod 53)[X] := 34 + 3 * X + 26 * X ^ 2 + 42 * X ^ 3 + 35 * X ^ 4 + 44 * X ^ 5
def theta53r2_48 : (ZMod 53)[X] := 41 + 11 * X + 33 * X ^ 2 + 44 * X ^ 3 + 7 * X ^ 4 + 42 * X ^ 5
def theta53r2_52 : (ZMod 53)[X] := 26 + 31 * X + 31 * X ^ 2 + 30 * X ^ 3 + 50 * X ^ 4 + 13 * X ^ 5
def theta53r2 : (ZMod 53)[X] := 35 + 46 * X + 38 * X ^ 2 + 22 * X ^ 3 + 32 * X ^ 4 + 11 * X ^ 5

theorem theta53_residue_2 : theta53 ∣
    X ^ 2809 - theta53r2 := by
  have h2_1 := theta53_residue_1
  have h2_2 : theta53 ∣ X ^ 106 - theta53r2_2 := by
    apply residue_mul (a := 53) (b := 53) h2_1 h2_1
    refine ⟨51 + 25 * X + 7 * X ^ 2 + 37 * X ^ 3 + 7 * X ^ 4, ?_⟩
    unfold theta53 theta53r1  theta53r2_2
    calc
      ((40 + 29 * X + 22 * X ^ 2 + 3 * X ^ 3 + 3 * X ^ 4 + 23 * X ^ 5) * (40 + 29 * X + 22 * X ^ 2 + 3 * X ^ 3 + 3 * X ^ 4 + 23 * X ^ 5) - (46 + 42 * X + 13 * X ^ 2 + X ^ 3 + 37 * X ^ 4 + 19 * X ^ 5) : (ZMod 53)[X]) = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (51 + 25 * X + 7 * X ^ 2 + 37 * X ^ 3 + 7 * X ^ 4) + 53 * (12 + (-4) * X + 17 * X ^ 2 + (-6) * X ^ 3 + (-51) * X ^ 4 + 10 * X ^ 5 + (-1) * X ^ 6 + (-11) * X ^ 7 + (-4) * X ^ 8 + (-8) * X ^ 9 + 8 * X ^ 10) := by ring
      _ = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (51 + 25 * X + 7 * X ^ 2 + 37 * X ^ 3 + 7 * X ^ 4) := by rw [char53]; ring
  have h2_4 : theta53 ∣ X ^ 212 - theta53r2_4 := by
    apply residue_mul (a := 106) (b := 106) h2_2 h2_2
    refine ⟨48 + 47 * X + 32 * X ^ 2 + 29 * X ^ 3 + 17 * X ^ 4, ?_⟩
    unfold theta53 theta53r2_2  theta53r2_4
    calc
      ((46 + 42 * X + 13 * X ^ 2 + X ^ 3 + 37 * X ^ 4 + 19 * X ^ 5) * (46 + 42 * X + 13 * X ^ 2 + X ^ 3 + 37 * X ^ 4 + 19 * X ^ 5) - (33 + 38 * X + 29 * X ^ 2 + 38 * X ^ 3 + 52 * X ^ 4 + 33 * X ^ 5) : (ZMod 53)[X]) = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (48 + 47 * X + 32 * X ^ 2 + 29 * X ^ 3 + 17 * X ^ 4) + 53 * (23 + 20 * X + (-1) * X ^ 2 + (-33) * X ^ 3 + (-5) * X ^ 4 + 37 * X ^ 5 + 5 * X ^ 6 + (-24) * X ^ 7 + 7 * X ^ 8 + 18 * X ^ 9 + 2 * X ^ 10) := by ring
      _ = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (48 + 47 * X + 32 * X ^ 2 + 29 * X ^ 3 + 17 * X ^ 4) := by rw [char53]; ring
  have h2_8 : theta53 ∣ X ^ 424 - theta53r2_8 := by
    apply residue_mul (a := 212) (b := 212) h2_4 h2_4
    refine ⟨49 + 38 * X + 43 * X ^ 2 + 48 * X ^ 3 + 9 * X ^ 4, ?_⟩
    unfold theta53 theta53r2_4  theta53r2_8
    calc
      ((33 + 38 * X + 29 * X ^ 2 + 38 * X ^ 3 + 52 * X ^ 4 + 33 * X ^ 5) * (33 + 38 * X + 29 * X ^ 2 + 38 * X ^ 3 + 52 * X ^ 4 + 33 * X ^ 5) - (48 + 23 * X + 48 * X ^ 2 + 9 * X ^ 3 + 34 * X ^ 4 + 32 * X ^ 5) : (ZMod 53)[X]) = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (49 + 38 * X + 43 * X ^ 2 + 48 * X ^ 3 + 9 * X ^ 4) + 53 * (3 + (-3) * X + 9 * X ^ 2 + 21 * X ^ 3 + 49 * X ^ 4 + 107 * X ^ 5 + 79 * X ^ 6 + 69 * X ^ 7 + 80 * X ^ 8 + 51 * X ^ 9 + 18 * X ^ 10) := by ring
      _ = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (49 + 38 * X + 43 * X ^ 2 + 48 * X ^ 3 + 9 * X ^ 4) := by rw [char53]; ring
  have h2_16 : theta53 ∣ X ^ 848 - theta53r2_16 := by
    apply residue_mul (a := 424) (b := 424) h2_8 h2_8
    refine ⟨25 + 45 * X + 12 * X ^ 2 + 47 * X ^ 3 + 40 * X ^ 4, ?_⟩
    unfold theta53 theta53r2_8  theta53r2_16
    calc
      ((48 + 23 * X + 48 * X ^ 2 + 9 * X ^ 3 + 34 * X ^ 4 + 32 * X ^ 5) * (48 + 23 * X + 48 * X ^ 2 + 9 * X ^ 3 + 34 * X ^ 4 + 32 * X ^ 5) - (52 + 27 * X + 37 * X ^ 2 + 50 * X ^ 3 + 27 * X ^ 4 + 17 * X ^ 5) : (ZMod 53)[X]) = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (25 + 45 * X + 12 * X ^ 2 + 47 * X ^ 3 + 40 * X ^ 4) + 53 * (34 + 7 * X + 53 * X ^ 2 + 17 * X ^ 3 + 36 * X ^ 4 + 34 * X ^ 5 + 57 * X ^ 6 + 20 * X ^ 7 + 5 * X ^ 8 + 27 * X ^ 9 + 8 * X ^ 10) := by ring
      _ = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (25 + 45 * X + 12 * X ^ 2 + 47 * X ^ 3 + 40 * X ^ 4) := by rw [char53]; ring
  have h2_32 : theta53 ∣ X ^ 1696 - theta53r2_32 := by
    apply residue_mul (a := 848) (b := 848) h2_16 h2_16
    refine ⟨7 + 49 * X + 16 * X ^ 2 + 30 * X ^ 3 + 44 * X ^ 4, ?_⟩
    unfold theta53 theta53r2_16  theta53r2_32
    calc
      ((52 + 27 * X + 37 * X ^ 2 + 50 * X ^ 3 + 27 * X ^ 4 + 17 * X ^ 5) * (52 + 27 * X + 37 * X ^ 2 + 50 * X ^ 3 + 27 * X ^ 4 + 17 * X ^ 5) - (34 + 3 * X + 26 * X ^ 2 + 42 * X ^ 3 + 35 * X ^ 4 + 44 * X ^ 5) : (ZMod 53)[X]) = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (7 + 49 * X + 16 * X ^ 2 + 30 * X ^ 3 + 44 * X ^ 4) + 53 * (48 + 31 * X + 42 * X ^ 2 + 101 * X ^ 3 + 73 * X ^ 4 + 58 * X ^ 5 + 74 * X ^ 6 + 33 * X ^ 7 + 15 * X ^ 8 + 8 * X ^ 9 + (-7) * X ^ 10) := by ring
      _ = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (7 + 49 * X + 16 * X ^ 2 + 30 * X ^ 3 + 44 * X ^ 4) := by rw [char53]; ring
  have h2_48 : theta53 ∣ X ^ 2544 - theta53r2_48 := by
    apply residue_mul (a := 1696) (b := 848) h2_32 h2_16
    refine ⟨40 + 32 * X + 5 * X ^ 2 + 51 * X ^ 3 + 11 * X ^ 4, ?_⟩
    unfold theta53 theta53r2_32 theta53r2_16 theta53r2_48
    calc
      ((34 + 3 * X + 26 * X ^ 2 + 42 * X ^ 3 + 35 * X ^ 4 + 44 * X ^ 5) * (52 + 27 * X + 37 * X ^ 2 + 50 * X ^ 3 + 27 * X ^ 4 + 17 * X ^ 5) - (41 + 11 * X + 33 * X ^ 2 + 44 * X ^ 3 + 7 * X ^ 4 + 42 * X ^ 5) : (ZMod 53)[X]) = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (40 + 32 * X + 5 * X ^ 2 + 51 * X ^ 3 + 11 * X ^ 4) + 53 * (19 + (-21) * X + 16 * X ^ 2 + 51 * X ^ 3 + 20 * X ^ 4 + 87 * X ^ 5 + 72 * X ^ 6 + 52 * X ^ 7 + 64 * X ^ 8 + 19 * X ^ 9 + 11 * X ^ 10) := by ring
      _ = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (40 + 32 * X + 5 * X ^ 2 + 51 * X ^ 3 + 11 * X ^ 4) := by rw [char53]; ring
  have h2_52 : theta53 ∣ X ^ 2756 - theta53r2_52 := by
    apply residue_mul (a := 2544) (b := 212) h2_48 h2_4
    refine ⟨6 + 21 * X + 30 * X ^ 2 + 34 * X ^ 3 + 50 * X ^ 4, ?_⟩
    unfold theta53 theta53r2_48 theta53r2_4 theta53r2_52
    calc
      ((41 + 11 * X + 33 * X ^ 2 + 44 * X ^ 3 + 7 * X ^ 4 + 42 * X ^ 5) * (33 + 38 * X + 29 * X ^ 2 + 38 * X ^ 3 + 52 * X ^ 4 + 33 * X ^ 5) - (26 + 31 * X + 31 * X ^ 2 + 30 * X ^ 3 + 50 * X ^ 4 + 13 * X ^ 5) : (ZMod 53)[X]) = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (6 + 21 * X + 30 * X ^ 2 + 34 * X ^ 3 + 50 * X ^ 4) + 53 * (23 + 24 * X + 23 * X ^ 2 + 46 * X ^ 3 + 44 * X ^ 4 + 51 * X ^ 5 + 67 * X ^ 6 + 54 * X ^ 7 + 26 * X ^ 8 + 35 * X ^ 9 + 12 * X ^ 10) := by ring
      _ = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (6 + 21 * X + 30 * X ^ 2 + 34 * X ^ 3 + 50 * X ^ 4) := by rw [char53]; ring
  have h2_53 : theta53 ∣ X ^ 2809 - theta53r2 := by
    apply residue_mul (a := 2756) (b := 53) h2_52 h2_1
    refine ⟨47 + 45 * X + 8 * X ^ 2 + 28 * X ^ 3 + 27 * X ^ 4, ?_⟩
    unfold theta53 theta53r2_52 theta53r1 theta53r2
    calc
      ((26 + 31 * X + 31 * X ^ 2 + 30 * X ^ 3 + 50 * X ^ 4 + 13 * X ^ 5) * (40 + 29 * X + 22 * X ^ 2 + 3 * X ^ 3 + 3 * X ^ 4 + 23 * X ^ 5) - (35 + 46 * X + 38 * X ^ 2 + 22 * X ^ 3 + 32 * X ^ 4 + 11 * X ^ 5) : (ZMod 53)[X]) = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (47 + 45 * X + 8 * X ^ 2 + 28 * X ^ 3 + 27 * X ^ 4) + 53 * (3 + (-14) * X + 4 * X ^ 2 + 18 * X ^ 3 + 9 * X ^ 5 + 14 * X ^ 6 + (-12) * X ^ 7 + (-2) * X ^ 8 + 14 * X ^ 9 + (-2) * X ^ 10) := by ring
      _ = (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) * (47 + 45 * X + 8 * X ^ 2 + 28 * X ^ 3 + 27 * X ^ 4) := by rw [char53]; ring
  exact h2_53

theorem theta53_coprime_2 : IsCoprime theta53 (X ^ (53 ^ 2) - X) := by
  have hc : IsCoprime theta53 (theta53r2 - X) := by
    refine ⟨39 + 6 * X + 14 * X ^ 2 + 40 * X ^ 3 + 44 * X ^ 4, 36 + 6 * X + 45 * X ^ 2 + 2 * X ^ 3 + 10 * X ^ 4 + 46 * X ^ 5, ?_⟩
    unfold theta53 theta53r2
    calc
      ((39 + 6 * X + 14 * X ^ 2 + 40 * X ^ 3 + 44 * X ^ 4) * (18 + 40 * X + 11 * X ^ 2 + 12 * X ^ 3 + 31 * X ^ 4 + X ^ 5 + 15 * X ^ 6) + (36 + 6 * X + 45 * X ^ 2 + 2 * X ^ 3 + 10 * X ^ 4 + 46 * X ^ 5) * ((35 + 46 * X + 38 * X ^ 2 + 22 * X ^ 3 + 32 * X ^ 4 + 11 * X ^ 5) - X) : (ZMod 53)[X]) = 1 + 53 * (37 + 66 * X + 78 * X ^ 2 + 93 * X ^ 3 + 137 * X ^ 4 + 119 * X ^ 5 + 113 * X ^ 6 + 83 * X ^ 7 + 56 * X ^ 8 + 42 * X ^ 9 + 22 * X ^ 10) := by ring
      _ = 1 := by rw [char53]; ring
  obtain ⟨q, hq⟩ := theta53_residue_2
  have he : X ^ (53 ^ 2) - X = (theta53r2 - X) + theta53 * q := by
    linear_combination hq
  rw [he]
  exact hc.add_mul_left_right q


end DegreeSix

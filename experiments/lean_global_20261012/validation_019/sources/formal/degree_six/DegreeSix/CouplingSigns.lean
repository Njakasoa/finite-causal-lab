import DegreeSix.CouplingData
import DegreeSix.Algebra
import Mathlib.Tactic.Positivity

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxRecDepth 4096

namespace DegreeSix.Coupling
open Polynomial Set

theorem coarse_interval {t : ℝ} (ht : t ∈ Ioo lower upper) :
    (1/40 : ℝ) ≤ t ∧ t ≤ 3/100 := by
  rcases ht with ⟨hl,hu⟩
  norm_num [lower,upper] at hl hu
  constructor <;> linarith

theorem den_positive {t : ℝ} (ht : t ∈ Ioo lower upper) : 0 < denPoly.aeval t := by
  obtain ⟨hl,hu⟩ := coarse_interval ht
  have ha : 0 ≤ t-1/40 := by linarith
  have hb : 0 ≤ 3/100-t := by linarith
  have hid : denPoly.aeval t = 515434640 + (824899024581250000)*(t-1/40)^0*(3/100-t)^4 + (3299395185575000000)*(t-1/40)^1*(3/100-t)^3 + (4948788722232000000)*(t-1/40)^2*(3/100-t)^2 + (3298987986532000000)*(t-1/40)^3*(3/100-t)^1 + (824695425294560000)*(t-1/40)^4*(3/100-t)^0 := by
    norm_num [denPoly, map_ofNat]
    ring
  rw [hid]
  positivity

theorem num_0_positive {t : ℝ} (ht : t ∈ Ioo lower upper) : 0 < clearedNumeratorVector t 0 := by
  obtain ⟨hl,hu⟩ := coarse_interval ht
  have ha : 0 ≤ t-1/40 := by linarith
  have hb : 0 ≤ 3/100-t := by linarith
  have hid : clearedNumeratorVector t 0 = 200610575 + (1606103893250000)*(t-1/40)^0*(3/100-t)^3 + (4817096286900000)*(t-1/40)^1*(3/100-t)^2 + (4815877003080000)*(t-1/40)^2*(3/100-t)^1 + (1604884611536000)*(t-1/40)^3*(3/100-t)^0 := by
    norm_num [clearedNumeratorVector]
    ring
  rw [hid]
  positivity

theorem num_1_positive {t : ℝ} (ht : t ∈ Ioo lower upper) : 0 < clearedNumeratorVector t 1 := by
  obtain ⟨hl,hu⟩ := coarse_interval ht
  have ha : 0 ≤ t-1/40 := by linarith
  have hb : 0 ≤ 3/100-t := by linarith
  have hid : clearedNumeratorVector t 1 = 190640466 + (1525123733250000)*(t-1/40)^0*(3/100-t)^3 + (4577689780500000)*(t-1/40)^1*(3/100-t)^2 + (4580004834600000)*(t-1/40)^2*(3/100-t)^1 + (1527438786000000)*(t-1/40)^3*(3/100-t)^0 := by
    norm_num [clearedNumeratorVector]
    ring
  rw [hid]
  positivity

theorem num_2_positive {t : ℝ} (ht : t ∈ Ioo lower upper) : 0 < clearedNumeratorVector t 2 := by
  obtain ⟨hl,hu⟩ := coarse_interval ht
  have ha : 0 ≤ t-1/40 := by linarith
  have hb : 0 ≤ 3/100-t := by linarith
  have hid : clearedNumeratorVector t 2 = 199809138 + (1598473112250000)*(t-1/40)^0*(3/100-t)^3 + (4797550767600000)*(t-1/40)^1*(3/100-t)^2 + (4799679516000000)*(t-1/40)^2*(3/100-t)^1 + (1600601858544000)*(t-1/40)^3*(3/100-t)^0 := by
    norm_num [clearedNumeratorVector]
    ring
  rw [hid]
  positivity

theorem num_3_positive {t : ℝ} (ht : t ∈ Ioo lower upper) : 0 < clearedNumeratorVector t 3 := by
  obtain ⟨hl,hu⟩ := coarse_interval ht
  have ha : 0 ≤ t-1/40 := by linarith
  have hb : 0 ≤ 3/100-t := by linarith
  have hid : clearedNumeratorVector t 3 = 189775663 + (1521304339750000)*(t-1/40)^0*(3/100-t)^3 + (4560818151000000)*(t-1/40)^1*(3/100-t)^2 + (4557719118000000)*(t-1/40)^2*(3/100-t)^1 + (1518205310800000)*(t-1/40)^3*(3/100-t)^0 := by
    norm_num [clearedNumeratorVector]
    ring
  rw [hid]
  positivity

theorem half_0_positive {t : ℝ} (ht : t ∈ Ioo lower upper) : 0 < denPoly.aeval t/2-clearedNumeratorVector t 0 := by
  obtain ⟨hl,hu⟩ := coarse_interval ht
  have ha : 0 ≤ t-1/40 := by linarith
  have hb : 0 ≤ 3/100-t := by linarith
  have hid : denPoly.aeval t/2-clearedNumeratorVector t 0 = 57062351 + (91299764040625000)*(t-1/40)^0*(3/100-t)^4 + (365341678357500000)*(t-1/40)^1*(3/100-t)^3 + (548225885520000000)*(t-1/40)^2*(3/100-t)^2 + (365625791942800000)*(t-1/40)^3*(3/100-t)^1 + (91441820740080000)*(t-1/40)^4*(3/100-t)^0 := by
    norm_num [denPoly, clearedNumeratorVector, map_ofNat]
    ring
  rw [hid]
  positivity

theorem half_1_positive {t : ℝ} (ht : t ∈ Ioo lower upper) : 0 < denPoly.aeval t/2-clearedNumeratorVector t 1 := by
  obtain ⟨hl,hu⟩ := coarse_interval ht
  have ha : 0 ≤ t-1/40 := by linarith
  have hb : 0 ≤ 3/100-t := by linarith
  have hid : denPoly.aeval t/2-clearedNumeratorVector t 1 = 66932163 + (107656271240625000)*(t-1/40)^0*(3/100-t)^4 + (430060912437500000)*(t-1/40)^1*(3/100-t)^3 + (644244471696000000)*(t-1/40)^2*(3/100-t)^2 + (428931291546000000)*(t-1/40)^3*(3/100-t)^1 + (107091461047280000)*(t-1/40)^4*(3/100-t)^0 := by
    norm_num [denPoly, clearedNumeratorVector, map_ofNat]
    ring
  rw [hid]
  positivity

theorem half_2_positive {t : ℝ} (ht : t ∈ Ioo lower upper) : 0 < denPoly.aeval t/2-clearedNumeratorVector t 2 := by
  obtain ⟨hl,hu⟩ := coarse_interval ht
  have ha : 0 ≤ t-1/40 := by linarith
  have hb : 0 ≤ 3/100-t := by linarith
  have hid : denPoly.aeval t/2-clearedNumeratorVector t 2 = 57775135 + (92967765040625000)*(t-1/40)^0*(3/100-t)^4 + (371344317617500000)*(t-1/40)^1*(3/100-t)^3 + (556225555596000000)*(t-1/40)^2*(3/100-t)^2 + (370289219157200000)*(t-1/40)^3*(3/100-t)^1 + (92440216138480000)*(t-1/40)^4*(3/100-t)^0 := by
    norm_num [denPoly, clearedNumeratorVector, map_ofNat]
    ring
  rw [hid]
  positivity

theorem half_3_positive {t : ℝ} (ht : t ∈ Ioo lower upper) : 0 < denPoly.aeval t/2-clearedNumeratorVector t 3 := by
  obtain ⟨hl,hu⟩ := coarse_interval ht
  have ha : 0 ≤ t-1/40 := by linarith
  have hb : 0 ≤ 3/100-t := by linarith
  have hid : denPoly.aeval t/2-clearedNumeratorVector t 3 = 67779779 + (108447649140625000)*(t-1/40)^0*(3/100-t)^4 + (434309113837500000)*(t-1/40)^1*(3/100-t)^3 + (652240936116000000)*(t-1/40)^2*(3/100-t)^2 + (435345126706000000)*(t-1/40)^3*(3/100-t)^1 + (108965655287280000)*(t-1/40)^4*(3/100-t)^0 := by
    norm_num [denPoly, clearedNumeratorVector, map_ofNat]
    ring
  rw [hid]
  positivity

theorem difference_1_positive {t : ℝ} (ht : t ∈ Ioo lower upper) : 0 < clearedNumeratorVector t 0-clearedNumeratorVector t 1 := by
  obtain ⟨hl,hu⟩ := coarse_interval ht
  have ha : 0 ≤ t-1/40 := by linarith
  have hb : 0 ≤ 3/100-t := by linarith
  have hid : clearedNumeratorVector t 0-clearedNumeratorVector t 1 = 9825418 + (82137688000000)*(t-1/40)^0*(3/100-t)^3 + (242879090400000)*(t-1/40)^1*(3/100-t)^2 + (239344752480000)*(t-1/40)^2*(3/100-t)^1 + (78603353536000)*(t-1/40)^3*(3/100-t)^0 := by
    norm_num [clearedNumeratorVector]
    ring
  rw [hid]
  positivity

theorem difference_2_positive {t : ℝ} (ht : t ∈ Ioo lower upper) : 0 < clearedNumeratorVector t 0-clearedNumeratorVector t 2 := by
  obtain ⟨hl,hu⟩ := coarse_interval ht
  have ha : 0 ≤ t-1/40 := by linarith
  have hb : 0 ≤ 3/100-t := by linarith
  have hid : clearedNumeratorVector t 0-clearedNumeratorVector t 2 = 668390 + (8695157000000)*(t-1/40)^0*(3/100-t)^3 + (22738647300000)*(t-1/40)^1*(3/100-t)^2 + (19390615080000)*(t-1/40)^2*(3/100-t)^1 + (5347128992000)*(t-1/40)^3*(3/100-t)^0 := by
    norm_num [clearedNumeratorVector]
    ring
  rw [hid]
  positivity

theorem difference_3_positive {t : ℝ} (ht : t ∈ Ioo lower upper) : 0 < clearedNumeratorVector t 0-clearedNumeratorVector t 3 := by
  obtain ⟨hl,hu⟩ := coarse_interval ht
  have ha : 0 ≤ t-1/40 := by linarith
  have hb : 0 ≤ 3/100-t := by linarith
  have hid : clearedNumeratorVector t 0-clearedNumeratorVector t 3 = 10717428 + (85739425500000)*(t-1/40)^0*(3/100-t)^3 + (259097751900000)*(t-1/40)^1*(3/100-t)^2 + (260977501080000)*(t-1/40)^2*(3/100-t)^1 + (87619172736000)*(t-1/40)^3*(3/100-t)^0 := by
    norm_num [clearedNumeratorVector]
    ring
  rw [hid]
  positivity

theorem tau_num_positive {t : ℝ} (ht : t ∈ Ioo lower upper) : 0 < tauNumerator t := by
  obtain ⟨hl,hu⟩ := coarse_interval ht
  have ha : 0 ≤ t-1/40 := by linarith
  have hb : 0 ≤ 3/100-t := by linarith
  have hid : tauNumerator t = 292625522 + (468306221480000000)*(t-1/40)^0*(3/100-t)^4 + (1873119849148000000)*(t-1/40)^1*(3/100-t)^3 + (2809521869601600000)*(t-1/40)^2*(3/100-t)^2 + (1872909078158720000)*(t-1/40)^3*(3/100-t)^1 + (468200836224256000)*(t-1/40)^4*(3/100-t)^0 := by
    norm_num [tauNumerator]
    ring
  rw [hid]
  positivity

theorem tau_den_positive {t : ℝ} (ht : t ∈ Ioo lower upper) : 0 < tauDenominator t := by
  obtain ⟨hl,hu⟩ := coarse_interval ht
  have ha : 0 ≤ t-1/40 := by linarith
  have hb : 0 ≤ 3/100-t := by linarith
  have hid : tauDenominator t = 889655509 + (7117244080500000)*(t-1/40)^0*(3/100-t)^3 + (21362552285000000)*(t-1/40)^1*(3/100-t)^2 + (21373355870800000)*(t-1/40)^2*(3/100-t)^1 + (7128047660000000)*(t-1/40)^3*(3/100-t)^0 := by
    norm_num [tauDenominator]
    ring
  rw [hid]
  positivity

theorem tau_upper_positive {t : ℝ} (ht : t ∈ Ioo lower upper) : 0 < (2/5)*tauDenominator t-tauNumerator t := by
  obtain ⟨hl,hu⟩ := coarse_interval ht
  have ha : 0 ≤ t-1/40 := by linarith
  have hb : 0 ≤ 3/100-t := by linarith
  have hid : (2/5)*tauDenominator t-tauNumerator t = 63203748 + (101125998720000000)*(t-1/40)^0*(3/100-t)^4 + (405474635132000000)*(t-1/40)^1*(3/100-t)^3 + (609666945422400000)*(t-1/40)^2*(3/100-t)^2 + (407413979345280000)*(t-1/40)^3*(3/100-t)^1 + (102095670335744000)*(t-1/40)^4*(3/100-t)^0 := by
    norm_num [tauDenominator, tauNumerator]
    ring
  rw [hid]
  positivity

theorem amplitude_apply (t : ℝ) (i : Fin 4) :
    amplitude t i=clearedNumeratorVector t i/denPoly.aeval t := by
  simp [amplitude,div_eq_mul_inv,mul_comm]

theorem amplitude_positive {t : ℝ} (ht : t ∈ Ioo lower upper) (i : Fin 4) :
    0 < amplitude t i := by
  rw [amplitude_apply]
  fin_cases i
  · exact div_pos (num_0_positive ht) (den_positive ht)
  · exact div_pos (num_1_positive ht) (den_positive ht)
  · exact div_pos (num_2_positive ht) (den_positive ht)
  · exact div_pos (num_3_positive ht) (den_positive ht)

theorem amplitude_lt_half {t : ℝ} (ht : t ∈ Ioo lower upper) (i : Fin 4) :
    amplitude t i < 1/2 := by
  rw [amplitude_apply,div_lt_iff₀ (den_positive ht)]
  fin_cases i <;> dsimp only
  · have h := half_0_positive ht
    norm_num [clearedNumeratorVector] at h ⊢
    linarith
  · have h := half_1_positive ht
    norm_num [clearedNumeratorVector] at h ⊢
    linarith
  · have h := half_2_positive ht
    norm_num [clearedNumeratorVector] at h ⊢
    linarith
  · have h := half_3_positive ht
    norm_num [clearedNumeratorVector] at h ⊢
    linarith

theorem amplitude_largest {t : ℝ} (ht : t ∈ Ioo lower upper) :
    amplitude t 1<amplitude t 0 ∧ amplitude t 2<amplitude t 0 ∧ amplitude t 3<amplitude t 0 := by
  simp only [amplitude_apply,div_lt_div_iff_of_pos_right (den_positive ht)]
  have h1 := difference_1_positive ht
  have h2 := difference_2_positive ht
  have h3 := difference_3_positive ht
  constructor
  · linarith
  · constructor <;> linarith

theorem amplitude_relation {t : ℝ} (_ht : t ∈ Ioo lower upper) (hf : thetaPoly.aeval t=0) :
    amplitude t 1*amplitude t 2=amplitude t 0*amplitude t 3 := by
  have hid : clearedNumeratorVector t 1*clearedNumeratorVector t 2-
      clearedNumeratorVector t 0*clearedNumeratorVector t 3 = (-540)*thetaPoly.aeval t := by
    norm_num [clearedNumeratorVector,thetaPoly,map_ofNat]
    ring
  rw [hf,mul_zero] at hid
  simp only [amplitude_apply]
  rw [div_mul_div_comm,div_mul_div_comm]
  congr 1
  linarith only [hid]

theorem tau_bounds {t : ℝ} (ht : t ∈ Ioo lower upper) : 0<tau t ∧ tau t<2/5 := by
  constructor
  · exact div_pos (tau_num_positive ht) (tau_den_positive ht)
  · unfold tau
    rw [div_lt_iff₀ (tau_den_positive ht)]
    have h := tau_upper_positive ht
    linarith

theorem tau_equation {t : ℝ} (ht : t ∈ Ioo lower upper) :
    (14/3)*amplitude t 1*tau t =
      (-371/180-2*t/3)*amplitude t 0+(239/180)*amplitude t 1+
      (71/54)*amplitude t 2-(71/90)*amplitude t 3+2/3 := by
  have hD := ne_of_gt (den_positive ht)
  have hT := ne_of_gt (tau_den_positive ht)
  simp only [amplitude_apply,tau]
  field_simp
  norm_num [clearedNumeratorVector,tauNumerator,tauDenominator,denPoly,map_ofNat]
  ring

theorem orbit_masses_positive {t : ℝ} (ht : t ∈ Ioo lower upper) (o : Fin 14) :
    0<orbitMass t (tau t) o := by
  obtain ⟨hl,hu⟩ := coarse_interval ht
  obtain ⟨hlo,hhi⟩ := tau_bounds ht
  fin_cases o <;> norm_num [orbitMass] <;> linarith

end DegreeSix.Coupling

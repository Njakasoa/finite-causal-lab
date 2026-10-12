#!/usr/bin/env python3
"""Positive Bernstein witnesses on [1/40,3/100], checked by Lean ring/positivity."""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
from math import comb
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'formal/degree_six'))
from generate_certificates import sub,mul,scale
sys.path.insert(0,str(Path(__file__).resolve().parent))
def rat(q):
 q=Q(q); return str(q.numerator) if q.denominator==1 else f'({q.numerator}/{q.denominator})'
def poly(p,v='t'):
 return ' + '.join(f'({rat(x)})'+('' if k==0 else f'*{v}'+('' if k==1 else f'^{k}')) for k,x in enumerate(p) if x) or '0' 
D=json.loads((ROOT/'experiments/round52_candidate/algebra.json').read_text())
nums=[[Q(c)*4100625 for c in D['potential_numerators'][i]] for i in [0,2,3,4]]
den=[Q(c)*4100625 for c in D['determinant']]
tn=[Q(c)*4100625 for c in D['tau_numerator']];td=[Q(c)*4100625 for c in D['tau_denominator']]
items=[('den_positive',den,'denPoly.aeval t','denPoly, map_ofNat')]
items += [(f'num_{i}_positive',n,f'clearedNumeratorVector t {i}','clearedNumeratorVector') for i,n in enumerate(nums)]
items += [(f'half_{i}_positive',sub(scale(den,Q(1,2)),n),f'denPoly.aeval t/2-clearedNumeratorVector t {i}','denPoly, clearedNumeratorVector, map_ofNat') for i,n in enumerate(nums)]
items += [(f'difference_{i}_positive',sub(nums[0],nums[i]),f'clearedNumeratorVector t 0-clearedNumeratorVector t {i}','clearedNumeratorVector') for i in [1,2,3]]
items += [('tau_num_positive',tn,'tauNumerator t','tauNumerator'),('tau_den_positive',td,'tauDenominator t','tauDenominator'),('tau_upper_positive',sub(scale(td,Q(2,5)),tn),'(2/5)*tauDenominator t-tauNumerator t','tauDenominator, tauNumerator')]
text='''import DegreeSix.CouplingData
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

'''
for name,p,lhs,defs in items:
 a,b=Q(1,40),Q(3,100);n=len(p)-1
 shifted=[sum(p[i]*comb(i,j)*a**(i-j)*(b-a)**j for i in range(j,n+1)) for j in range(n+1)]
 beta=[sum(shifted[j]*Q(comb(k,j),comb(n,j)) for j in range(k+1)) for k in range(n+1)]
 assert min(beta)>2
 eps=Q(int(min(beta)/2));cs=[(beta[k]-eps)*comb(n,k)/(b-a)**n for k in range(n+1)]
 assert all(c>0 for c in cs)
 rhs=rat(eps)+' + '+' + '.join(f'({rat(c)})*(t-1/40)^{k}*(3/100-t)^{n-k}' for k,c in enumerate(cs))
 text+=f'''theorem {name} {{t : ℝ}} (ht : t ∈ Ioo lower upper) : 0 < {lhs} := by
  obtain ⟨hl,hu⟩ := coarse_interval ht
  have ha : 0 ≤ t-1/40 := by linarith
  have hb : 0 ≤ 3/100-t := by linarith
  have hid : {lhs} = {rhs} := by
    norm_num [{defs}]
    ring
  rw [hid]
  positivity

'''
H=sub(mul(nums[1],nums[2]),mul(nums[0],nums[3]));f=list(map(Q,D['theta_polynomial']));k=H[0]/f[0];assert H==scale(f,k)
text+=f'''theorem amplitude_apply (t : ℝ) (i : Fin 4) :
    amplitude t i=clearedNumeratorVector t i/denPoly.aeval t := by
  simp [amplitude,div_eq_mul_inv,mul_comm]

theorem amplitude_positive {{t : ℝ}} (ht : t ∈ Ioo lower upper) (i : Fin 4) :
    0 < amplitude t i := by
  rw [amplitude_apply]
  fin_cases i
'''
for i in range(4):text+=f'  · exact div_pos (num_{i}_positive ht) (den_positive ht)\n'
text+='''
theorem amplitude_lt_half {t : ℝ} (ht : t ∈ Ioo lower upper) (i : Fin 4) :
    amplitude t i < 1/2 := by
  rw [amplitude_apply,div_lt_iff₀ (den_positive ht)]
  fin_cases i <;> dsimp only
'''
for i in range(4): text+=f'  · have h := half_{i}_positive ht\n    norm_num [clearedNumeratorVector] at h ⊢\n    linarith\n'
text+='''
theorem amplitude_largest {t : ℝ} (ht : t ∈ Ioo lower upper) :
    amplitude t 1<amplitude t 0 ∧ amplitude t 2<amplitude t 0 ∧ amplitude t 3<amplitude t 0 := by
  simp only [amplitude_apply,div_lt_div_iff_of_pos_right (den_positive ht)]
'''
text+='  have h1 := difference_1_positive ht\n  have h2 := difference_2_positive ht\n  have h3 := difference_3_positive ht\n  constructor\n  · linarith\n  · constructor <;> linarith\n'
text+=f'''
theorem amplitude_relation {{t : ℝ}} (_ht : t ∈ Ioo lower upper) (hf : thetaPoly.aeval t=0) :
    amplitude t 1*amplitude t 2=amplitude t 0*amplitude t 3 := by
  have hid : clearedNumeratorVector t 1*clearedNumeratorVector t 2-
      clearedNumeratorVector t 0*clearedNumeratorVector t 3 = ({rat(k)})*thetaPoly.aeval t := by
    norm_num [clearedNumeratorVector,thetaPoly,map_ofNat]
    ring
  rw [hf,mul_zero] at hid
  simp only [amplitude_apply]
  rw [div_mul_div_comm,div_mul_div_comm]
  congr 1
  linarith only [hid]

theorem tau_bounds {{t : ℝ}} (ht : t ∈ Ioo lower upper) : 0<tau t ∧ tau t<2/5 := by
  constructor
  · exact div_pos (tau_num_positive ht) (tau_den_positive ht)
  · unfold tau
    rw [div_lt_iff₀ (tau_den_positive ht)]
    have h := tau_upper_positive ht
    linarith

theorem tau_equation {{t : ℝ}} (ht : t ∈ Ioo lower upper) :
    (14/3)*amplitude t 1*tau t =
      (-371/180-2*t/3)*amplitude t 0+(239/180)*amplitude t 1+
      (71/54)*amplitude t 2-(71/90)*amplitude t 3+2/3 := by
  have hD := ne_of_gt (den_positive ht)
  have hT := ne_of_gt (tau_den_positive ht)
  simp only [amplitude_apply,tau]
  field_simp
  norm_num [clearedNumeratorVector,tauNumerator,tauDenominator,denPoly,map_ofNat]
  ring

theorem orbit_masses_positive {{t : ℝ}} (ht : t ∈ Ioo lower upper) (o : Fin 14) :
    0<orbitMass t (tau t) o := by
  obtain ⟨hl,hu⟩ := coarse_interval ht
  obtain ⟨hlo,hhi⟩ := tau_bounds ht
  fin_cases o <;> norm_num [orbitMass] <;> linarith

end DegreeSix.Coupling
'''
p=ROOT/'formal/degree_six/DegreeSix/CouplingSigns.lean'
if '--check' in sys.argv: assert p.read_text()==text
else:p.write_text(text)
print('15 positive polynomial witnesses; critical relation factor',k)

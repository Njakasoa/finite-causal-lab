"""Necessary closed profile domains from exact projected margins."""
from fractions import Fraction as F
from experiments.round64_double.domain import eliminate,mass_row
from experiments.round65_separator.domain import build
from .model import normalized_data

def domain(index,sign,eh,lh,order):
    _,hard,soft=normalized_data(index,sign,eh,lh,order)
    hard_rows=eliminate([mass_row(m)+(d,)for _,_,m,d in hard],1)
    soft_rows=eliminate([mass_row(m)+(d,)for _,_,m,d in soft],1)
    la,ha,lb,hb=(2,1,1,2)if sign==1 else (1,2,2,1)
    base=[(0,0,0,1,0),(0,0,0,0,1),(0,0,0,2,-1),(0,0,0,-1,2),(0,1,0,-la,0),(1,-1,0,-ha,0),(0,0,1,0,-lb),(1,0,-1,0,-hb)]
    return build(sorted(set(tuple(map(F,r))for r in base+hard_rows+soft_rows)))

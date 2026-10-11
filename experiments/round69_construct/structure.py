"""Exact resultants and direct univariate Bernstein review for round69."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, lcm
from pathlib import Path
import json
import signal
import time

from experiments.round69_construct.search import fixed, split, primitive, mul, add, scale, count
from experiments.round68.model import reconstruct
from experiments.round62_pure_cube.universal_polynomial import Poly, variable

HERE = Path(__file__).resolve().parent


def bernstein(poly, low=F(1, 2), high=F(1)):
    n = len(poly)-1
    monomials = [sum((poly[j] * comb(j,k) * low**(j-k) * (high-low)**k for j in range(k,n+1)), F(0)) for k in range(n+1)]
    return [sum((monomials[k] * F(comb(i,k),comb(n,k)) for k in range(i+1)), F(0)) for i in range(n+1)]


def primitive_multi(poly):
    denominator = lcm(*(v.denominator for v in poly.terms.values()))
    divisor = gcd(*(int(v*denominator) for v in poly.terms.values()))
    return poly * F(denominator,divisor)


def remove_monomial(poly):
    powers = tuple(min(key[i] for key in poly.terms) for i in range(6))
    return powers, Poly({tuple(a-b for a,b in zip(key,powers)):v for key,v in poly.terms.items()})


def t_coeff(poly, degree):
    return Poly({key[:-1]+(0,):v for key,v in poly.terms.items() if key[-1]==degree})


def record(poly):
    return [{'powers':list(key),'coefficient':str(value)} for key,value in sorted(poly.terms.items())]


def main():
    signal.alarm(540)
    started = time.monotonic()
    data = json.loads((HERE/'search12.json').read_text())
    models = {(i,s):reconstruct(i,s,1,0,1) for i,s in product((114,115),(-1,1))}
    rows, counters = [], Counter()
    for item in data['completed_profile_cases']:
        if item['status'] != 'all_resultant_roots_classified':
            continue
        l,r,a0,b0,s = item['profile']; index=item['index']
        point = F(a0,l),F(b0,r),F(1,l),F(1,r)
        angular=split(fixed(models[index,s]['angular'],point)); radial=split(fixed(models[index,s]['radial'],point))
        resultant=primitive(add(mul(angular[0],radial[1]),scale(mul(angular[1],radial[0]),-1)))
        coefficients=bernstein(resultant)
        positive=all(x>=0 for x in coefficients) and any(x>0 for x in coefficients)
        negative=all(x<=0 for x in coefficients) and any(x<0 for x in coefficients)
        verdict='positive_bernstein' if positive else 'negative_bernstein' if negative else 'mixed_bernstein'
        counters[verdict]+=1; counters[f'{index}_{s}:{verdict}']+=1
        counters['zero_angular_t_slope']+=not any(angular[1])
        counters['zero_radial_t_slope']+=not any(radial[1])
        rows.append(dict(profile=item['profile'],index=index,angular=angular,radial=radial,resultant=resultant,bernstein=coefficients,verdict=verdict,sturm_roots_open=count(resultant,F(1,2),F(1))))
    p,a,t=variable(2),variable(4),variable(5)
    replacements=((1-p)*F(1,3),(2+p)*F(1,3),p,p,a,t)
    model=models[114,-1]
    family={name:primitive_multi(model[name].substitute(replacements)) for name in ('angular','radial','N_h','N_s','C_t','R_t')}
    reduced={}; factors={}
    for name,poly in family.items():
        powers,quotient=remove_monomial(poly)
        factors[name]=list(powers);reduced[name]=quotient
    angular0,angular1=(t_coeff(reduced['angular'],i) for i in (0,1))
    radial0,radial1=(t_coeff(reduced['radial'],i) for i in (0,1))
    resultant=primitive_multi(angular0*radial1-angular1*radial0)
    powers,quotient=remove_monomial(resultant)
    family_output=dict(parameters='l=r=3n+1,a0=n,b0=2n+1,s=-1,n>=1; p=q=1/(3n+1)',monomial_factors=factors,reduced={name:record(poly) for name,poly in reduced.items()},resultant_monomial_factor=list(powers),resultant_quotient=record(quotient))
    out=dict(status='EXACT_RESULTANT_STRUCTURE_REVIEW',counts=dict(counters),rows=rows,diagonal_114_minus=family_output,elapsed_seconds=time.monotonic()-started)
    (HERE/'structure12.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps(dict(counts=dict(counters),diagonal_114_minus=family_output,elapsed_seconds=out['elapsed_seconds']),default=str),flush=True)


if __name__=='__main__':main()

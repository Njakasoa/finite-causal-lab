"""Exact factor ledger for general angular/radial resultants.

No floating point, no discovery/LP. Every reported division is multiplied
back. Coefficients use the frozen polynomial representation only.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, lcm
from pathlib import Path
import hashlib
import json
import signal
import time

from experiments.round62_pure_cube.universal_polynomial import Poly, variable
from experiments.round68.model import reconstruct
from experiments.round68_review.full_stationarity import mass_polynomials

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def primitive(poly):
    denominator=lcm(*(value.denominator for value in poly.terms.values()))
    divisor=gcd(*(int(value*denominator) for value in poly.terms.values()))
    scalar=F(denominator,divisor)
    return poly*scalar,scalar


def t_coefficient(poly,degree):
    return Poly({key[:-1]+(0,):value for key,value in poly.terms.items() if key[-1]==degree})


def divide(poly, divisor):
    """Exact sparse multivariate long division, lexicographic order."""
    remainder=dict(poly.terms); quotient={}
    leading=max(divisor.terms); leading_value=divisor.terms[leading]
    while remainder:
        key=max(remainder)
        if any(a<b for a,b in zip(key,leading)):
            return None
        power=tuple(a-b for a,b in zip(key,leading)); value=remainder[key]/leading_value
        quotient[power]=quotient.get(power,F(0))+value
        for dkey,dvalue in divisor.terms.items():
            rkey=tuple(a+b for a,b in zip(power,dkey))
            updated=remainder.get(rkey,F(0))-value*dvalue
            if updated:remainder[rkey]=updated
            else:remainder.pop(rkey,None)
    out=Poly(quotient)
    assert not(poly-divisor*out).terms
    return out


def monomial(poly):
    factors=tuple(min(key[i] for key in poly.terms) for i in range(6))
    quotient=Poly({tuple(a-b for a,b in zip(key,factors)):v for key,v in poly.terms.items()})
    return factors,quotient


def record(poly):
    return [{'powers':list(key),'coefficient':str(value)} for key,value in sorted(poly.terms.items())]


def tensor_bernstein(poly,axes,bounds):
    """Direct affine expansion, then combinatorial monomial conversion."""
    assert all(not power for key in poly.terms for i,power in enumerate(key) if i not in axes)
    degrees=tuple(max(key[i] for key in poly.terms) for i in axes)
    monomials={}
    for key,value in poly.terms.items():
        for powers in product(*(range(key[axis]+1) for axis in axes)):
            coefficient=value
            for axis,power,(low,high) in zip(axes,powers,bounds):
                coefficient*=comb(key[axis],power)*low**(key[axis]-power)*(high-low)**power
            monomials[powers]=monomials.get(powers,F(0))+coefficient
    coefficients={}
    for target in product(*(range(n+1) for n in degrees)):
        coefficients[target]=sum((value*product_fraction(F(comb(i,k),comb(n,k)) for i,k,n in zip(target,powers,degrees)) for powers,value in monomials.items() if all(k<=i for k,i in zip(powers,target))),F(0))
    return degrees,coefficients


def product_fraction(values):
    out=F(1)
    for value in values:out*=value
    return out


def main():
    signal.alarm(540);started=time.monotonic()
    p,q,a,t=map(variable,(2,3,4,5));rows=[]
    for index,sign in product((114,115),(-1,1)):
        model=reconstruct(index,sign,1,0,1)
        independent=mass_polynomials(index,sign,1,0,1)
        for name in ('angular','radial'):
            assert not(model[name]-independent[name]).terms
        angular=model['angular'];radial=model['radial']
        assert max(key[5] for key in angular.terms)<=1 and max(key[5] for key in radial.terms)<=1
        E=t_coefficient(angular,0)*t_coefficient(radial,1)-t_coefficient(angular,1)*t_coefficient(radial,0)
        current=E;factors=[]
        for name,divisor in [('C',model['C_t']),('S',p+q)]:
            exponent=0
            while (quotient:=divide(current,divisor)) is not None:
                current=quotient;exponent+=1
            factors.append({'factor':name,'exponent':exponent,'polynomial':record(divisor)})
        powers,current=monomial(current)
        current,scalar=primitive(current)
        multiplier=Poly({powers:F(1)})
        for item in factors:
            divisor=Poly({tuple(row['powers']):F(row['coefficient']) for row in item['polynomial']})
            multiplier*=divisor**item['exponent']
        assert not(E*scalar-multiplier*current).terms
        row=dict(index=index,sign=sign,context=[1,0,1],original_terms=len(E.terms),divisions=factors,monomial_factor=list(powers),positive_primitive_scalar=str(scalar),quotient_terms=len(current.terms),quotient=record(current),factor_identity_verified=True,independent_reconstruction_equal=True)
        if (index,sign)==(114,-1):
            replacements=((1-p)*F(1,3),(2+p)*F(1,3),p,p,a,t)
            diagonal=model['angular'].substitute(replacements)
            radial_diagonal=model['radial'].substitute(replacements)
            E_diagonal=t_coefficient(diagonal,0)*t_coefficient(radial_diagonal,1)-t_coefficient(diagonal,1)*t_coefficient(radial_diagonal,0)
            diagonal_factors,E_reduced=monomial(E_diagonal)
            E_reduced,diagonal_scalar=primitive(E_reduced)
            degrees,coefficients=tensor_bernstein(E_reduced,(2,4),((F(0),F(1,4)),(F(1,2),F(1))))
            row['diagonal']=dict(parameters='l=r=3n+1,a0=n,b0=2n+1,s=-1,n>=1',p_interval=['0','1/4'],a_interval=['1/2','1'],monomial_factor=list(diagonal_factors),positive_primitive_scalar=str(diagonal_scalar),quotient=record(E_reduced),bernstein_degrees=list(degrees),bernstein=[{'indices':list(key),'value':str(value)} for key,value in sorted(coefficients.items())],minimum_bernstein=str(min(coefficients.values())),strict_positive=all(value>0 for value in coefficients.values()))
        rows.append(row)
    scan=json.loads((HERE/'structure12.json').read_text())
    assert all(all(F(x)>0 for x in row['bernstein']) for row in scan['rows'])
    out=dict(status='EXACT_FACTORED_RESULTANTS',variables=['alpha','rho','p','q','a','t'],rows=rows,bounded_97_all_bernstein_strict=True,elapsed_seconds=time.monotonic()-started)
    deps=['experiments/round68/model.py','experiments/round68_review/full_stationarity.py']
    out['dependencies_sha256']={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in deps}
    (HERE/'resultants.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'rows':[{key:value for key,value in row.items() if key not in ('quotient','diagonal','divisions')}|{'divisions':[(item['factor'],item['exponent']) for item in row['divisions']],'diagonal':{key:value for key,value in row.get('diagonal',{}).items() if key not in ('quotient','bernstein')}} for row in rows],'elapsed_seconds':out['elapsed_seconds']},default=str),flush=True)


if __name__=='__main__':main()

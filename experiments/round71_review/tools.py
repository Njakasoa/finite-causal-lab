"""Local exact polynomial substitutions and tensor Bernstein tools71."""
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from math import comb,factorial,lcm,prod
from experiments.round62_pure_cube.universal_polynomial import Poly,variable


def append(out,key,value):
    if value:
        out[key]=out.get(key,0)+value
        if not out[key]:del out[key]


def record(poly):
    terms=poly.terms if isinstance(poly,Poly) else poly
    return [[list(k),str(v)] for k,v in sorted(terms.items()) if v]


def digest(poly):return sha256(json.dumps(record(poly),separators=(',',':')).encode()).hexdigest()


def branch(poly,k):
    """alpha=p=z*q,rho=1-k*q; new axes z,q,a,t,zeta,unused."""
    out={}
    for (alpha,rho,p,q,a,t),value in poly.terms.items():
        for j in range(rho+1):
            append(out,(alpha+p,alpha+p+q+j,a,t,0,0),value*comb(rho,j)*(-k)**j)
    return Poly(out)


def coefficient(poly,axis,degree):
    out={}
    for key,value in poly.terms.items():
        if key[axis]==degree:
            power=list(key);power[axis]=0;append(out,tuple(power),value)
    return Poly(out)


def strip(poly,axis):
    power=min((key[axis] for key in poly.terms),default=0)
    out={}
    for key,value in poly.terms.items():
        new=list(key);new[axis]-=power;out[tuple(new)]=value
    return Poly(out),power


def exposure(poly):
    """t=1+(a-a²)*w, new axis3 w; source polynomial affine in t."""
    assert all(k[3]<=1 for k in poly.terms)
    a,w=variable(2),variable(3)
    return coefficient(poly,3,0)+coefficient(poly,3,1)*(1+(a-a*a)*w)


def clear_q(poly,k):
    """q=v/(4k-2z), multiplied by positive (4k-2z)^degree_q."""
    z,v=variable(0),variable(1);L=4*k-2*z
    degree=max((key[1] for key in poly.terms),default=0)
    out=Poly(0)
    for j in range(degree+1):out+=coefficient(poly,1,j)*(v**j)*(L**(degree-j))
    return out,degree


def affine_boxes(poly,bounds):
    """Independent direct binomial substitution on specified axes."""
    out={}
    for key,value in poly.terms.items():
        partial={key:value}
        for axis,(low,high) in sorted(bounds.items()):
            updated={}
            for powers,v in partial.items():
                n=powers[axis]
                for j in range(n+1):
                    q=list(powers);q[axis]=j
                    append(updated,tuple(q),v*comb(n,j)*low**(n-j)*(high-low)**j)
            partial=updated
        for powers,v in partial.items():append(out,powers,v)
    return Poly(out)


@lru_cache(None)
def weights(degree,power):
    return tuple((i,factorial(degree-power)*factorial(i)//factorial(i-power)) for i in range(power,degree+1))


def tensor(poly,check_inverse=True,degrees_override=None,include_coefficients=False):
    """Positive factorial scaling, sequential exact one-axis conversions."""
    degrees=tuple(max((key[i] for key in poly.terms),default=0) for i in range(6))
    if degrees_override is not None:
        assert len(degrees_override)==6 and all(a<=b for a,b in zip(degrees,degrees_override))
        degrees=tuple(degrees_override)
    scale=lcm(*(v.denominator for v in poly.terms.values())) if poly.terms else 1
    current={key:int(value*scale) for key,value in poly.terms.items()}
    for axis,degree in enumerate(degrees):
        out={}
        for powers,value in current.items():
            for i,weight in weights(degree,powers[axis]):
                key=list(powers);key[axis]=i;append(out,tuple(key),value*weight)
        current=out;scale*=factorial(degree)
    if check_inverse:
        inverse=current
        for axis,degree in enumerate(degrees):
            groups={}
            for powers,value in inverse.items():
                key=list(powers);i=key[axis];key[axis]=0
                groups.setdefault(tuple(key),{})[i]=value
            out={}
            for powers,table in groups.items():
                for j in range(degree+1):
                    value=comb(degree,j)*sum(comb(j,i)*(-1)**(j-i)*table.get(i,0) for i in range(j+1))
                    key=list(powers);key[axis]=j;append(out,tuple(key),value)
            inverse=out
        assert inverse=={k:int(v*scale) for k,v in poly.terms.items()}
    positives=sum(v>0 for v in current.values());negatives=sum(v<0 for v in current.values())
    result={'degrees':list(degrees),'coefficient_slots':prod(d+1 for d in degrees),
        'positive_coefficients':positives,'negative_coefficients':negatives,
        'minimum_coefficient':str(F(min(current.values(),default=0),scale)),
        'maximum_coefficient':str(F(max(current.values(),default=0),scale)),
        'rational_coefficient_sha256':digest({k:F(v,scale) for k,v in current.items()}),
        'negative_examples':[[list(k),str(F(v,scale))] for k,v in sorted(current.items()) if v<0][:12],
        'inverse_basis_identity':'PASS' if check_inverse else 'NOT_CHECKED'}
    if include_coefficients:result['coefficients']=record({k:F(v,scale) for k,v in current.items()})
    return result

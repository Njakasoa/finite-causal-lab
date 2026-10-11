"""Scalar-moment reconstruction of all fourteen masses on a mixed face.

Variables alpha,rho,p=1/l,q=1/r,a=z/x,b=u/x.  The two angles are distinct.
Only historical Poly arithmetic, scalar cell sums and frozen SC51 data are
used.  No new round72 construction or review implementation is imported.
"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json
from experiments.round62_pure_cube.universal_polynomial import Poly, variable
from experiments.round64_double.model import cell_sum

ROOT = Path(__file__).resolve().parents[2]


def dot(left, right):
    return sum((x*y for x,y in zip(left,right)), Poly(0))


def raw_row(layer, kind, cell):
    if kind == 'cube':
        i,j,k = cell
        return (i,1,j,k,0) if layer == 1 else (j,1,i,0,k)
    n,L = cell
    return (n,0,0,0,L) if layer == 1 else (0,2,n,L,0)


@lru_cache(None)
def catalogue():
    source = json.loads((ROOT/'experiments/round51/soft_orders.json').read_text())['supports']
    inventory = json.loads((ROOT/'experiments/round64_review/inventory.json').read_text())['supports']
    out = {}
    for item in inventory:
        if item['family'] != 'mixed':
            continue
        index = item['source_index']
        row = source[index]
        assert row['rank'] == 6 and len(row['cells']) == 7 and len(row['kernel']) == 1
        cubes = {tuple(ix) for kind,ix in row['cells'] if kind == 'cube'}
        lines = {tuple(ix) for kind,ix in row['cells'] if kind == 'line'}
        fibers = [(j,k) for j in (0,1) for k in (0,1)
                  if (0,j,k) in cubes and (1,j,k) in cubes]
        pairs = [(e,L) for e in (0,1) for L in (0,1)
                 if (e,L) in lines and (e+1,L) in lines]
        (J,K), = fibers
        (e,L), = pairs
        contexts = sorted({(eh,lh,0 if eh == lh else order)
            for eh,lh,order,unused in item['contexts_after_t1_second_pair_filter']})
        assert all(K == 1-lh for eh,lh,order in contexts)
        out[index] = dict(source=row,J=J,K=K,e=e,L=L,contexts=contexts)
    assert len(out) == 42 and sum(len(v['contexts']) for v in out.values()) == 48
    return out


def reconstruct(index, sign, eh, lh, order):
    item = catalogue()[index]
    assert sign in (-1,1) and (eh,lh,order) in item['contexts']
    alpha,rho,p,q,a,b = map(variable,range(6))
    als,rhs,S = alpha-sign*p,rho+sign*q,p+q
    J,K,e,L = (item[k] for k in ('J','K','e','L'))
    d = 2*lh-1
    t = d*(J-eh+a*b-e*a-L*b)
    V = (Poly(1),eh+lh*t-a*b,a,b,t)
    x,y,z,u,w = V
    assert not (y+e*a+L*b-J-K*t).terms
    other = (2*eh if eh == lh else (1 if order < 0 else 2*lh))
    pair = rhs if lh else 1-rhs
    Q = 2-2*rho-2*als
    nu = 4*alpha-Q
    upper = nu-eh*pair-other*(1-pair)
    hard = [('cube',(1,0,0),Q,F(1)),
            ('cube',(0,1,0),2*rho,F(-1)),
            ('cube',(0,0,1),2*als,F(-1)),
            ('cube',(0,1,1),Poly(0),F(1)),
            ('line',(eh,lh),pair-upper,F(1)),
            ('line',(eh+1,lh),upper,F(-1)),
            ('line',(other,1-lh),1-pair,F(0))]
    source = item['source']
    values = (Poly(1),alpha,rho,als,rhs)
    soft = [(kind,tuple(ix),dot(part,values),F(source['kernel'][0][i]))
        for i,((kind,ix),part) in enumerate(zip(source['cells'],source['particular']))]
    anchor, direction = next((mass,k) for kind,ix,mass,k in soft
                              if kind == 'line' and ix == (e+1,L))
    assert direction
    soft = [(kind,ix,mass-anchor*(k/direction),k/direction) for kind,ix,mass,k in soft]
    assert not next(m for kind,ix,m,k in soft if kind == 'line' and ix == (e+1,L)).terms
    H,Js = 3*S*(2*q-p),3*S*(2*p-q)
    diagonal = 2*q*alpha*x*x+2*p*(1-rho)*y*y+2*p*rho*(y+z)**2+q*als*u*u+p*rhs*w*w
    U = q*alpha*x+p*y+p*rho*z-q*als*u-p*rhs*w
    W = -2*alpha*x+2*y+2*rho*z-als*u+rhs*w
    r = [54*S*q*alpha*x,54*S*p*(y+rho*z),54*S*p*rho*(y+z),
         27*S*q*als*u,27*S*p*rhs*w]
    r = [v-18*U*du-2*S*S*W*dw for v,du,dw in
         zip(r,(q*alpha,p,p*rho,-q*als,-p*rhs),(-2*alpha,2,2*rho,-als,rhs))]
    sums, changes = [],[]
    for layer,cells,slope in ((1,hard,2*q-p),(2,soft,2*p-q)):
        sums.append(sum((mass*cell_sum(layer,kind,ix,V)**2
                         for kind,ix,mass,k in cells),Poly(0)))
        variation = sum((k*cell_sum(layer,kind,ix,V)**2
                         for kind,ix,mass,k in cells),Poly(0))
        assert not variation.terms
        change = [Poly(0) for _ in range(5)]
        for kind,ix,mass,k in cells:
            row = raw_row(layer,kind,ix)
            value = cell_sum(layer,kind,ix,V)
            assert not (value-dot(row,V)).terms
            for j in range(5):
                r[j] -= 3*S*slope*mass*value*row[j]
                change[j] -= 3*S*slope*k*value*row[j]
        changes.append(tuple(change))
    nh = (eh+a*b,Poly(-1),-b,-a,Poly(lh))
    ns = tuple(map(Poly,(-J,1,e,L,-K)))
    for got,expected in zip(changes[0],(H*v for v in nh)):
        assert not (got-expected).terms
    for got,expected in zip(changes[1],(-a*Js*v for v in ns)):
        assert not (got-expected).terms
    A = 27*S*diagonal-3*S*((2*q-p)*sums[0]+(2*p-q)*sums[1])-18*U*U-2*S*S*W*W
    assert not (A-dot(V,r)).terms
    charge = (6*q*alpha*(1-alpha)+2*sign*p*q*alpha,-2*sign*p*q,
              6*p*rho*(1-rho)-2*sign*p*q*rho,
              q*als*(3*(1-alpha)+sign*p),p*rhs*(3*(1-rho)-sign*q))
    B = dot(V,charge)
    Ct = charge[4]+lh*charge[1]
    expected = (p*(1-rho-sign*q)*(3*rho+sign*q) if lh else charge[4])
    assert not (Ct-expected).terms
    assert not (B-charge[0]-charge[1]*(eh-a*b)-charge[2]*a-charge[3]*b-Ct*t).terms
    Va,Vb = (tuple(v.derivative(axis) for v in V) for axis in (4,5))
    for axis,tangent in ((4,Va),(5,Vb)):
        assert not (A.derivative(axis)-2*dot(tangent,r)).terms
        assert not (B.derivative(axis)-dot(tangent,charge)).terms
    Ga,Gb = (2*B.derivative(axis)*A-B*A.derivative(axis) for axis in (4,5))
    residual = tuple(A*c-B*v for c,v in zip(charge,r))
    Nh = d*(residual[4]+K*residual[1])
    Ns = -d*(residual[4]+lh*residual[1])
    cleared = tuple(2*(v-Nh*h+Ns*s) for v,h,s in zip(residual,nh,ns))
    target = (-a*Ga-b*Gb,Poly(0),Ga,Gb,Poly(0))
    for got,expected in zip(cleared,target):
        assert not (got-expected).terms
    masses = []
    for layer,cells,denominator,numerator in ((1,hard,H*B,Nh),(2,soft,a*Js*B,Ns)):
        for kind,ix,base,k in cells:
            masses.append(dict(layer=layer,kind=kind,cell=ix,base=base,direction=k,
                denominator=denominator,numerator=denominator*base+k*numerator))
    return dict(index=index,sign=sign,context=(eh,lh,order),circuit=(J,K,e,L),
        V=V,Va=Va,Vb=Vb,t=t,y=y,A=A,B=B,Ga=Ga,Gb=Gb,r=tuple(r),charge=charge,
        H=H,J=Js,nh=nh,ns=ns,changes=changes,hard=hard,soft=soft,
        residual=residual,Nh=Nh,Ns=Ns,masses=masses,
        scale_bounds={'X':A-6*S*B,'w':A-6*S*t*B},cleared=cleared)

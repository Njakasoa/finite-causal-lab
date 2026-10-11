"""Independent exact interpolation of PC52 moments with proved degree bounds.

This is polynomial identity verification, not empirical sign sampling.
See reconstruction.md for degree bounds before interpolation.
"""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import argparse,json,signal,time
from experiments.round52_cube.model import parameters,matrix
HERE=Path(__file__).resolve().parent


def inverse(a):
    n=len(a);m=[list(row)+[F(i==j) for j in range(n)] for i,row in enumerate(a)]
    for j in range(n):
        k=next(k for k in range(j,n) if m[k][j]);m[k],m[j]=m[j],m[k]
        pivot=m[j][j];m[j]=[v/pivot for v in m[j]]
        for i in range(n):
            if i!=j:
                factor=m[i][j];m[i]=[v-factor*w for v,w in zip(m[i],m[j])]
    return [row[n:] for row in m]


def moment(name,t,size,a,b):
    q=size/(4 if name=='d2_a2' else 6)
    ratio=(4+t)/8 if name=='d2_a2' else (F(1) if name=='d3_a2' else F(2,3))
    p=ratio*q;l=1/p;r=1/q
    marked_low=3 if name=='d3_a3' else 2;missing_high=2 if name=='d2_a2' else 3
    M,d,_=matrix(parameters(l,r,marked_low,r-missing_high,1),79)
    v=[F(1),-a*b,a,b,F(1)];va=[F(0),-b,F(1),F(0),F(0)]
    quadratic=sum(v[i]*M[i][j]*v[j] for i in range(5) for j in range(5))
    derivative=2*sum(va[i]*M[i][j]*v[j] for i in range(5) for j in range(5))
    linear=sum(x*y for x,y in zip(d,v));linear_derivative=sum(x*y for x,y in zip(d,va))
    return 27*p*p*q*q*(p+q)*(2*linear_derivative*quadratic-linear*derivative)


def reconstruct(name):
    bounds=(6,7,2,3) if name=='d2_a2' else (0,7,2,3)
    nodes=[[F(i+1,n+2) for i in range(n+1)] for n in bounds]
    keys=list(product(*(range(n+1) for n in bounds)))
    values={key:moment(name,*(nodes[j][i] for j,i in enumerate(key))) for key in keys}
    for axis,n in enumerate(bounds):
        inv=inverse([[x**k for k in range(n+1)] for x in nodes[axis]])
        transformed={}
        for key in keys:
            transformed[key]=sum(inv[key[axis]][j]*values[key[:axis]+(j,)+key[axis+1:]] for j in range(n+1))
        values=transformed
    values={key:v for key,v in values.items() if v}
    assert all(key[1]>=4 for key in values)
    quotient={(key[0],key[1]-4,key[2],key[3]):v for key,v in values.items()}
    degrees=tuple(max(key[i] for key in quotient) for i in range(4))
    expected_degrees=(5,3,1,3) if name=='d2_a2' else (0,3,1,3)
    assert degrees==expected_degrees
    # Build dense tensor Bernstein coefficients independently.
    coefficients={}
    for key in product(*(range(n+1) for n in degrees)):
        total=F(0)
        for powers,value in quotient.items():
            if all(j<=k for j,k in zip(powers,key)):
                factor=F(1)
                for k,j,n in zip(key,powers,degrees):factor*=F(comb(k,j),comb(n,j))
                total+=value*factor
        coefficients[key]=total
    assert min(coefficients.values())>=0
    anchors=[coefficients[(i,j,0,0)] for i in range(degrees[0]+1) for j in range(degrees[1]+1)]
    assert min(anchors)>0
    # Only after independent reconstruction, compare the symbolic derivation.
    from experiments.round62_pure_cube.certificate79 import family_polynomial
    symbolic,symbolic_degrees,_=family_polynomial(name)
    assert quotient==symbolic and degrees==symbolic_degrees
    return {'family':name,'interpolation_bounds':bounds,'exact_evaluations':len(keys),
            'quotient_degrees':degrees,'power_coefficients':[[list(k),str(v)] for k,v in sorted(quotient.items())],
            'bernstein_coefficients':[[list(k),str(v)] for k,v in sorted(coefficients.items())],
            'positive_coefficients':sum(v>0 for v in coefficients.values()),
            'zero_coefficients':sum(v==0 for v in coefficients.values()),
            'minimum_positive':str(min(v for v in coefficients.values() if v>0)),
            'minimum_profile_anchor':str(min(anchors)),
            'identity_with_independent_symbolic_derivation':True}


def main():
    signal.alarm(540);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'verification.json');args=parser.parse_args()
    families=[reconstruct(name) for name in ('d2_a2','d3_a2','d3_a3')]
    out={'status':'PASS_INDEPENDENT_UNIFORM_CARD79','method':'Exact polynomial identity interpolation with a priori bounds; no numerical roots or sampled sign inference',
         'families':families,'coefficients':sum(c['positive_coefficients']+c['zero_coefficients'] for c in families),
         'positive_coefficients':sum(c['positive_coefficients'] for c in families),'elapsed_seconds':time.monotonic()-start}
    args.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='families'}))
if __name__=='__main__':main()

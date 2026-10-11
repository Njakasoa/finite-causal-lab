"""Independent reconstruction from physical category potentials (no root model import)."""
from fractions import Fraction as F
from itertools import product,combinations
from pathlib import Path
import json
from algebra import add,scale,mul,neg,determinant,primitive,division,pgcd,deriv,value,bound,Field
HERE=Path(__file__).resolve().parent
POP=(6,6,18,2,4,2,8,2)
PER_MODE=((3,3,9,1),(3,3,9,1),(4,2,8,2))
CHARGE=(F(-4,9),F(5,9),F(-2,15),F(13,15))*2
# Category counts are aggregated over the two identical A modes.
def counts(layer,kind,ix):
    q=[0]*8
    if kind=='cube':
        i,j,k=ix
        cats=(i,2+j,4+k) if layer==1 else(j,2+i,6+k)
    else:
        n,k=ix
        cats=(1,)*n+(0,)*(2-n)+(6+k,) if layer==1 else(3,)*n+(2,)*(2-n)+(4+k,)
    for c in cats:q[c]+=1
    return q

def orbits():
    # masses polynomial in theta and tau: [constant, theta, tau].
    hard=[('cube',(1,0,0),(F(17,15),1,0)),('cube',(0,1,0),(F(1,5),-1,0)),
          ('cube',(0,0,1),(F(2,3),-1,0)),('cube',(0,1,1),(0,1,0)),
          ('line',(0,1),(F(2,15),1,0)),('line',(1,1),(F(1,15),-1,0)),
          ('line',(1,0),(F(4,5),0,0))]
    soft=[('cube',(0,0,0),(F(1,5),0,1)),('cube',(0,0,1),(F(2,5),0,0)),
          ('cube',(0,1,0),(1,0,0)),('cube',(1,0,0),(F(2,5),0,-1)),
          ('line',(0,0),(F(2,3),0,-1)),('line',(0,1),(F(1,3),0,0)),
          ('line',(1,0),(0,0,1))]
    return [(layer,kind,ix,tuple(F(v)*factor for v in mass))
            for layer,rows,factor in((1,hard,F(2,3)),(2,soft,F(14,3))) for kind,ix,mass in rows]

def physical_plane():
    # Variables are x,z,u,w and y=0. beta removes the common type contrast.
    raw=((0,0,0,0),(1,0,0,0),(0,0,0,0),(0,1,0,0),
         (0,0,0,0),(0,0,1,0),(0,0,0,0),(0,0,0,1))
    beta=(F(1,3),F(-1,15),F(1,9),F(-1,15))
    out=[]
    for c in range(8):
        average=(F(3,16),F(1,16),0,0) if c<4 else(0,0,F(1,8),F(1,8))
        high=int(c%4>=2)
        out.append(tuple(F(raw[c][j])-average[j]+(high-F(5,8))*beta[j] for j in range(4)))
    return out

def reconstruct():
    Q=physical_plane();M=[[[F(0)] for _ in range(4)] for _ in range(4)]
    def outer(row,weight):
        for i,j in product(range(4),repeat=2):M[i][j]=add(M[i][j],scale(weight,row[i]*row[j]))
    for row,n in zip(Q,POP):outer(row,[3*n])
    tau=[[F(0)]*4 for _ in range(4)]
    for layer,kind,ix,(c,t,u) in orbits():
        cnt=counts(layer,kind,ix);row=[sum(a*q[j] for a,q in zip(cnt,Q)) for j in range(4)]
        outer(row,[-c,-t])
        for i,j in product(range(4),repeat=2):tau[i][j]-=u*row[i]*row[j]
    assert all(v==0 for row in tau for v in row)
    b=[sum(n*d*q[j] for n,d,q in zip(POP,CHARGE,Q)) for j in range(4)]
    D=determinant(M)
    nums=[determinant([[([b[i]] if j==k else M[i][j]) for j in range(4)] for i in range(4)]) for k in range(4)]
    H=add(mul(nums[1],nums[2]),neg(mul(nums[0],nums[3])))
    N=add(*(scale(p,v) for p,v in zip(nums,b)))
    gcd=pgcd(H,D)
    irreducible=primitive(division(H,gcd)[0])
    return Q,M,b,D,nums,H,N,irreducible,gcd

if __name__=='__main__':
    Q,M,b,D,nums,H,N,P,gcd=reconstruct()
    print(json.dumps(dict(b=list(map(str,b)),D=list(map(str,D)),potential_numerators=[list(map(str,q)) for q in nums],H=list(map(str,H)),common_factor=list(map(str,gcd)),polynomial=P,energy_numerator=list(map(str,N))),indent=2))

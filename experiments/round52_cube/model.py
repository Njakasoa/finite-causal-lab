"""Exact raw energy on the four CK51 pure-cube exposed supports."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json, sys
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from stationarity import RAW, orbit, parameters, add, scale, mul, derivative, evaluate, restricted
SOURCE = ROOT/'experiments/round51/soft_orders.json'
INDICES = (78,79,218,219)

def soft_data(index):
    row = json.loads(SOURCE.read_text())['supports'][index]
    return {'cells':[(kind,tuple(ix)) for kind,ix in row['cells']],
            'particular':[[F(x) for x in q] for q in row['particular']],
            'kernel':[[F(x) for x in q] for q in row['kernel']]}

def matrix(pars,index,theta=F(0),phi=F(0)):
    assert index in INDICES
    l,r,a,b,s,m = [pars[k] for k in ('l','r','a','b','s','m')]
    al,rh,als,rhs = [pars[k] for k in ('alpha','rho','alpha_s','rho_s')]
    t1,t2 = pars['t1'],pars['t2']
    q = [2-2*rh-2*als+theta,2*rh-theta,2*als-theta,theta]
    cells = [orbit(1,'cube',(int(j==k==0),j,k),t1*mass)
             for (j,k),mass in zip(((0,0),(1,0),(0,1),(1,1)),q)]
    nu = 4*al-q[0]
    if index in (78,79):
        hard = [((0,0),1-rhs-nu),((1,0),nu),((0,1),rhs)]
    else:
        hard = [((2,0),1-rhs),((1,1),2-nu),((2,1),nu-2+rhs)]
    cells += [orbit(1,'line',ix,t1*mass) for ix,mass in hard]
    soft=soft_data(index)
    point = (1,al,rh,als,rhs)
    for (kind,ix),row,k in zip(soft['cells'],soft['particular'],soft['kernel'][0]):
        mass=sum(x*y for x,y in zip(row,point))+phi*k
        cells.append(orbit(2,kind,ix,t2*mass))
    pop=(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)
    M=[[F(0)]*5 for _ in range(5)]
    def outer(row,k):
        for i,j in product(range(5),repeat=2): M[i][j]+=k*row[i]*row[j]
    for i,count in enumerate(pop): outer(RAW[i],3*count*(2 if i<4 else 1))
    for cell in cells: outer(cell['row'],-cell['weight'])
    outer((a,r,b,-(a-s),-(b+s)),-2/m)
    outer((-2*r*a,2*r*l,2*l*b,-r*(a-s),l*(b+s)),-2*m/(9*l*l*r*r))
    f,g=pars['f'],pars['g']
    linear=[2*a*(1-f),-2*s/3,2*b*(1-g),(a-s)*(1-f),(b+s)*(1-g)]
    return M,linear,cells

def plane(index):
    return [([1],[0]),([0] if index in (78,79) else [2],[0,-1]),
            ([0,1],[0]),([0],[1]),([1],[0])]

def reduction(pars,index):
    M,b,cells=matrix(pars,index);P=plane(index);K=restricted(M,P)
    for theta,phi in ((1,0),(0,1)):
        test,_,_=matrix(pars,index,F(theta),F(phi))
        assert restricted(test,P)==K
    d=[add(*[scale(P[i][a],b[i]) for i in range(5)]) for a in range(2)]
    D=add(mul(K[0][0],K[1][1]),scale(mul(K[0][1],K[0][1]),-1))
    NX=add(mul(K[1][1],d[0]),scale(mul(K[0][1],d[1]),-1))
    NU=add(mul(K[0][0],d[1]),scale(mul(K[0][1],d[0]),-1))
    N=add(mul(d[0],NX),mul(d[1],NU))
    C=add(mul(derivative(N),D),scale(mul(N,derivative(D)),-1))
    return dict(K=K,d=d,D=D,NX=NX,NU=NU,N=N,critical=C)

if __name__=='__main__':
    pars=parameters(12,10,2,6,1)
    for index in INDICES:
        doc=reduction(pars,index)
        print(index,json.dumps({k:[[str(z) for z in q] for q in v] if k=='d' else [str(z) for z in v] for k,v in doc.items() if k not in ('K',)}))

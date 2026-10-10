"""Independent exact primal/dual verification over all ninety central cells."""
from fractions import Fraction as F
from itertools import product,combinations
from pathlib import Path
import json,sys


def require(v,msg):
    if not v:raise ValueError(msg)


def tensor(rows):
    out={}
    for row in rows:
        e=tuple(row['cell']);w=F(row['weight'])
        require(len(e)==3 and all(type(i)is int and 0<=i<5 for i in e),'cell')
        require(sum(i>=3 for i in e) in (1,2) and e not in out and w>0,'support')
        out[e]=w
    return out


def matrix(rows):
    require(len(rows)==3 and all(len(row)==5 for row in rows),'shape')
    return [[F(x) for x in row] for row in rows]


def degrees(B,j=None):
    out=[[F(0)]*5 for _ in range(3)]
    for e,w in B.items():
        if j is None or sum(i>=3 for i in e)==j:
            for t,i in enumerate(e):out[t][i]+=w
    return out


def dot(x,y):return sum(a*b for row,other in zip(x,y) for a,b in zip(row,other))


def apply(B,h):
    out=[[F(0)]*5 for _ in range(3)]
    for e,w in B.items():
        for t,u in combinations(range(3),2):
            v=w*(h[t][e[t]]-h[u][e[u]])
            out[t][e[t]]+=v;out[u][e[u]]-=v
    return out


def check_calendar(B,q,delta):
    require(all(w.denominator==1 for w in B.values()),'integer calendar')
    require(degrees(B)==[[q]*3+[q+1]*2]*3,'calendar margins')
    lower=degrees(B,1);a=4*q-2;gh=[F(2*a,9)]*3+[F(a,6)]*2
    require([[d-gh[i] for i,d in enumerate(row)] for row in lower]==delta,'calendar profile')


def verify(doc):
    require(doc['schema']==1 and doc['parameters']==dict(m=5,T=3,r=2,q_residue=4,period=9),'parameters')
    require(doc['compiled_formalization'] is False,'scope')
    delta=matrix(doc['profile']);h=matrix(doc['inverse_witness'])
    expected=[[F(-1,9),F(-1,9),F(8,9),F(-1,3),F(-1,3)]]+[[F(-1,9)]*3+[F(-1,3),F(2,3)]]*2
    require(delta==expected and all(sum(row)==0 for row in h),'profile or tangent')
    N=dot(delta,delta);require(N==F(doc['norm_squared'])==F(20,9),'norm')
    B=tensor(doc['optimal_tensor']);lower=[[F(8,9)]*3+[F(2,3)]*2]*3;upper=[[1-x for x in row] for row in lower]
    require(degrees(B,1)==lower and degrees(B,2)==upper,'primal degrees')
    require(apply(B,h)==delta,'inverse equation')
    value=dot(delta,h);require(value==F(284,313),'inverse value')
    potential=[matrix(row) for row in doc['potentials']];require(len(potential)==2,'dual layers')
    bound=dot(potential[0],lower)+dot(potential[1],upper);require(bound==value,'dual objective')
    cells=[e for e in product(range(5),repeat=3) if sum(i>=3 for i in e)in(1,2)]
    tight=0
    for e in cells:
        j=sum(i>=3 for i in e);cost=sum((h[t][e[t]]-h[u][e[u]])**2 for t,u in combinations(range(3),2))
        dual=sum(potential[j-1][t][i] for t,i in enumerate(e))
        require(cost<=dual,'pointwise dual inequality')
        if e in B:require(cost==dual,'complementary slackness')
        tight+=int(cost==dual)
    variance=sum(w*sum(delta[t][i] for t,i in enumerate(e))**2 for e,w in B.items())
    require(variance==F(doc['variance'])==F(94,81),'variance')
    eigen=apply(B,delta);ell=3-variance/N
    require(eigen != [[ell*d for d in row] for row in delta],'false eigen shortcut')
    c=F(9,25);ray=c*c*N*N/(10*(3*N-variance));constant=c*c*value/10
    next_bound=c*c*(N+2)**2/(10*(3*(N+2)-variance))
    require(ray==F(doc['ray_bound'])==F(324,27875),'ray bound')
    require(constant==F(doc['optimal_constant'])==F(11502,978125),'constant')
    require(next_bound==F(doc['next_profile_bound']) and ray<constant<next_bound,'separation')
    seed=tensor(doc['seed']);step=tensor(doc['increment']);require(doc['seed_q']==4,'seed q')
    check_calendar(seed,4,delta)
    require(all(w.denominator==1 for w in step.values()),'integer step')
    require(degrees(step,1)==[[8,8,8,6,6]]*3 and degrees(step,2)==[[1,1,1,3,3]]*3,'period nine step')
    require(len(doc['regularized'])==3 and {F(r['epsilon']) for r in doc['regularized']}=={F(1,2),F(1,5),F(1,17)},'regularization coverage')
    checks=0
    for row in doc['regularized']:
        eps=F(row['epsilon']);D=row['period'];mixed=tensor(row['cells'])
        require(type(D)is int and D>0 and D%9==0,'period')
        require(mixed=={e:(1-eps)*B.get(e,0)+eps*(F(2,27) if sum(i>=3 for i in e)==1 else F(1,36)) for e in cells},'regularized mixture')
        require(all((D*w).denominator==1 for w in mixed.values()),'integer block')
        for t in range(D//9):
            for u in (0,1,3):
                grown={e:seed.get(e,0)+t*step.get(e,0)+u*D*mixed[e] for e in cells}
                check_calendar({e:w for e,w in grown.items() if w},4+9*t+u*D,delta);checks+=1
    return dict(verified=True,central_cells=len(cells),primal_cells=len(B),dual_tight_cells=tight,
                recovery_calendars=checks,constant=str(constant),ray_bound=str(ray),strict_gap=str(constant-ray))

if __name__=='__main__':print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))

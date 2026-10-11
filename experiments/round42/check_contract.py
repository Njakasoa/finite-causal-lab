"""Exact lower-support margins, ordering, collision and mark complement."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from phase_tables import supports,RHS


def require(ok,message):
    if not ok: raise ValueError(message)


def column(cell):
    kind,indices=cell
    if kind=='cube':
        I,J,K=indices;return (1,0,J,K,0,I)
    n,L=indices;return (0,1,0,0,L,n)


def rank(matrix):
    a=[list(map(F,row)) for row in matrix];r=0
    for j in range(len(a[0])):
        pivot=next((i for i in range(r,len(a)) if a[i][j]),None)
        if pivot is None:continue
        a[r],a[pivot]=a[pivot],a[r];v=a[r][j];a[r]=[x/v for x in a[r]]
        for i in range(r+1,len(a)):
            v=a[i][j];a[i]=[x-v*y for x,y in zip(a[i],a[r])]
        r+=1
    return r


def add(*polys):
    out={}
    for p in polys:
        for k,v in p.items():out[k]=out.get(k,F(0))+v
    return {k:v for k,v in out.items() if v}


def neg(p):return {k:-v for k,v in p.items()}

def mul(a,b):
    out={}
    for k,v in a.items():
        for j,w in b.items():
            e=tuple(x+y for x,y in zip(k,j));out[e]=out.get(e,F(0))+v*w
    return {k:v for k,v in out.items() if v}


def check():
    rows=[]
    for event,phase in [('zero',0),('p00',2)]:
        cube=[('cube',(0,0,0)),('cube',(1,0,0)),('cube',(0,1,0)),('cube',(0,0,1))] if event=='zero' else [('cube',(1,0,0)),('cube',(0,1,0)),('cube',(0,0,1))]
        line=[('line',(0,0)),('line',(0,1))] if event=='zero' else [('line',(0,0)),('line',(1,0)),('line',(0,1))]
        target=cube+line
        weights=([(2,-2,-4,0,-2),(0,0,4,0,0),(0,2,0,0,0),(0,0,0,0,2),(1,0,0,-1,0),(0,0,0,1,0)] if event=='zero' else
                 [(2,-2,0,0,-2),(0,2,0,0,0),(0,0,0,0,2),(3,-2,-4,-1,-2),(-2,2,4,0,2),(0,0,0,1,0)])
        matrix=[[column(c)[i] for c in target] for i in range(6)]
        require(rank(matrix)==6,'rank six independent margins')
        for i in range(6):
            require([sum(matrix[i][j]*weights[j][k] for j in range(6)) for k in range(5)]==RHS[i],'manual marginal identity')
        for ordering in ['A<B','A>B']:
            _,actual=supports('1000',ordering,'low',phase)
            require(actual==target,'same support for both orders')
            included=[k for k in range(-1,14) if set(supports('1000',ordering,'low',k)[1])<=set(target)]
            require(included==[phase-1,phase,phase+1],'all contained phases')
            complement=[(kind,tuple(1-v for v in idx)) if kind=='cube' else (kind,(2-idx[0],1-idx[1])) for kind,idx in target]
            counterpart=12 if event=='zero' else 10
            events,expected=supports('1110',ordering,'high',counterpart)
            require(events[counterpart//2]==('twoA' if event=='zero' else 'p11'),'complement event')
            require(set(complement)==set(expected),'exact mark complement')
            rows.append(dict(event=event,ordering=ordering,rank=6,contained_phases=included,complement=events[counterpart//2]))
    # Independent symbolic price identities on 0<lambda,nu<1.
    one={(0,0):F(1)};lam={(1,0):F(1)};nu={(0,1):F(1)}
    y=add(one,neg(mul(lam,nu)));p00=mul(lam,y)
    p10=add(p00,mul(lam,lam));p01=add(p00,mul(lam,nu))
    require(add(lam,neg(p00))==mul(mul(lam,lam),nu),'lambda-p00=lambda^2 nu>0')
    require(add(p10,neg(p00))==mul(lam,lam),'p10-p00=lambda^2>0')
    require(add(p01,neg(p00))==mul(lam,nu),'p01-p00=lambda nu>0')
    # p00=lambda(1-lambda nu)>0; all other thresholds exceed p00.
    # These strict inequalities survive nu=lambda in (0,1); no new column there.
    yc=mul(add(one,neg(lam)),add(one,neg(nu)))
    p11c=add(mul(lam,lam),mul(lam,yc),mul(lam,nu))
    require(add(lam,lam,neg(p00))==p11c,'2lambda-p00 equals complementary p11')
    return dict(status='PASS',rows=rows,margin_identities=12,order_contracts=4,complements=4,price_identities=4,
                collision_contract='nu=lambda creates no extra active columns at zero or p00, by strict price gaps for every 0<lambda,nu<1',
                scope='Contained supports and zero masses included; no conclusion for arbitrary additional columns or other motifs')


def main():
    signal.alarm(30);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=Path(__file__).with_name('contract_verification.json'));a=p.parse_args()
    result=check();result['elapsed_seconds']=time.monotonic()-start;a.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()

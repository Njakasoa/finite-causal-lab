"""Exact Fourier-Motzkin relaxation for all strict two-pair soft phases.

Variables alpha,rho,p=1/l,q=1/r,xi; integer populations are relaxed to
real values >=1. Infeasibility proves exclusion; feasibility proves only
membership in this explicit relaxation, not CP realization or stationarity.
"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd,lcm
import json,sys,signal,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from phase_tables import supports,solve_affine

def add(a,b):return [x+y for x,y in zip(a,b)]
def scale(a,k):return [x*k for x in a]
def sub(a,b):return add(a,scale(b,-1))
ZERO=[F(0)]*6
ONE=[F(1),0,0,0,0,0]
A=[0,F(1),0,0,0,0];R=[0,0,F(1),0,0,0];P=[0,0,0,F(1),0,0];Q=[0,0,0,0,F(1),0]

def constraints(motif,ordering,triangle,phase,s):
    AS=sub(A,scale(P,s));RS=add(R,scale(Q,s));point=[ONE,A,R,AS,RS];rows=[];names=[]
    def push(name,v,strict=False):names.append(name);rows.append((list(map(F,v)),strict))
    push('p>0',P,True);push('q>0',Q,True);push('2p>q',sub(scale(P,2),Q),True);push('2q>p',sub(scale(Q,2),P),True)
    push('A_marked_pop',sub(A,scale(P,max(1,1+s))));push('A_unmarked_pop',sub(sub(ONE,A),scale(P,max(1,1-s))))
    push('H_marked_pop',sub(R,scale(Q,max(1,1-s))));push('H_unmarked_pop',sub(sub(ONE,R),scale(Q,max(1,1+s))))
    alpha,rho,als,rhs=A,R,AS,RS
    f=sub(A,scale(P,F(s,3)));g=add(R,scale(Q,F(s,3)))
    if motif=='1110':alpha,rho,als,rhs,f,g=[sub(ONE,x) for x in (alpha,rho,als,rhs,f,g)]
    mu=add(scale(f,2),g)
    lower=[ZERO,sub(add(scale(rho,2),scale(als,2)),scale(ONE,2)),sub(scale(mu,3),scale(ONE,4))]
    upper=[scale(rho,2),scale(als,2),sub(scale(mu,3),scale(ONE,3))]
    for i,lo in enumerate(lower):
        for j,hi in enumerate(upper):push('hard_bound_'+str(i)+'_'+str(j),sub(hi,lo))
    push('soft_triangle',sub(ONE,add(A,RS)) if triangle=='low' else sub(add(A,RS),ONE))
    _,cells=supports(motif,ordering,triangle,phase);rank,part,kernel,cons=solve_affine(cells)
    for i,coef in enumerate(part):
        value=list(ZERO)
        for c,v in zip(coef,point):value=add(value,scale(v,c))
        if kernel:value[-1]=kernel[0][i]
        push('soft_mass_'+str(i),value)
    for i,coef in enumerate(cons):
        value=list(ZERO)
        for c,v in zip(coef,point):value=add(value,scale(v,c))
        push('compatibility_plus_'+str(i),value);push('compatibility_minus_'+str(i),scale(value,-1))
    return rows,names

def simplify(rows):
    kept={}
    for v,strict,proof in rows:
        if not any(v[1:]):
            if v[0]<0 or v[0]==0 and strict:return None,(v,strict,proof)
            continue
        den=lcm(*(x.denominator for x in v[1:]));nums=[int(x*den) for x in v[1:]];g=0
        for n in nums:g=gcd(g,abs(n))
        factor=F(den,g);key=tuple(n//g for n in nums);normal=[x*factor for x in v]
        previous=kept.get(key)
        if previous is None or normal[0]<previous[0][0] or normal[0]==previous[0][0] and strict and not previous[1]:
            kept[key]=(normal,strict,{i:c*factor for i,c in proof.items()})
    return list(kept.values()),None

def solve(initial):
    rows=[(v,st,{i:F(1)}) for i,(v,st) in enumerate(initial)];variables=set(range(1,6));stages=[];maximum=0
    while True:
        rows,contradiction=simplify(rows)
        if contradiction:
            v,strict,proof=contradiction
            assert all(c>=0 for c in proof.values())
            got=[sum(c*initial[i][0][j] for i,c in proof.items()) for j in range(6)]
            assert got==v and not any(v[1:]) and (v[0]<0 or v[0]==0 and any(initial[i][1] and c>0 for i,c in proof.items()))
            return {'status':'INFEASIBLE_EXACT','farkas':proof,'constant':v[0],'strict':strict,'maximum_rows':maximum}
        maximum=max(maximum,len(rows))
        if len(rows)>20000:raise RuntimeError('FM resource bound exceeded')
        if not variables:break
        j=min(variables,key=lambda j:sum(v[j]>0 for v,_,_ in rows)*sum(v[j]<0 for v,_,_ in rows))
        stages.append((j,rows));pos=[r for r in rows if r[0][j]>0];neg=[r for r in rows if r[0][j]<0];new=[r for r in rows if not r[0][j]]
        for vp,sp,pp in pos:
            for vn,sn,pn in neg:
                a,b=-vn[j],vp[j];proof={i:a*pp.get(i,F(0))+b*pn.get(i,F(0)) for i in pp.keys()|pn.keys()}
                new.append((add(scale(vp,a),scale(vn,b)),sp or sn,proof))
        rows=new;variables.remove(j)
    point=[F(1)]+[F(0)]*5
    for j,rows in reversed(stages):
        lower=[];upper=[]
        for v,strict,_ in rows:
            if v[j]:
                endpoint=-sum(v[k]*point[k] for k in range(6) if k!=j)/v[j]
                (lower if v[j]>0 else upper).append((endpoint,strict))
        lo=max((x for x,_ in lower),default=None);hi=min((x for x,_ in upper),default=None)
        if lo is None:point[j]=F(0) if hi is None else hi-1
        elif hi is None:point[j]=lo+1
        elif lo==hi:point[j]=lo
        else:point[j]=(lo+hi)/2
    for v,strict in initial:
        value=sum(a*b for a,b in zip(v,point));assert value>0 if strict else value>=0
    return {'status':'RELAXATION_FEASIBLE_ONLY','point':point[1:],'maximum_rows':maximum}

def main():
    start=time.monotonic();records=[]
    for motif in ('1000','1110'):
        for order in ('A<B','A>B'):
            for tri in ('low','high'):
                for phase in range(-1,14):
                    for s in (-1,1):
                        initial,names=constraints(motif,order,tri,phase,s);answer=solve(initial)
                        records.append({'motif':motif,'ordering':order,'triangle':tri,'phase':phase,'s':s,'inequality_names':names,**answer})
                        if len(records)%20==0:print('completed',len(records),flush=True)
    summary={'total':len(records),'excluded':sum(r['status']=='INFEASIBLE_EXACT' for r in records),'relaxation_feasible':sum(r['status']=='RELAXATION_FEASIBLE_ONLY' for r in records),'maximum_rows':max(r['maximum_rows'] for r in records),'elapsed_seconds':time.monotonic()-start}
    doc={'scope':'exact affine relaxation; excludes impossible margin phases only, no universal energetic exclusion','summary':summary,'records':records};Path(sys.argv[1]).write_text(json.dumps(doc,default=str,indent=2,sort_keys=True)+'\n');print(json.dumps(summary,indent=2))
if __name__=='__main__':signal.alarm(470);main()

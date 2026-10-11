"""Bounded discovery on PC52 pure-cube stationary candidates; no proof by scan."""
from fractions import Fraction as F
from pathlib import Path
import json,random,signal,time
from experiments.round52_cube.model import parameters,reduction,matrix,plane
HERE=Path(__file__).resolve().parent

def ev(p,x):
    value=0.0
    for a in reversed(p):value=value*x+float(a)
    return value

def roots(p):
    p=list(map(float,p))
    while len(p)>1 and abs(p[-1])<1e-14*max(1,max(map(abs,p))):p.pop()
    if len(p)<2:return []
    if len(p)==2:
        v=-p[0]/p[1];return [v] if 0<v<1 else []
    critical=roots([i*p[i] for i in range(1,len(p))]);points=[0.0]+critical+[1.0];answer=[]
    for x in critical:
        if abs(ev(p,x))<1e-10*max(1,max(map(abs,p))):answer.append(x)
    for lo,hi in zip(points,points[1:]):
        a,b=ev(p,lo),ev(p,hi)
        if a*b>=0:continue
        for _ in range(60):
            mid=(lo+hi)/2;c=ev(p,mid)
            if a*c<=0:hi=mid
            else:lo=mid;a=c
        answer.append((lo+hi)/2)
    return sorted(set(round(x,13) for x in answer))

def candidate(pars,index,doc,lam):
    den=ev(doc['D'],lam)
    if den<=1e-10:return {'rejection':'nonpositive_projected_determinant'}
    X=ev(doc['NX'],lam)/den;U=ev(doc['NU'],lam)/den
    if not(0<U<X and X<=0.50000001):return {'rejection':'contrast_order_or_bound','X':X,'U':U}
    P=plane(index);v=[X*ev(p,lam)+U*ev(q,lam) for p,q in P]
    M,b,cells=matrix(pars,index);Mt,_,_=matrix(pars,index,theta=F(1));Mp,_,_=matrix(pars,index,phi=F(1))
    rhs=[float(b[i])-sum(float(M[i][j])*v[j] for j in range(5)) for i in range(5)]
    qt=[sum(float(Mt[i][j]-M[i][j])*v[j] for j in range(5)) for i in range(5)]
    qp=[sum(float(Mp[i][j]-M[i][j])*v[j] for j in range(5)) for i in range(5)]
    choices=[(abs(qt[i]*qp[j]-qt[j]*qp[i]),i,j) for i in range(5) for j in range(i+1,5)]
    detabs,i,j=max(choices)
    if detabs<1e-12:return {'rejection':'normal_rank_degenerate','X':X,'U':U}
    det=qt[i]*qp[j]-qt[j]*qp[i];theta=(rhs[i]*qp[j]-rhs[j]*qp[i])/det;phi=(qt[i]*rhs[j]-qt[j]*rhs[i])/det
    residual=max(abs(rhs[k]-theta*qt[k]-phi*qp[k]) for k in range(5))
    cells_t=matrix(pars,index,theta=F(1))[2];cells_p=matrix(pars,index,phi=F(1))[2]
    weights=[float(c['weight'])+theta*float(t['weight']-c['weight'])+phi*float(p['weight']-c['weight']) for c,t,p in zip(cells,cells_t,cells_p)]
    return {'rejection':'negative_mass' if min(weights)<-1e-8 else ('stationarity_residual' if residual>1e-7 else None),
            'X':X,'U':U,'lambda':lam,'theta':theta,'phi':phi,'residual':residual,'minimum_mass':min(weights),'weights':weights,'raw_potential':v}

def main():
    signal.alarm(540);start=time.monotonic();rng=random.Random(62001);pool=[];seen=set()
    while len(pool)<120:
        m=rng.randrange(8,46);r=rng.randrange((m+2)//3,(2*m-1)//3+1);l=m-r;h=3*r-m
        if not(0<h<m):continue
        q=rng.randrange(1,10000);aq=(m-h)*q-r;f=F(2*aq,3*l)%1;g=F(aq,3*r)%1;J=3*r*g;e=int(J%3)
        if not e:continue
        bb=int(J//3);aa=int(l*f+r*g)-bb
        a,b,s=(aa,bb,1) if e==1 else (aa-1,bb+1,-1)
        if min(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)<=0:continue
        key=(l,r,a,b,s)
        if key in seen:continue
        seen.add(key);pool.append((q,key))
    records=[];candidates=[];counts={}
    for q,key in pool:
        pars=parameters(*key)
        for index in (78,79,218,219):
            try:
                d=reduction(pars,index);rr=roots(d['critical']);rows=[]
                for lam in rr:
                    result=candidate(pars,index,d,lam);result.setdefault('lambda',lam);rows.append(result)
                    tag=result['rejection'] or 'CANDIDATE_NEEDS_FULL_DUAL';counts[tag]=counts.get(tag,0)+1
                    if result['rejection'] is None:candidates.append({'parameters':key,'q':q,'index':index,**result})
                records.append({'parameters':key,'q':q,'index':index,'critical_coefficients':list(map(str,d['critical'])),'roots':rows})
            except Exception as exc:records.append({'parameters':key,'q':q,'index':index,'error':repr(exc)})
        if time.monotonic()-start>300 or len(candidates)>=3:break
    out={'status':'NUMERIC_ROOT_DISCOVERY_ON_EXACT_POLYNOMIALS_ONLY','seed':62001,'pool':len(pool),'cards':len(records),'root_outcomes':counts,'candidates':candidates,'records':records,'elapsed_seconds':time.monotonic()-start}
    (HERE/'projected.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ('records','candidates')}));print(json.dumps(candidates))
if __name__=='__main__':main()

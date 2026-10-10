"""Construct rational count laws for scalar arithmetic equality."""
from fractions import Fraction as F
from pathlib import Path
from math import lcm
import json,signal,sys
signal.alarm(470)


def case(m,T,r,q):
    l=m-r;k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T)
    f=F((T-k)*a,T*l)%1;g=F(k*a,T*r)%1
    N=T*(l*f*(1-f)+r*g*(1-g));D=F(0);rows=[]
    for j,b in ((k,m-h),(k+1,h)):
        if not b:continue
        mu=(T-j)*f+j*g;d=int(mu);tau=mu-d;x=(T-j)*f
        low=max(tau*max(0,d+1-j),x-(1-tau)*min(T-j,d))
        high=min(tau*min(T-j,d+1),x-(1-tau)*max(0,d-j))
        rows.append(dict(layer=j,mass=b,mean=mu,low=low-x*tau,high=high-x*tau))
        D+=b*tau*(1-tau)
    target=T*l*f*(1-f)*D/N if N else F(0)
    lower=sum(z['mass']*z['low']for z in rows);upper=sum(z['mass']*z['high']for z in rows)
    feasible=all(z['low']<=z['high']for z in rows)and lower<=target<=upper
    replicated=(r*g).denominator==1
    theta=(target-lower)/(upper-lower)if upper>lower and feasible else F(0)
    if feasible and replicated:
        for row in rows:
            j=row['layer'];mu=row['mean'];d=int(mu);tau=mu-d;x=(T-j)*f
            cov=row['low']+theta*(row['high']-row['low']);v=cov+x*tau
            weights={}
            for z,prob,numerator in ((0,1-tau,x-v),(1,tau,v)):
                if not prob:continue
                mean=numerator/prob;floor=int(mean);part=mean-floor
                for X,p in ((floor,1-part),(floor+1,part)):
                    if not p:continue
                    Y=d+z-X;key=(T-j-X,X,j-Y,Y)
                    weights[key]=weights.get(key,F(0))+row['mass']*prob*p
            row['weights']=[dict(counts=list(c),mass=w)for c,w in sorted(weights.items())]
    slopes=[F((T-k)*(m-h),T*l),F(k*(m-h),T*r)]
    period=lcm(*(x.denominator for x in slopes));seed=q+max(0,(2*m*T-q+period-1)//period)*period
    return dict(parameters=[m,T,r,q],fractions=[f,g],norm=N,variance=D,target=target,
                total_interval=[lower,upper],passes=feasible,replicated=replicated,layers=rows,
                AC=N*N/(T*N-D)if N else F(0),period=period,seed_q=seed)

if __name__=='__main__':
    cases=[(24,3,15,19),(21,3,9,5),(40,5,15,53),(8,4,3,9),(8,8,3,20),
           (8,3,3,6),(9,4,4,10),(12,5,7,29),(13,6,4,29),(16,7,11,26),(17,8,8,30),
           (8,3,5,19),(32,4,12,9),(64,8,24,20),(2,3,1,1),
           (18,3,6,1),(7,3,3,3),(7,3,3,6)]
    for bits in (40,100):
        horizon=2**bits+1
        cases.append((2*horizon,horizon,horizon,4*horizon*horizon+(horizon+1)//2))
    doc=dict(schema='finite-causal-lab/scalar-covariance-intervals/v1',cases=[case(*p)for p in cases])
    dest=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).with_name('interval_certificate.json')
    dest.write_text(json.dumps(doc,default=str,indent=2)+'\n')

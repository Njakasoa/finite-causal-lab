"""Bounded floating discovery of complete stationary witnesses, never a proof."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd,prod,lcm
from pathlib import Path
import argparse,json,signal,time
from .model import moments,normalized_data,cell_sum
from .domain import inequalities
from experiments.round62_pure_cube.check import RAW,counts
HERE=Path(__file__).resolve().parent


def cp_class(l,r,a,b,s):
    c=2*l-r;congruences=[]
    for d,e,n in ((2*c,2*r+3*a-s,3*l),(c,r+3*b+s,3*r)):
        g=gcd(d,n)
        if e%g:return None
        n//=g;congruences.append((0 if n==1 else (e//g)*pow(d//g,-1,n)%n,n))
    (u,m),(v,n)=congruences;g=gcd(m,n)
    if (v-u)%g:return None
    k=0 if n//g==1 else ((v-u)//g)*pow(m//g,-1,n//g)%(n//g)
    return [(u+m*k)%lcm(m,n),lcm(m,n)]


def solve(matrix,rhs):
    n=len(rhs);tab=[list(row)+[v] for row,v in zip(matrix,rhs)]
    for j in range(n):
        i=max(range(j,n),key=lambda i:abs(tab[i][j]))
        if abs(tab[i][j])<1e-12:return None
        tab[j],tab[i]=tab[i],tab[j];factor=tab[j][j];tab[j]=[v/factor for v in tab[j]]
        for i in range(n):
            if i!=j:
                factor=tab[i][j];tab[i]=[x-factor*y for x,y in zip(tab[i],tab[j])]
    return [r[-1] for r in tab]


def matrices(point):
    alpha,rho,p,q=map(float,point);als=alpha+p;rhs=rho-q;size=p+q
    population=(1-alpha,alpha,1-rho,rho,1-als,als,1-rhs,rhs)
    matrices=[[[0.0]*5 for _ in range(5)] for _ in range(4)]
    def outer(destination,row,scale):
        for i in range(5):
            for j in range(5):destination[i][j]+=scale*row[i]*row[j]
    for i,row in enumerate(RAW):outer(matrices[0],row,27*size*(q if i%4<2 else p)*population[i]*(2 if i<4 else 1))
    _,hard,soft=normalized_data(196,-1);mass_rows=[]
    rational_point=(*point,F(0),F(0))
    for layer,cells in ((1,hard),(2,soft)):
        factor=-3*size*(2*q-p if layer==1 else 2*p-q)
        for kind,ix,mass,direction in cells:
            col=counts(layer,kind,ix);row=[sum(col[k]*RAW[k][j] for k in range(8)) for j in range(5)];value=float(mass.evaluate(rational_point))
            outer(matrices[0],row,factor*value)
            ds=(float(direction),0.0,0.0) if layer==1 else (0.0,*map(float,direction))
            for j,d in enumerate(ds):outer(matrices[j+1],row,factor*d)
            mass_rows.append((value,ds))
    outer(matrices[0],(q*alpha,p,p*rho,-q*als,-p*rhs),-18)
    outer(matrices[0],(-2*alpha,2,2*rho,-als,rhs),-2*size*size)
    charge=(6*q*alpha*(1-alpha)-2*p*q*alpha,2*p*q,6*p*rho*(1-rho)+2*p*q*rho,
            q*als*(3*(1-alpha)-p),p*rhs*(3*(1-rho)+q))
    return matrices,charge,mass_rows


def main():
    signal.alarm(540);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--limit',type=int,default=24);args=parser.parse_args()
    model=moments(196,-1);rows=inequalities(196,-1);counter={'integer_profiles':0,'cp_profiles':0,'margin_profiles':0,'critical_roots':0};candidates=[];closest=[]
    for l in range(3,args.limit+1):
        for r in range(3,args.limit+1):
            if not(2*l>r and 2*r>l):continue
            for b0 in range(2,r):
                a0=1;counter['integer_profiles']+=1;cp=cp_class(l,r,a0,b0,-1)
                if cp is None:continue
                counter['cp_profiles']+=1;point=(F(a0,l),F(b0,r),F(1,l),F(1,r))
                if any(row[0]+sum(v*w for v,w in zip(row[1:],point))<0 for row in rows):continue
                counter['margin_profiles']+=1;pf=tuple(map(float,point));co=[0.0]*5
                for key,value in model['G'].terms.items():co[key[4]]+=float(value)*prod(x**n for x,n in zip(pf,key[:4]))
                def value(a):return sum(v*a**i for i,v in enumerate(co))
                roots=[]
                for i in range(16):
                    lo=.5+i/32;hi=.5+(i+1)/32;vlo,vhi=value(lo),value(hi)
                    if vlo*vhi>=0:continue
                    for _ in range(50):
                        mid=(lo+hi)/2;v=value(mid)
                        if v*vlo>0:lo=mid;vlo=v
                        else:hi=mid
                    roots.append((lo+hi)/2)
                if not roots:continue
                matrices0,charge,mass_rows=matrices(point)
                for a in roots:
                    counter['critical_roots']+=1;t=1+a-a*a;V=[1,1-a*a,a,a,t]
                    columns=[[sum(M[i][j]*V[j] for j in range(5)) for i in range(5)] for M in matrices0]
                    A=sum(V[i]*columns[0][i] for i in range(5));B=sum(V[i]*charge[i] for i in range(5))
                    if A<=1e-14:continue
                    X=3*(float(point[2]+point[3]))*B/A
                    if X<=0:continue
                    target=[3*float(point[2]+point[3])*charge[i]/X-columns[0][i] for i in range(5)]
                    solution=None
                    for selected in combinations(range(5),3):
                        solution=solve([[columns[j+1][i] for j in range(3)] for i in selected],[target[i] for i in selected])
                        if solution is not None:break
                    if solution is None:continue
                    residual=max(abs(sum(columns[j+1][i]*solution[j] for j in range(3))-target[i]) for i in range(5))
                    masses=[m+sum(d*v for d,v in zip(ds,solution)) for m,ds in mass_rows]
                    record={'profile':[l,r,a0,b0,-1],'cp_class':cp,'a':a,'X':X,'potential':[X*v for v in V],
                            'mass_parameters':solution,'minimum_mass':min(masses),'stationarity_residual':residual,'masses':masses}
                    closest.append(record);closest=sorted(closest,key=lambda x:x['minimum_mass'],reverse=True)[:20]
                    if min(masses)>=-1e-8 and residual<1e-7 and X*t<=.50000001:
                        candidates.append(record);print(json.dumps(record),flush=True)
    out={'status':'BOUNDED_FLOAT_DISCOVERY_ONLY','parameters':{'l_r_limit':args.limit,'a0':1,'sign':-1,'root_mesh':16,'bisection_steps':50},
         **counter,'candidates':candidates,'closest':closest,'elapsed_seconds':time.monotonic()-start}
    (HERE/'search196.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ('candidates','closest')}),flush=True)
if __name__=='__main__':main()

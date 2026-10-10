"""Target modal asymmetry in norm-minimal binary IG profiles.
Numerics are discovery; all separation inequalities use Fraction.
One process; hard limit 590 seconds.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb,lcm
from pathlib import Path
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from experiments.round19.explore_attainment import frac,phase_one
from experiments.round21_escape.search import instance,run_case
from experiments.round21_escape.scan_actual import variance_face


def profile_groups(m,T,r,fL,fH):
    l=m-r;K=l*fL+r*fH;P=T*r*fH
    assert K.denominator==P.denominator==1
    K=int(K);P=int(P);lo=max(0,K-l);hi=min(r,K)
    found=set()
    # All profiles supported on <=2 choices, plus concentration at extremes.
    for x,y in combinations(range(lo,hi+1),2):
        num=P-T*x
        if num%(y-x):continue
        ny=num//(y-x)
        if 0<=ny<=T:found.add(tuple(sorted(((x,T-ny),(y,ny)))))
    if P%T==0:found.add(((P//T,T),))
    if hi>lo:
        top,rem=divmod(P-T*lo,hi-lo)
        pairs=Counter({lo:T-top,hi:top})
        if rem:pairs[lo]-=1;pairs[lo+rem]+=1
        found.add(tuple(sorted(pairs.items())))
    for pairs in found:
        groups=[]
        for a,n in pairs:
            if not n:continue
            b=K-a
            cats=[(l-b,-fL,0),(b,1-fL,0),(r-a,-fH,1),(a,1-fH,1)]
            groups.append((n,a,[(mul,v,h) for mul,v,h in cats if mul]))
        yield groups


def candidates(args):
    out=[];seen=set()
    for T in range(3,args.max_T+1):
        for m in range(5,args.max_m+1):
            for r in range(1,m//2+1):
                k=T*r//m;h=T*r-k*m;l=m-r
                if h==0:continue
                uL=F((T-k)*(m-h),T*l);uH=F(k*(m-h),T*r)
                per=lcm(uL.denominator,uH.denominator)
                for q in range(per):
                    a=(m-h)*q+r*(k+1-T)
                    fL=frac(F((T-k)*a,T*l));fH=frac(F(k*a,T*r))
                    if fL==fH or fL==0 or fH==0:continue
                    for groups in profile_groups(m,T,r,fL,fH):
                        key=(m,T,r,fL,fH,tuple((n,a) for n,a,_ in groups))
                        if key in seen:continue
                        seen.add(key)
                        approx=1
                        for n,_,cats in groups:approx*=comb(n+len(cats)-1,len(cats)-1)
                        if approx>args.orbit_limit*4:continue
                        norms=[sum(mul*v*v for mul,v,_ in cats) for _,_,cats in groups]
                        if min(norms)==0:continue
                        ratio=max(norms)/min(norms)
                        if ratio<args.ratio:continue
                        variable_modes=sum(n for n,_,cats in groups if len(cats)>2)
                        if variable_modes<2:continue
                        # Extreme ratio first, then small support and constraints.
                        out.append((ratio,-approx,m,T,r,q,groups))
    out.sort(key=lambda x:(-x[0],-x[1],x[3],x[2],x[4],x[5]))
    return out


def main(args):
    start=time.monotonic();cand=candidates(args);print(json.dumps(dict(candidates=len(cand),seconds=time.monotonic()-start)),flush=True)
    cases=0;eligible=0
    with args.output.open('x') as out:
        for ratio,_,m,T,r,q,groups in cand:
            if time.monotonic()-start>565:break
            doc=instance(m,T,r,q,groups)
            if len(doc['orbits'])>args.orbit_limit:continue
            cases+=1
            info=dict(instance=doc,mode_norm_ratio=ratio)
            ids=[i for i,o in enumerate(doc['orbits']) if o['face']]
            A=[[row[i] for i in ids] for row in doc['A']];b=doc['b'][:]
            feasible=phase_one(A,b) if ids else dict(feasible=False)
            if feasible['feasible']:
                for c in range(len(doc['K'])):
                    A.append([doc['orbits'][i]['sum']*doc['orbits'][i]['counts'][c] for i in ids]);b.append(doc['D']/doc['N']*doc['delta'][c]*doc['K'][c])
                joint=phase_one(A,b)
                if joint['feasible']:
                    info['status']='scalar_attainment'
                else:
                    info['status']='eigen_obstructed';info['eigen_dual']=joint;eligible+=1
                    info['variance_face']=dict(ids=ids,variance=doc['D'])
            else:
                info['status']='AC_unattainable';info['variance_face']=variance_face(doc)
                if len(info['variance_face']['ids'])==len(doc['orbits']):continue
                eligible+=1
            if 'variance_face' in info:
                vf=info['variance_face']
                print(json.dumps(dict(parameters=[m,T,r,q],status=info['status'],ratio=ratio,orbits=len(doc['orbits']),face_orbits=len(vf['ids']),elapsed=time.monotonic()-start),default=str),flush=True)
                try:
                    opt=run_case(doc,args.iterations,vf['ids'],vf['variance']);info['optimization']=opt
                    print(json.dumps(dict(parameters=[m,T,r,q],separation=opt['separation'],gap=opt['face']['gap'],outward_derivative=opt['global_derivative'],elapsed=time.monotonic()-start),default=str),flush=True)
                except (ValueError,AssertionError,ArithmeticError) as exc:info['optimization_error']=repr(exc)
            info['elapsed_seconds']=time.monotonic()-start
            out.write(json.dumps(info,default=str,sort_keys=True)+'\n');out.flush()
            if info.get('optimization',{}).get('separation'):break
            if eligible>=args.case_limit:break
    print(json.dumps(dict(cases=cases,eligible=eligible,seconds=time.monotonic()-start)),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);p.add_argument('--max-m',type=int,default=20);p.add_argument('--max-T',type=int,default=10);p.add_argument('--orbit-limit',type=int,default=180);p.add_argument('--iterations',type=int,default=70);p.add_argument('--ratio',type=F,default=F(2));p.add_argument('--case-limit',type=int,default=60);args=p.parse_args()
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590 seconds')));signal.alarm(590);main(args)

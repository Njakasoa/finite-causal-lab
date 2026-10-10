"""Construct exact integer central tensors from CP's linear conditions.

Standard library only; one process with a 590-second wall-clock ceiling.
"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import comb,gcd,lcm
from pathlib import Path
import argparse,json,random,signal,time
ROOT=Path(__file__).resolve().parents[2]


def ceil(v):return -((-v.numerator)//v.denominator)


def coefficients(m,T,r):
    l=m-r;k=T*r//m;h=T*r-k*m
    u=[F((T-k)*(m-h),T*l)]*l+[F(k*(m-h),T*r)]*r
    v=[F(r*(T-k)*(k+1-T),T*l)]*l+[F(k*(k+1-T),T)]*r
    return l,k,h,u,v,lcm(*(x.denominator for x in u))


def profile_checks(m,T,r,delta,q=None,residue=None):
    l,k,h,u,v,P=coefficients(m,T,r);reasons=[]
    if len(delta)!=T or any(len(row)!=m for row in delta):return ['shape']
    if any(sum(row)!=0 for row in delta):reasons.append('mode_centering')
    if sum(sum(row[l:]) for row in delta)!=0:reasons.append('high_centering')
    s=q if q is not None else residue
    if any((uu*s+vv+d).denominator!=1 for row in delta for uu,vv,d in zip(u,v,row)):reasons.append('integrality')
    if q is not None:
        a=(m-h)*q+r*(k+1-T);b=h*q+r*(T-k)
        if q<0 or a<0 or b<0:reasons.append('layer_mass')
        if any(uu*q+vv+d<0 for row in delta for uu,vv,d in zip(u,v,row)):reasons.append('lower_degree')
        if any(uu*q+vv+d>q+int(i>=l) for row in delta for i,(uu,vv,d) in enumerate(zip(u,v,row))):reasons.append('upper_degree')
    else:
        if any(uu==0 and vv+d<0 for row in delta for uu,vv,d in zip(u,v,row)):reasons.append('zero_slope_lower')
        if any(uu==1 and vv+d>int(i>=l) for row in delta for i,(uu,vv,d) in enumerate(zip(u,v,row))):reasons.append('unit_slope_upper')
    return reasons


def threshold(m,T,r,delta):
    l,k,h,u,v,P=coefficients(m,T,r);bounds=[F(2*m*T)]
    for row in delta:
        for i,(uu,vv,d) in enumerate(zip(u,v,row)):
            if uu>0:bounds.append((-vv-d)/uu)
            if uu<1:bounds.append((vv+d-int(i>=l))/(1-uu))
    return ceil(max(bounds))


def construct_layer(degrees,r,j):
    T=len(degrees);m=len(degrees[0]);l=m-r;A=sum(degrees[0])
    if not all(isinstance(v,int) and v>=0 for row in degrees for v in row):raise ValueError('nonnegative_integer_degrees')
    if not all(len(row)==m and sum(row)==A for row in degrees):raise ValueError('mode_mass')
    if not 0<=j<=T:raise ValueError('layer_index')
    high=[sum(row[l:]) for row in degrees]
    if sum(high)!=j*A:raise ValueError('high_total')
    low_labels=[[i for i,g in enumerate(row[:l]) for _ in range(g)] for row in degrees]
    high_labels=[[l+i for i,g in enumerate(row[l:]) for _ in range(g)] for row in degrees]
    low_used=[0]*T;high_used=[0]*T;cells=Counter();remaining=high[:]
    for N in range(A,0,-1):
        assert all(0<=g<=N for g in remaining) and sum(remaining)==j*N
        selected=set(sorted(range(T),key=lambda t:(-remaining[t],t))[:j]);cell=[]
        for t in range(T):
            if t in selected:
                cell.append(high_labels[t][high_used[t]]);high_used[t]+=1;remaining[t]-=1
            else:cell.append(low_labels[t][low_used[t]]);low_used[t]+=1
        cells[tuple(cell)]+=1
    assert not any(remaining)
    return cells


def construct_profile(m,T,r,q,delta):
    reasons=profile_checks(m,T,r,delta,q=q)
    if reasons:raise ValueError(reasons)
    l,k,h,u,v,P=coefficients(m,T,r)
    lower=[[int(uu*q+vv+d) for uu,vv,d in zip(u,v,row)] for row in delta]
    upper=[[q+int(i>=l)-d for i,d in enumerate(row)] for row in lower]
    cells=construct_layer(lower,r,k)+construct_layer(upper,r,k+1)
    return dict(q=q,layer_masses=[(m-h)*q+r*(k+1-T),h*q+r*(T-k)],
                lower_degrees=lower,upper_degrees=upper,cells=[[list(e),n] for e,n in sorted(cells.items())])


def expand(groups):
    delta=[]
    for n,a,cats in groups:
        low=[F(v) for mul,v,high in cats if not high for _ in range(mul)]
        high=[F(v) for mul,v,high in cats if high for _ in range(mul)]
        delta.extend([low+high for _ in range(n)])
    return delta


def main(args):
    start=time.monotonic();profiles=[];seen=set();per_domain=defaultdict(int)
    for source in ('ternary_new.jsonl','higher_new.jsonl'):
        for line in (ROOT/'experiments/round21_escape'/source).read_text().splitlines():
            row=json.loads(line);key=(row['m'],row['T'],row['r'],row['status'])
            if per_domain[key]>=1:continue
            delta=expand(row['groups']);identity=(row['m'],row['T'],row['r'],tuple(map(tuple,delta)),row['q'])
            if identity in seen:continue
            seen.add(identity);per_domain[key]+=1
            m,T,r=row['m'],row['T'],row['r'];l,k,h,u,v,P=coefficients(m,T,r);s=row['q']%P
            assert not profile_checks(m,T,r,delta,residue=s)
            Q=threshold(m,T,r,delta);q=s+P*ceil(F(Q-s,P))
            realizations=[construct_profile(m,T,r,qq,delta) for qq in (q,q+P)]
            profiles.append(dict(m=m,T=T,r=r,residue=s,period=P,threshold=Q,delta=delta,
                                 source=source,source_status=row['status'],realizations=realizations))
    explicit=[
        ('VP_nonminimal',3,2,1,7,[[F(1),F(-1),F(0)],[F(3),F(-3),F(0)]]),
        ('zero_lower_mass',3,2,1,1,[[F(0)]*3 for _ in range(2)]),
        ('absent_low_upper',3,2,2,13,[[F(0),F(-1,2),F(1,2)] for _ in range(2)]),
        ('constant_upper_mass',3,3,1,18,[[F(1,3),F(1,3),F(-2,3)],[F(1,3),F(-2,3),F(1,3)],[F(1,3),F(-2,3),F(1,3)]]),
        ('large_fixed_offset',5,3,2,904,[[F(100),F(-100),F(0),F(0),F(0)] for _ in range(3)]),
    ]
    # The last offset example needs the fractional class of the zero profile.
    explicit[-1]=('large_fixed_offset',5,3,2,903,[[F(100),F(-100),F(0),F(0),F(0)] for _ in range(3)])
    for name,m,T,r,q,delta in explicit:
        l,k,h,u,v,P=coefficients(m,T,r)
        # Shift a zero-offset rational profile into the degree lattice when necessary.
        if name=='large_fixed_offset':
            base=[-F(1,9),-F(1,9),F(8,9),-F(1,3),-F(1,3)]
            base2=[-F(1,9)]*3+[-F(1,3),F(2,3)]
            delta=[base[:],base2[:],base2[:]];delta[0][0]+=100;delta[0][1]-=100
            s=4%P;Q=threshold(m,T,r,delta);q=s+P*ceil(F(Q-s,P))
        else:s=q%P;Q=threshold(m,T,r,delta)
        assert not profile_checks(m,T,r,delta,q=q)
        assert not profile_checks(m,T,r,delta,residue=s)
        profiles.append(dict(name=name,m=m,T=T,r=r,residue=s,period=P,threshold=Q,delta=delta,
                             source='explicit',realizations=[construct_profile(m,T,r,qq,delta) for qq in (q,q+P)]))
    rng=random.Random(240410);layers=[]
    for index in range(56):
        T=2+index%8;m=2+index%6;r=1+index%(m-1);l=m-r;j=index%(T+1);A=index%23
        degrees=[[0]*m for _ in range(T)]
        for _ in range(A):
            highs=set(rng.sample(range(T),j))
            for t in range(T):degrees[t][rng.randrange(l,m) if t in highs else rng.randrange(l)]+=1
        cells=construct_layer(degrees,r,j)
        layers.append(dict(m=m,T=T,r=r,layer=j,mass=A,degrees=degrees,cells=[[list(e),n] for e,n in sorted(cells.items())]))
    valid=[[F(1,3),F(1,3),F(-2,3)],[F(1,3),F(-2,3),F(1,3)],[F(1,3),F(-2,3),F(1,3)]]
    bad_constant=[row[:] for row in valid];bad_constant[0][0]+=1;bad_constant[0][1]-=1
    valid_upper=[[F(0),F(-1,2),F(1,2)] for _ in range(2)]
    bad_absent=[row[:] for row in valid_upper];bad_absent[0][0]+=1;bad_absent[0][1]-=1;bad_absent[1][0]-=1;bad_absent[1][1]+=1
    fractional=[row[:] for row in valid];fractional[0][0]+=F(1,7);fractional[0][1]-=F(1,7)
    rejections=[]
    for name,m,T,r,q,delta in (
        ('constant_layer_negative_complement',3,3,1,18,bad_constant),
        ('absent_high_in_lower',3,2,1,7,[[F(-1),F(0),F(1)],[F(1),F(0),F(-1)]]),
        ('absent_low_in_upper',3,2,2,13,bad_absent),
        ('nonintegral_degree',3,3,1,18,fractional),
        ('mode_centering_violation',3,3,1,18,[[F(1,3)]*3]+valid[1:]),
        ('high_centering_violation',3,3,1,18,[[F(1,3),F(1,3),F(-2,3)]]*3),
        ('negative_layer_mass',3,2,1,0,[[F(0)]*3 for _ in range(2)]),
    ):
        l,k,h,u,v,P=coefficients(m,T,r);s=q%P
        finite=profile_checks(m,T,r,delta,q=q);eventual=profile_checks(m,T,r,delta,residue=s)
        assert finite
        try:construct_profile(m,T,r,q,delta)
        except ValueError:pass
        else:raise AssertionError('invalid case accepted')
        rejections.append(dict(name=name,m=m,T=T,r=r,q=q,residue=s,delta=delta,finite_reasons=finite,eventual_reasons=eventual))
    periods=[]
    for m,T,r in ((4,3,1),(5,3,2),(3,3,1),(6,5,3),(3,2,1),(2,2,1),(3,2,2)):
        l,k,h,u,v,P=coefficients(m,T,r);Mk=comb(T,k)*r**k*l**(T-k);Mk1=comb(T,k+1)*r**(k+1)*l**(T-k-1)
        P0=lcm(Mk//gcd(Mk,m-h),Mk1//gcd(Mk1,h))
        assert P0%P==0
        periods.append(dict(m=m,T=T,r=r,uL=u[0],uH=u[-1],P_deg=P,P0=P0,strict=P<P0))
    data=dict(kind='central_profile_feasibility_v1',profiles=profiles,generic_layers=layers,rejections=rejections,period_examples=periods)
    args.output.write_text(json.dumps(data,default=str,sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(profiles=len(profiles),realizations=sum(len(x['realizations']) for x in profiles),
                         generic_layers=len(layers),rejections=len(rejections),periods=periods,
                         total_cells=sum(len(v['cells']) for x in profiles for v in x['realizations'])+sum(len(x['cells']) for x in layers),
                         max_q=max(v['q'] for x in profiles for v in x['realizations']),
                         max_mass=max(x['m']*v['q']+x['r'] for x in profiles for v in x['realizations']),
                         seconds=time.monotonic()-start),default=str,sort_keys=True),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);args=p.parse_args()
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590seconds')));signal.alarm(590);main(args)

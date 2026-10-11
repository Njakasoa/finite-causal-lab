"""Try the omitted hard-primal inequalities on one closed line-event chart.

At a saddle, Pcrit=0 and every reconstructed hard mass is nonnegative.
Hence Pcrit - sum k_i (p+q)^3 mass_numerator_i <=0 for k_i>=0.
A strictly positive Bernstein certificate would exclude that chart.
Failure is retained as a failure of this explicit certificate ansatz.
"""
from fractions import Fraction as F
from math import lcm,comb
from pathlib import Path
import argparse,json,signal,time
from line_symbolic import full_model,variable,times,plus,scaled,divide_linear
from lambda_cut_attempt import cut_lambda
from rational_lp import feasible
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein


def fit(polys,finite_keys):
    n=len(polys)-1;keys=sorted(set().union(*(p.keys() for p in polys)))
    # Strict vertex sums normalized to >=1; if the true certificate is
    # homogeneous only up to P, this may fail conservatively, never prove a sign.
    active=[];selected=set()
    for vertex in finite_keys:
        vals=[sum(p.get(k,0) for k in vertex) for p in polys]
        scale=max([1]+[abs(v) for v in vals]);active.append(([-F(v,scale) for v in vals[1:]],F(vals[0]-1,scale)))
    for iteration in range(100):
        witness=feasible([r for r,b in active],[b for r,b in active])
        if witness is None:return {'status':'LP_NO_WITNESS','iterations':iteration,'active_inequalities':active},None
        den=lcm(*(v.denominator for v in witness));nums=[int(v*den) for v in witness]
        bad=next((k for k in keys if den*polys[0].get(k,0)+sum(v*p.get(k,0) for v,p in zip(nums,polys[1:]))<0),None)
        if bad is None:
            h={k:den*polys[0].get(k,0)+sum(v*p.get(k,0) for v,p in zip(nums,polys[1:])) for k in keys}
            assert all(v>=0 for v in h.values())
            return {'status':'NONNEGATIVE_WITNESS','multipliers':witness,'denominator':den,'iterations':iteration,'active_count':len(active)},h
        assert bad not in selected;selected.add(bad)
        vals=[p.get(bad,0) for p in polys];scale=max([1]+[abs(v) for v in vals])
        active.append(([-F(v,scale) for v in vals[1:]],F(vals[0],scale)))
        if not any(vals[1:]):return {'status':'FIXED_NEGATIVE_WITH_ALL_MASS_CORRECTORS_ZERO','key':bad,'critical_value':vals[0],'iterations':iteration},None
    return {'status':'ITERATION_BOUND_NO_WITNESS','active_inequalities':active},None


def main():
    signal.alarm(570);p=argparse.ArgumentParser();p.add_argument('--s',type=int,choices=[-1,1],default=-1);p.add_argument('--triangle',choices=['low','high'],default='low');p.add_argument('--ordering',choices=['A<B','A>B'],default='A>B');p.add_argument('--event',choices=['p10','p01'],default='p10');p.add_argument('--simplex',type=int,default=0);p.add_argument('--lower',default='1/3');p.add_argument('--upper',default='1');p.add_argument('--orientation',type=int,choices=[-1,1],default=1);args=p.parse_args();start=time.monotonic()
    doc=full_model(args.s,args.triangle,args.ordering,args.event);built=time.monotonic()
    size=plus(variable(2),variable(3));factor=times(size,size,size)
    polys=[scaled(doc['critical'],args.orientation)]+[scaled(times(factor,m),-1) for m in doc['hard_mass_nums']]
    removed=0
    while True:
        divisions=[divide_linear(p,2,3) for p in polys]
        if any(r for _,r in divisions):break
        polys=[q for q,_ in divisions];removed+=1
    lower=F(args.lower);assert 0<=lower<=F(1,3) and (not lower or args.ordering=='A>B')
    upper=F(args.upper);assert lower<upper<=1
    polys=[cut_lambda(p,lower,upper) for p in polys]
    root=Path(__file__).resolve().parents[2];domains=json.loads((root/'experiments/round39/line_domains.json').read_text())['domains']
    domain=next(d for d in domains if all(d[k]==getattr(args,k) for k in ('s','triangle','ordering','event')))
    vertices=[tuple(map(F,domain['vertices'][i])) for i in domain['simplices'][args.simplex]]
    degree=max(sum(k[:4]) for p in polys for k in p);ldegree=max(k[4] for p in polys for k in p);cs=lcm(*(F(v).denominator for p in polys for v in p.values()))
    bs=[];scales=[]
    for p in polys:
        power,a=affine_integer(p,vertices,degree,cs);bern,b=integer_to_bernstein(power,degree,ldegree);assert integer_from_bernstein(bern,degree,ldegree)==power
        bs.append(bern);scales.append((a,b))
    assert len(set(scales))==1
    finite=[]
    for i,v in enumerate(vertices):
        if v[2]+v[3]>0:
            key=[0]*4
            if i:key[i-1]=degree
            finite.append([tuple(key)+(j,) for j in range(ldegree+1)])
    result,h=fit(bs,finite)
    summary={'scope':'producer only, not independently certified; failed ansatz is not a stationary counterexample','parameters':vars(args),'vertices':vertices,'removed_factor_p_plus_q':removed,'parameter_degree':degree,'lambda_degree':ldegree,'basis_count':comb(degree+4,4)*(ldegree+1),'positive_scale':scales[0],'model_seconds':built-start,'elapsed_seconds':time.monotonic()-start,**result}
    if h is not None:
        summary['positive_count']=sum(v>0 for v in h.values());summary['strict_vertices']=[i for i,keys in enumerate(finite) if sum(h.get(k,0) for k in keys)>0]
    name='mass_s'+str(args.s)+'_'+args.triangle+'_'+('lt' if args.ordering=='A<B' else 'gt')+'_'+args.event+'_'+str(args.simplex)+'_o'+str(args.orientation)+'_lo'+str(lower).replace('/','_')+'_hi'+str(upper).replace('/','_')
    Path(__file__).with_name(name+'.json').write_text(json.dumps(summary,default=str,sort_keys=True,indent=2)+'\n')
    print(json.dumps({k:v for k,v in summary.items() if k not in ('active_inequalities','vertices')},default=str,sort_keys=True))

if __name__=='__main__':main()

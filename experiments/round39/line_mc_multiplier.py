"""Exact cutting-plane search for four nonnegative sign multipliers, including the contrast bound.

All feasibility is rational. Failure refers only to this certificate ansatz.
No new global saddle is inferred from infeasible coefficient inequalities.
"""
from fractions import Fraction as F
from math import lcm,comb
from pathlib import Path
import json,sys,signal,time,gzip,random
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from symbolic_reduction import *
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein
from affine_phase_feasibility import solve

def multiplier_search(polys,finite_keys,max_iterations=100):
    keys=list(set().union(*(p.keys() for p in polys)));random.Random(39).shuffle(keys)
    active=[]
    for i in range(4):v=[F(0)]*6;v[i+1]=F(1);active.append((v,False))
    for indices in finite_keys:
        coeff=[sum(p.get(k,0) for k in indices) for p in polys];active.append((list(map(F,coeff))+[F(0)],True))
    selected=set()
    for iteration in range(max_iterations):
        answer=solve(active)
        if answer['status']=='INFEASIBLE_EXACT':return {'status':'MULTIPLIER_ANSATZ_INFEASIBLE','iterations':iteration,'active_constraints':[(v,st) for v,st in active],'farkas':answer['farkas']},None
        x=answer['point'][:4];den=lcm(*(z.denominator for z in x));nums=[int(z*den) for z in x]
        failed=None
        for key in keys:
            value=den*polys[0].get(key,0)+sum(n*p.get(key,0) for n,p in zip(nums,polys[1:]))
            if value<0:failed=key;break
        if failed is None:
            h={k:den*polys[0].get(k,0)+sum(n*p.get(k,0) for n,p in zip(nums,polys[1:])) for k in keys};assert all(v>=0 for v in h.values())
            return {'status':'STRICT_MULTIPLIER_CHART_PENDING_INDEPENDENT_REVIEW','iterations':iteration,'multipliers':x,'combination_denominator':den,'active_count':len(active)}, {k:v for k,v in h.items() if v}
        assert failed not in selected;selected.add(failed);coeff=[p.get(failed,0) for p in polys];active.append((list(map(F,coeff))+[F(0)],False))
    return {'status':'ITERATION_BOUND_NO_CONCLUSION','active_count':len(active)},None

def main():
    signal.alarm(470);start=time.monotonic();index=int(sys.argv[1]) if len(sys.argv)>1 else 0
    domains=json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'];domain=next(d for d in domains if d['s']==-1 and d['triangle']=='low' and d['ordering']=='A>B' and d['event']=='p10')
    doc=inverse_reduction(cleared('1000','A>B','low',domain['phase'],-1));fac=times(doc['D'],doc['d'][0]);lam=variable(4)
    polys=[doc['critical'],times(fac,plus(doc['NU'],scaled(doc['NX'],-1))),scaled(times(fac,doc['NU']),-1),times(fac,plus(doc['NU'],scaled(times(lam,doc['NX']),-1)))]
    # X=3(p+q)NX/D <=1/2 implies6(p+q)NX-D<=0; N>0 under K positive definite and d0>0.
    mc=plus(scaled(times(plus(variable(2),variable(3)),doc['NX']),6),scaled(doc['D'],-1))
    polys.append(times(doc['N'],mc))
    removed=0
    while True:
        qr=[divide_linear(p,2,3) for p in polys]
        if any(r for q,r in qr):break
        polys=[q for q,r in qr];removed+=1
    degree=max(sum(k[:4]) for p in polys for k in p);ldegree=max(k[4] for p in polys for k in p);cs=lcm(*(F(v).denominator for p in polys for v in p.values()))
    vertices=[tuple(map(F,domain['vertices'][i])) for i in domain['simplices'][index]];bs=[];scales=[]
    for i,p in enumerate(polys):
        power,affine_scale=affine_integer(p,vertices,degree,cs);bern,bs_scale=integer_to_bernstein(power,degree,ldegree);assert integer_from_bernstein(bern,degree,ldegree)==power
        bs.append(bern);scales.append((affine_scale,bs_scale));print('converted',i,flush=True)
    assert len(set(scales))==1
    finite=[]
    for i,v in enumerate(vertices):
        if v[2]+v[3]>0:
            k=[0]*4
            if i:k[i-1]=degree
            finite.append([tuple(k)+(j,) for j in range(ldegree+1)])
    answer,h=multiplier_search(bs,finite)
    result={'scope':'four necessary-sign multipliers including N times the contrast bound, one closed-domain simplex; pending independent audit','simplex':index,'vertices':vertices,'parameter_degree':degree,'lambda_degree':ldegree,'removed_factor_p_plus_q':removed,'positive_scale':scales[0],'elapsed_seconds':time.monotonic()-start,**answer}
    path=ROOT/'experiments/round39'/f'line_mc_s-1_low_gt_p10_{index}.json';path.write_text(json.dumps(result,default=str,indent=2,sort_keys=True)+'\n')
    if h is not None:
        raw=json.dumps({'summary':result,'coefficients':[(list(k),v) for k,v in sorted(h.items())]},default=str,separators=(',',':'),sort_keys=True).encode();path.with_suffix('.json.gz').write_bytes(gzip.compress(raw,mtime=0))
    print(json.dumps({k:v for k,v in result.items() if k not in ('vertices','active_constraints','farkas')},default=str,indent=2))
if __name__=='__main__':main()

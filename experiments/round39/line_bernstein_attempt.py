"""Exact H_kappa attempt on all simplexes of one line-event domain.

Certificates remain pending independent symbolic and triangulation audit.
Negative coefficients or an empty multiplier interval are inconclusive.
"""
from fractions import Fraction as F
from math import lcm,comb
from pathlib import Path
import argparse,gzip,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from symbolic_reduction import cleared,inverse_reduction,plus,scaled,times,divide_linear
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein

def prepare(domain):
    doc=inverse_reduction(cleared('1000',domain['ordering'],domain['triangle'],domain['phase'],domain['s']))
    P=doc['critical'];S=times(doc['D'],doc['d'][0],plus(doc['NU'],scaled(doc['NX'],-1)));removed=0
    while True:
        p,rp=divide_linear(P,2,3);s,rs=divide_linear(S,2,3)
        if rp or rs:break
        P,S=p,s;removed+=1
    return P,S,removed

def chart(domain,P,S,removed,index):
    start=time.monotonic();vertices=[tuple(map(F,domain['vertices'][i])) for i in domain['simplices'][index]]
    if len(vertices)!=5:return {'status':'LOWER_DIMENSIONAL_NOT_HANDLED','simplex':index,'vertices':vertices},None
    degree=max(sum(k[:4]) for p in (P,S) for k in p);ldegree=max(k[4] for p in (P,S) for k in p);cs=lcm(*(F(v).denominator for p in (P,S) for v in p.values()))
    tp,ap=affine_integer(P,vertices,degree,cs);ts,ass=affine_integer(S,vertices,degree,cs);assert ap==ass and ap>0
    bp,sp=integer_to_bernstein(tp,degree,ldegree);bs,ss=integer_to_bernstein(ts,degree,ldegree);assert sp==ss and sp>0
    assert integer_from_bernstein(bp,degree,ldegree)==tp and integer_from_bernstein(bs,degree,ldegree)==ts
    lower=F(0);upper=None;obstructions=[];keys=bp.keys()|bs.keys()
    for key in keys:
        p,s=bp.get(key,0),bs.get(key,0)
        if s>0:lower=max(lower,F(-p,s))
        elif s<0:upper=min(upper,F(-p,s)) if upper is not None else F(-p,s)
        elif p<0:obstructions.append((key,p))
    summary={'simplex':index,'vertices':vertices,'parameter_degree':degree,'lambda_degree':ldegree,'basis_count':comb(degree+4,4)*(ldegree+1),'removed_factor_p_plus_q':removed,'affine_scale':ap,'bernstein_scale':sp,'kappa_lower':lower,'kappa_upper':upper,'fixed_negative_examples':obstructions[:6]}
    if obstructions or upper is not None and lower>upper:
        summary.update(status='NO_NONNEGATIVE_MULTIPLIER_CERTIFICATE',elapsed_seconds=time.monotonic()-start);return summary,None
    integer=(lower.numerator+lower.denominator-1)//lower.denominator
    k=F(integer) if upper is None or integer<=upper else (lower+upper)/2
    h={key:k.denominator*bp.get(key,0)+k.numerator*bs.get(key,0) for key in keys};assert min(h.values())>=0
    h={key:value for key,value in h.items() if value};finite=[];strict=[]
    for i,vertex in enumerate(vertices):
        if vertex[2]+vertex[3]>0:
            finite.append(i);exponents=[0]*4
            if i:exponents[i-1]=degree
            if any(h.get(tuple(exponents)+(j,),0)>0 for j in range(ldegree+1)):strict.append(i)
    summary.update(status='STRICT_CHART_PENDING_INDEPENDENT_REVIEW' if finite==strict else 'NONNEGATIVE_CHART_STRICTNESS_UNRESOLVED',kappa=k,finite_vertices=finite,strict_vertices=strict,positive_count=len(h),zero_count=summary['basis_count']-len(h),elapsed_seconds=time.monotonic()-start)
    return summary,h

def main():
    signal.alarm(470);p=argparse.ArgumentParser();p.add_argument('--s',type=int,required=True);p.add_argument('--triangle',required=True);p.add_argument('--ordering',required=True);p.add_argument('--event',required=True);args=p.parse_args();start=time.monotonic()
    domains=json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'];domain=next(d for d in domains if all(d[k]==getattr(args,k) for k in ('s','triangle','ordering','event')))
    P,S,removed=prepare(domain);rows=[];stem='line_s'+str(args.s)+'_'+args.triangle+'_'+('lt' if args.ordering=='A<B' else 'gt')+'_'+args.event
    for i in range(len(domain['simplices'])):
        summary,coefficients=chart(domain,P,S,removed,i);rows.append(summary);out=ROOT/'experiments/round39'/f'{stem}_{i}.json';out.write_text(json.dumps(summary,default=str,indent=2,sort_keys=True)+'\n')
        if coefficients is not None:
            raw=json.dumps({'summary':summary,'coefficients':[(list(k),v) for k,v in sorted(coefficients.items())]},default=str,separators=(',',':'),sort_keys=True).encode();out.with_suffix('.json.gz').write_bytes(gzip.compress(raw,mtime=0))
        print(i,summary['status'],str(summary.get('kappa')),summary.get('elapsed_seconds'),flush=True)
    result={'scope':'necessary-domain Bernstein attempt, pending independent audit; no claim beyond listed branch','parameters':vars(args),'elapsed_seconds':time.monotonic()-start,'charts':rows};(ROOT/'experiments/round39'/f'{stem}_summary.json').write_text(json.dumps(result,default=str,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()

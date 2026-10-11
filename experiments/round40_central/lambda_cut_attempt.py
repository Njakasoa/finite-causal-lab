"""Necessary stationary lambda cut for line-event Bernstein certificates.

No failure is interpreted as a stationary point.  The interval is changed
using ST.2 and CO.2, rather than repeating the round39 domain [0,1].
This producer reuses the frozen round39 reduction and arithmetic; it is
not an independent verification.  Each invocation has a 570s alarm.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import argparse,json,signal,sys,time

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
sys.path.insert(0,str(ROOT/'experiments/round39'))
from line_bernstein_attempt import prepare,chart


def cut_lambda(poly,lower,upper=F(1)):
    """Exactly substitute lambda=lower+(upper-lower)*Z in the last axis."""
    out={}
    for key,value in poly.items():
        degree=key[4]
        for j in range(degree+1):
            k=key[:4]+(j,)
            out[k]=out.get(k,F(0))+value*comb(degree,j)*lower**(degree-j)*(upper-lower)**j
    return {k:v for k,v in out.items() if v}


def main():
    signal.alarm(570)
    p=argparse.ArgumentParser()
    p.add_argument('--s',type=int,choices=[-1,1],default=-1)
    p.add_argument('--triangle',choices=['low','high'],default='low')
    p.add_argument('--ordering',choices=['A<B','A>B'],default='A>B')
    p.add_argument('--event',choices=['p10','p01'],default='p10')
    p.add_argument('--lower',default='1/3')
    p.add_argument('--upper',default='1')
    p.add_argument('--orientation',type=int,choices=[-1,1],default=1)
    p.add_argument('--simplex',type=int)
    args=p.parse_args();start=time.monotonic();lower,upper=F(args.lower),F(args.upper)
    assert args.ordering=='A>B','ST/CO cutoff proved here only for nu<lambda'
    assert 0<=lower<=F(1,3),'a larger uniform cutoff has not been justified'
    assert lower<upper<=1
    domains=json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains']
    domain=next(d for d in domains if all(d[k]==getattr(args,k) for k in ('s','triangle','ordering','event')))
    P,S,removed=prepare(domain)
    P,S=cut_lambda(P,lower,upper),cut_lambda(S,lower,upper)
    P={k:v*args.orientation for k,v in P.items()}
    indices=[args.simplex] if args.simplex is not None else range(len(domain['simplices']))
    rows=[]
    for i in indices:
        summary,_=chart(domain,P,S,removed,i)
        rows.append(summary)
        stem='lambda_cut_s'+str(args.s)+'_'+args.triangle+'_'+args.event+'_lo'+str(lower).replace('/','_')+'_hi'+str(upper).replace('/','_')+'_o'+str(args.orientation)
        out=Path(__file__).with_name(stem+'_'+str(i)+'.json')
        summary.update(lambda_interval=[lower,upper],substitution='lambda=lower+(upper-lower)*Z',scope='producer; independent reconstruction not yet supplied')
        out.write_text(json.dumps(summary,default=str,sort_keys=True,indent=2)+'\n')
    result={'scope':'necessary stationary domain, not all feasible couplings','parameters':vars(args),'charts':rows,'elapsed_seconds':time.monotonic()-start}
    out=Path(__file__).with_name(stem+'_summary.json')
    out.write_text(json.dumps(result,default=str,sort_keys=True,indent=2)+'\n')
    print(json.dumps(result,default=str,sort_keys=True))

if __name__=='__main__':main()

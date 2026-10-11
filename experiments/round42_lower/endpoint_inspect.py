"""Exact affine-factor inspection of Pcrit(1), with every division checked."""
from fractions import Fraction as F
from pathlib import Path
import json, signal, sys, time

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from certificate_tools import strip_positive_size, polynomial_digest
from polynomial_exact import constant, variable, plus, times, scaled


def endpoint(poly,value=F(1)):
    out={}
    for key,c in poly.items():
        k=key[:4]+(0,);out[k]=out.get(k,F(0))+c*value**key[4]
    return {k:c for k,c in out.items() if c}


def affine_divide(poly,row):
    axis=next(i for i,c in enumerate(row[1:]) if c)
    work=dict(poly);quotient={};leading=F(row[axis+1])
    divisor=plus(constant(row[0]),*[scaled(variable(i),v) for i,v in enumerate(row[1:])])
    while any(k[axis] for k in work):
        key=max((k for k in work if k[axis]),key=lambda k:k[axis])
        coefficient=work[key]/leading
        q=list(key);q[axis]-=1;q=tuple(q)
        quotient[q]=quotient.get(q,F(0))+coefficient
        for d,c in divisor.items():
            k=tuple(x+y for x,y in zip(q,d));work[k]=work.get(k,F(0))-coefficient*c
            if not work[k]:del work[k]
    quotient={k:c for k,c in quotient.items() if c}
    assert plus(times(divisor,quotient),work)==poly
    return quotient,work


def main():
    signal.alarm(530);started=time.monotonic();records=[]
    domains=json.loads((ROOT/'experiments/round41/lower_domains.json').read_text())['domains']
    for domain in domains:
        s,event=domain['s'],domain['event'];model=full_model(s,'low','A<B',event)
        source,removed=strip_positive_size(model['critical']);value=endpoint(source)
        factors=[];work=value
        minima=tuple(min(k[i] for k in work) for i in range(5))
        if any(minima):
            factors.append({'monomial':list(minima)})
            work={tuple(k[i]-minima[i] for i in range(5)):c for k,c in work.items()}
        candidates=[('p+q',(0,0,0,1,1)),('2p-q',(0,0,0,2,-1)),('2q-p',(0,0,0,-1,2)),
                    ('alpha',(0,1,0,0,0)),('1-alpha',(1,-1,0,0,0)),
                    ('rho',(0,0,1,0,0)),('1-rho',(1,0,-1,0,0)),
                    ('alphaS',(0,1,0,-s,0)),('1-alphaS',(1,-1,0,s,0)),
                    ('rhoS',(0,0,1,0,s)),('1-rhoS',(1,0,-1,0,-s))]
        candidates += [(name,tuple(map(F,row))) for name,row in domain['inequalities']]
        tested=set()
        for name,row in candidates:
            row=tuple(map(F,row))
            if row in tested:continue
            tested.add(row);power=0
            while work:
                quotient,remainder=affine_divide(work,row)
                if remainder:break
                work=quotient;power+=1
            if power:factors.append({'name':name,'row':list(map(str,row)),'power':power})
        record={'s':s,'event':event,'source_removed_size_factors':removed,
                'source_terms':len(source),'endpoint_terms':len(value),'endpoint_digest':polynomial_digest(value),
                'factors':factors,'residual_terms':len(work),
                'residual_parameter_degree':max(sum(k[:4]) for k in work),
                'residual':[(list(k),str(c)) for k,c in sorted(work.items())]}
        records.append(record)
        print(json.dumps({k:v for k,v in record.items() if k!='residual'},sort_keys=True),flush=True)
    result={'scope':'exact endpoint factor inspection; factors alone certify no endpoint sign',
            'records':records,'elapsed_seconds':time.monotonic()-started}
    Path(__file__).with_name('endpoint_inspection.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')


if __name__=='__main__':main()

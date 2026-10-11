"""New endpoint-only G(1) test, not a reconstruction of critical certificates42."""
from fractions import Fraction as F
from pathlib import Path
import json, signal, sys, time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import plus,scaled
from certificate_tools import strip_positive_size,chart_certificate,polynomial_digest,digest
sys.path.insert(0,str(ROOT/'experiments/round42_lower'))
from endpoint_inspect import endpoint,affine_divide


def main():
    signal.alarm(520)
    started=time.monotonic()
    domains=json.loads((ROOT/'experiments/round41/lower_domains.json').read_text())['domains']
    records=[]
    for domain in domains:
        s,event=domain['s'],domain['event']
        model=full_model(s,'low','A<B',event)
        poly,removed=strip_positive_size(endpoint(plus(model['NU'],scaled(model['NX'],-1))))
        work=poly;factors=[]
        candidates=[('p',(0,0,0,1,0)),('q',(0,0,0,0,1)),
                    ('2p-q',(0,0,0,2,-1)),('2q-p',(0,0,0,-1,2)),
                    ('alphaS',(0,1,0,-s,0)),('1-alphaS',(1,-1,0,s,0)),
                    ('rhoS',(0,0,1,0,s)),('1-rhoS',(1,0,-1,0,-s))]
        for name,row in candidates:
            power=0
            while work:
                quotient,remainder=affine_divide(work,row)
                if remainder:break
                work=quotient;power+=1
            if power:factors.append({'name':name,'row':row,'power':power})
        rows=[]
        for i,indices in enumerate(domain['simplices']):
            vertices=[tuple(map(F,domain['vertices'][j])) for j in indices]
            row=chart_certificate(poly,vertices,F(0),F(1),True)
            rows.append({'simplex':i,'vertex_indices':indices,**row})
        record={'s':s,'event':event,'domain_digest':digest(domain),
                'polynomial_digest':polynomial_digest(poly),'removed_size_factors':removed,
                'terms':len(poly),'factors':factors,'residual_terms':len(work),
                'nonnegative_charts':sum(r['negative_count']==0 for r in rows),
                'strict_charts':sum(r['strict_for_positive_sizes_and_strict_ratio'] for r in rows),
                'charts':rows}
        records.append(record)
        print(json.dumps({k:v for k,v in record.items() if k!='charts'},default=str,sort_keys=True),flush=True)
    result={'scope':'endpoint G(1) exact sign representation; failure is not a counterexample',
            'records':records,'elapsed_seconds':time.monotonic()-started}
    Path(__file__).with_name('endpoint_gap.json').write_text(json.dumps(result,default=str,sort_keys=True,indent=2)+'\n')


if __name__=='__main__':main()

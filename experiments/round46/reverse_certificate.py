"""Construct a certificate on low-plus simplex 0; no claim on simplex 1."""
from reverse_projection import *

def selected_domain():
    return next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['s']==1 and d['triangle']=='low' and d['event']=='p10' and d['ordering']=='A<B')

def certificate():
    d=selected_domain();model=full_model(1,'low','A<B','p10');polys=forms(model,1);records=[]
    for name in ('NZ','line11_obstruction'):
        raw=polys[name];minimum=tuple(min(k[i] for k in raw) if i<4 else 0 for i in range(5));poly={tuple(k[i]-minimum[i] for i in range(5)):v for k,v in raw.items()};poly,factors=strip_positive_size(poly)
        vs=[tuple(map(F,d['vertices'][i])) for i in d['simplices'][0]]
        c=chart_certificate(poly,vs,F(1,3),F(1),False);assert c['strict_for_positive_sizes_and_strict_ratio']
        records.append(dict(form=name,positive_monomial=list(minimum),positive_size_factors=factors,**c))
    return dict(version=1,s=1,triangle='low',event='p10',ordering='A<B',simplex=0,vertex_indices=d['simplices'][0],domain_digest=digest(d),nu_interval=['1/3','1'],records=records,basis_count=sum(c['basis_count'] for c in records),scope='Only low-plus simplex0: NZ>0 and -Rw-(3mu1-3)tau NX>0 imply a negative hard line11 mass at full stationarity; no extra full phase excluded.')

if __name__=='__main__':
    signal.alarm(550);start=time.monotonic();doc=certificate();Path(__file__).with_name('reverse_certificate.json').write_text(json.dumps(doc,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status='BUILT',coefficients=doc['basis_count'],elapsed_seconds=time.monotonic()-start)))

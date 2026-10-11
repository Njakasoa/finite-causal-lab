"""One motivated conditional mass certificate: -mass2 + k alphaS tau G."""
from fractions import Fraction as F
from math import lcm, comb
from pathlib import Path
import json, signal, sys, time

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import plus, scaled, times, variable, divide_linear
from bernstein_exact import affine_integer, integer_to_bernstein, integer_from_bernstein
from certificate_tools import zero_faces, digest, polynomial_digest


def chart(vertices,source,corrector):
    n=max(sum(k[:4]) for p in (source,corrector) for k in p)
    m=max(k[4] for p in (source,corrector) for k in p)
    scale=lcm(*(v.denominator for p in (source,corrector) for v in p.values()))
    coefficient_rows=[];scales=[]
    for poly in (source,corrector):
        power,a=affine_integer(poly,vertices,n,scale)
        bern,b=integer_to_bernstein(power,n,m)
        assert integer_from_bernstein(bern,n,m)==power
        coefficient_rows.append(bern);scales.append((a,b))
    assert scales[0]==scales[1]
    low=F(0);upper=None;low_key=upper_key=None;unrepairable=[]
    a,b=coefficient_rows
    for key in sorted(set(a)|set(b)):
        av,bv=a.get(key,0),b.get(key,0)
        if bv>0:
            bound=F(-av,bv)
            if bound>low:low,low_key=bound,key
        elif bv<0:
            bound=F(-av,bv)
            if upper is None or bound<upper:upper,upper_key=bound,key
        elif av<0:
            unrepairable.append({'key':list(key),'source':str(av),'corrector':'0'})
    row={'parameter_degree':n,'lambda_degree':m,'basis_count':comb(n+4,4)*(m+1),
         'lower':str(low),'upper':str(upper),'lower_key':low_key,'upper_key':upper_key,
         'zero_corrector_negative_count':len(unrepairable),
         'zero_corrector_negative_examples':unrepairable[:4]}
    if unrepairable or upper is not None and upper<low:
        row['status']='NO_NONNEGATIVE_CONSTANT_IN_THIS_BASIS'
        return row
    kappa=low+1 if upper is None else (low+upper)/2
    bern={k:F(a.get(k,0))+kappa*b.get(k,0) for k in set(a)|set(b)}
    bern={k:v for k,v in bern.items() if v}
    assert all(v>0 for v in bern.values())
    faces=zero_faces(bern,n,vertices);lower=zero_faces(bern,n,vertices,True)
    row.update(status='NONNEGATIVE_CERTIFICATE',kappa=str(kappa),
               strict_interior=all(f['excluded_by_strict_size_or_ratio'] for f in faces),
               strict_at_zero=all(f['excluded_by_strict_size_or_ratio'] for f in lower),
               interior_zero_faces=faces,lower_zero_faces=lower,
               coefficient_digest=digest([(list(k),str(v)) for k,v in sorted(bern.items())]))
    return row


def main():
    signal.alarm(520);start=time.monotonic()
    domains=[d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains']
             if d.get('event')=='p10' and d.get('ordering')=='A<B']
    records=[]
    for domain in domains:
        model=full_model(domain['s'],domain['triangle'],'A<B','p10')
        alpha,p,q=variable(0),variable(2),variable(3)
        alpha_s=plus(alpha,scaled(p,-domain['s']))
        gap=plus(model['NU'],scaled(model['NX'],-1))
        source=scaled(model['hard_mass_nums'][2],-1)
        corrector=times(alpha_s,model['hardfactor'],gap)
        removed=0
        while True:
            lhs,lr=divide_linear(source,2,3)
            rhs,rr=divide_linear(corrector,2,3)
            if lr or rr:break
            source,corrector=lhs,rhs;removed+=1
        rows=[]
        for i,ids in enumerate(domain['simplices']):
            vertices=[tuple(map(F,domain['vertices'][j])) for j in ids]
            rows.append({'simplex':i,'vertex_indices':ids,**chart(vertices,source,corrector)})
        row={'s':domain['s'],'triangle':domain['triangle'],'domain_digest':digest(domain),
             'source_digest':polynomial_digest(source),'corrector_digest':polynomial_digest(corrector),
             'common_positive_size_factors_removed':removed,'charts':rows,
             'successful_charts':sum(r['status']=='NONNEGATIVE_CERTIFICATE' for r in rows)}
        records.append(row)
        print(json.dumps({'s':domain['s'],'triangle':domain['triangle'],
                          'successful_charts':row['successful_charts'],'charts':len(rows),
                          'zero_corrector_negative_charts':sum(r['zero_corrector_negative_count']>0 for r in rows)},sort_keys=True),flush=True)
    result={'scope':'new low-degree conditional mass attempt; at mass2>=0 and G<0, each k>=0 makes this polynomial<=0; representation failure is inconclusive',
            'candidate':'-mass2 + k alphaS tau G','lambda_interval':['0','1'],
            'records':records,'elapsed_seconds':time.monotonic()-start}
    (HERE/'conditional_mass_probe.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')


if __name__=='__main__':main()

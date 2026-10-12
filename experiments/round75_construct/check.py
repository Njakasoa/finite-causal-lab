"""Read-only exact replay: scalar MX72 model, domain and inverse Bernstein74.

The sole output is the requested --output. Certificate rational lists are
compared entry by entry. This shares the historical scalar model72 and
verified rational transform/domain code74, not the discovery model74.
"""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import argparse,json,signal,time
from experiments.round72.full_stationarity import reconstruct
from experiments.round74_construct.check import reconstruct_domain,affine_expand,to_bernstein,inverse_bernstein,strict_zero_faces,plain,digest,encoded_hash

HERE=Path(__file__).resolve().parent

def affine_row(poly):
    assert all(sum(k)<=1 and not any(k[4:]) for k in poly.terms)
    return (poly.terms.get((0,)*6,F(0)),)+tuple(poly.terms.get(tuple(int(i==j) for i in range(6)),F(0)) for j in range(4))

def projected_rows(data,sign):
    la,ha,lb,hb=(2,1,1,2) if sign==1 else (1,2,2,1)
    rows=[(0,0,0,1,0),(0,0,0,0,1),(0,0,0,2,-1),(0,0,0,-1,2),
          (0,1,0,-la,0),(1,-1,0,-ha,0),(0,0,1,0,-lb),(1,0,-1,0,-hb)]
    for layer in ('hard','soft'):
        cells=data[layer]
        rows.extend(affine_row(mass) for kind,cell,mass,k in cells if k==0)
        for kind,cell,lower,ld in cells:
            if ld<=0:continue
            for kind,cell,upper,ud in cells:
                if ud<0:rows.append(affine_row(-ud*lower+ld*upper))
    normalized=set()
    for row in rows:
        row=tuple(map(F,row));scale=next((abs(v) for v in row if v),None)
        if scale:normalized.add(tuple(v/scale for v in row))
    return tuple(sorted(normalized))

def sources(data):
    out={f"{m['layer']}_{m['kind']}_{''.join(map(str,m['cell']))}":-m['numerator'] for m in data['masses']}
    out.update(scale_X=-data['scale_bounds']['X'],scale_w=-data['scale_bounds']['w'],Ga=data['Ga'],Gb=data['Gb'])
    out.update({'-Ga':-data['Ga'],'-Gb':-data['Gb']})
    return out

def verify(certificate):
    cases=[]
    for case in certificate['cases']:
        index,sign=case['index'],case['sign'];context=tuple(case['context'])
        data=reconstruct(index,sign,*context);assert plain(data['circuit'])==case['circuit']
        for key in ('t','y'):
            poly=data['t'] if key=='t' else data['V'][1]
            assert [[list(k),str(v)] for k,v in sorted(poly.terms.items())]==case[key]
        domain=reconstruct_domain(projected_rows(data,sign));archived=case['domain']
        for field in ('inequalities','vertices','dimension','simplices'):
            assert plain(domain[field])==archived[field],('domain mismatch',field,index,sign)
        assert sorted(map(tuple,archived['facets']))==list(domain['facets'])
        assert [tuple(r['simplex']) for r in case['cells']]==list(domain['simplices'])
        polynomials=sources(data);rows=[]
        for number,cell in enumerate(case['cells']):
            base=polynomials[cell['source']];c,d=F(cell['c']),F(cell['d'])
            assert digest(base)==cell['source_polynomial_sha256']
            poly=base+c*data['Ga']+d*data['Gb'];assert digest(poly)==cell['polynomial_sha256']
            degree=cell['profile_degree'];angles=tuple(cell['angular_degrees'])
            assert all(sum(k[:4])<=degree and all(k[i]<=angles[i-4] for i in (4,5)) for k in poly.terms)
            vertices=[domain['vertices'][i] for i in cell['simplex']]
            power,scale=affine_expand(poly,vertices,degree);co,extra=to_bernstein(power,degree,angles)
            assert all(v>=0 for v in co.values())
            assert inverse_bernstein(co,degree,angles)=={k:extra*v for k,v in power.items()}
            zeros=strict_zero_faces(co,vertices,degree);assert zeros==cell['zero_faces']
            encoded=[[list(k),str(F(v,scale*extra))] for k,v in sorted(co.items()) if v]
            assert encoded==cell['coefficients'],('rational list mismatch',index,sign,number)
            assert encoded_hash(encoded)==cell['coefficient_sha256']
            assert len(encoded)==cell['positive_coefficients']
            slots=comb(degree+4,4)*(angles[0]+1)*(angles[1]+1);assert slots==cell['coefficient_slots']
            rows.append({'number':number,'simplex':cell['simplex'],'source':cell['source'],'c':str(c),'d':str(d),
                         'coefficient_slots':slots,'positive_coefficients':len(encoded),'excluded_zero_faces':len(zeros),
                         'coefficient_sha256':cell['coefficient_sha256'],'inverse_to_power_basis':True,'rational_list_compared':True})
        cases.append({'index':index,'sign':sign,'context':context,'circuit':data['circuit'],'cells':rows})
        print(json.dumps({'event':'verified_case','index':index,'sign':sign,'cells':len(rows)}),flush=True)
    for field in ('cells','coefficient_slots','positive_coefficients','excluded_zero_faces'):
        actual=sum(len(c['cells']) for c in cases) if field=='cells' else sum(r[field] for c in cases for r in c['cells'])
        assert certificate[field]==actual
    return cases

def main():
    signal.alarm(540);started=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--certificate',type=Path,default=HERE/'certificate_216_217.json');p.add_argument('--output',type=Path,default=HERE/'verification_216_217.json');a=p.parse_args();certificate=json.loads(a.certificate.read_text());cases=verify(certificate)
    out={'status':'PASS_EXACT_UNIFORM_MASS_GRADIENT_REPLAY','cases':cases,**{k:certificate[k] for k in ('cells','coefficient_slots','positive_coefficients','excluded_zero_faces')},
         'scalar_model_independent_of_discovery':'round72/full_stationarity.py','transform_and_domain_reused':'round74_construct/check.py',
         'compiled_formalisation':False,'external_counterreview_done':False,'elapsed_seconds':time.monotonic()-started,'scope':certificate['scope']}
    a.output.write_text(json.dumps(out,indent=2,default=str)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='cases'}),flush=True)
if __name__=='__main__':main()

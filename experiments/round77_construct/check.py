"""Exact read-only replay from scalar72, independent of discovery model74.

Only the explicitly requested --output is written. All rational coefficient
lists and inverse basis transformations are compared in full.
"""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import argparse,json,signal,time
from experiments.round72.full_stationarity import reconstruct
from experiments.round74_construct.check import reconstruct_domain,affine_expand,to_bernstein,inverse_bernstein,strict_zero_faces,plain,digest,encoded_hash
from experiments.round75_construct.check import projected_rows,sources
from .common import GROUPS,ANGLE_ORDER,DIAGONAL_UNION,obligations,transform,audited_reference

CONTEXT={48:(0,0,0),49:(0,0,0),51:(0,0,0),109:(0,1,-1),110:(0,1,-1),111:(0,1,-1),112:(0,1,-1),162:(1,0,-1)}
CIRCUIT={48:(0,1,1,1),49:(0,1,1,1),51:(0,1,0,1),109:(1,0,0,1),110:(1,0,0,1),111:(1,0,1,0),112:(1,0,1,0),162:(1,1,0,1)}

def verify(certificate):
    assert certificate['group'] in GROUPS
    expected=obligations(certificate['group'])
    assert list(map(tuple,certificate['obligations']))==expected
    assert [(c['index'],c['sign']) for c in certificate['cases']]==expected
    cases=[]
    for case in certificate['cases']:
        index,sign=case['index'],case['sign'];context=tuple(case['context']);assert context==CONTEXT[index]
        angle_map='a=uv,b=v' if index in ANGLE_ORDER else 'identity'
        assert case['dual_audit_reference']==audited_reference(index,angle_map)
        if index in ANGLE_ORDER:
            assert case['physical_angle_order']==ANGLE_ORDER[index]
            assert case['diagonal_double_link_union']==DIAGONAL_UNION[index]
        data=reconstruct(index,sign,*context);assert tuple(data['circuit'])==CIRCUIT[index]
        assert plain(data['circuit'])==case['circuit']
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
            assert cell['number']==number and cell['angle_map']==angle_map
            base=polynomials[cell['source']];assert digest(base)==cell['source_polynomial_sha256']
            c,d=F(cell['c']),F(cell['d']);poly=transform(base+c*data['Ga']+d*data['Gb'],angle_map)
            assert digest(poly)==cell['polynomial_sha256']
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
            rows.append({'number':number,'simplex':cell['simplex'],'source':cell['source'],'c':str(c),'d':str(d),'angle_map':angle_map,
                         'coefficient_slots':slots,'positive_coefficients':len(encoded),'excluded_zero_faces':len(zeros),
                         'coefficient_sha256':cell['coefficient_sha256'],'inverse_to_power_basis':True,'rational_list_compared':True})
        cases.append({'index':index,'sign':sign,'context':context,'circuit':data['circuit'],'cells':rows})
        print(json.dumps({'event':'verified_case','index':index,'sign':sign,'cells':len(rows)}),flush=True)
    for field in ('cells','coefficient_slots','positive_coefficients','excluded_zero_faces'):
        actual=sum(len(c['cells']) for c in cases) if field=='cells' else sum(r[field] for c in cases for r in c['cells'])
        assert certificate[field]==actual
    return cases

def main():
    signal.alarm(540);began=time.monotonic();ap=argparse.ArgumentParser()
    ap.add_argument('--certificate',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
    certificate=json.loads(a.certificate.read_text());cases=verify(certificate)
    out={'status':'PASS_EXACT_UNIFORM_W_LT_X_MASS_GRADIENT_REPLAY','group':certificate['group'],'cases':cases,
         **{k:certificate[k] for k in ('cells','coefficient_slots','positive_coefficients','excluded_zero_faces')},
         'scalar_model_independent_of_discovery':'round72/full_stationarity.py','historical75_helpers_read_only':True,
         'compiled_formalisation':False,'external_counterreview_done':False,
         'elapsed_seconds':time.monotonic()-began,'scope':certificate['scope']}
    a.output.write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='cases'}),flush=True)
if __name__=='__main__':main()

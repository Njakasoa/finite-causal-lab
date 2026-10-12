"""Round76 bounded discovery, reusing frozen75 tools read-only.

Failures are coefficient ansatz failures only, not physical examples.
"""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import argparse,json,signal,time
from experiments.round74_construct.model import reconstruct,projected_rows
from experiments.round74_construct.mass_probe import physical_zero_faces,digest
from experiments.round74_construct.separator_probe import find_separator
from experiments.round74_construct.curate import coefficients
from experiments.round65_separator.domain import build
from experiments.round75_construct.curate import source_polynomials
from .common import transform,audited_reference

HERE=Path(__file__).resolve().parent

def run(index,sign,bound,limit,angle_map='identity',audit_path=None):
    started=time.monotonic();d=reconstruct(index,sign);domain=build(projected_rows(d))
    reference=None
    if angle_map!='identity':
        assert audit_path is not None,'physical adaptation requires independent dual audit'
        reference=audited_reference(index,angle_map,audit_path)
    sources={name:transform(poly,angle_map) for name,poly in source_polynomials(d).items() if name not in ('Ga','Gb','-Ga','-Gb')}
    original_ga,original_gb=transform(d['Ga'],angle_map),transform(d['Gb'],angle_map)
    all_polys=list(sources.values())+[original_ga,original_gb]
    degree=max(sum(k[:4]) for p in all_polys for k in p.terms)
    angles=tuple(max(k[i] for p in all_polys for k in p.terms) for i in (4,5))
    out={'status':'BOUNDED_EXACT_MASS_GRADIENT_DISCOVERY','index':index,'sign':sign,'bound':str(bound),
         'domain':domain,'profile_degree':degree,'angular_degrees':angles,'rows':[],
         'angle_map':angle_map,'dual_audit_reference':reference,
         'scope':'Complete closed profile cover; independent angles or independently audited physical triangle. Failures are coefficient ansatz failures, not physical examples.'}
    print(json.dumps({'event':'start','index':index,'sign':sign,'cells':len(domain['simplices']),'degree':degree,'angles':angles,'angle_map':angle_map}),flush=True)
    for number,simplex in enumerate(domain['simplices']):
        if limit is not None and number>=limit:break
        vertices=[domain['vertices'][i] for i in simplex];assert len(vertices)==5
        co={name:coefficients(p,vertices,degree,angles) for name,p in sources.items()}
        ga=coefficients(original_ga,vertices,degree,angles);gb=coefficients(original_gb,vertices,degree,angles)
        attempts=[];chosen=None
        for name,values in list(co.items())+[(n,v) for n,v in (('Ga',ga),('-Ga',{k:-v for k,v in ga.items()}),('Gb',gb),('-Gb',{k:-v for k,v in gb.items()}))]:
            neg=[(k,v) for k,v in values.items() if v<0]
            if not neg:
                zero,bad=physical_zero_faces(values,vertices,degree)
                row={'source':name,'c':'0','d':'0','zero_faces':zero,'bad_faces':bad,'method':'direct'}
                if not bad:chosen=row;break
        if chosen is None:
            ordered=sorted(co,key=lambda name:sum(v<0 for v in co[name].values()))
            for name in ordered:
                point,failure=find_separator(co[name],ga,gb,bound)
                if point is not None:
                    combined={k:co[name].get(k,F(0))+point[0]*ga.get(k,F(0))+point[1]*gb.get(k,F(0)) for k in set(co[name])|set(ga)|set(gb)}
                    zero,bad=physical_zero_faces(combined,vertices,degree)
                    row={'source':name,'c':str(point[0]),'d':str(point[1]),'zero_faces':zero,'bad_faces':bad,'method':'two_gradients'}
                    if not bad:chosen=row;break
                    attempts.append(row)
                else:attempts.append({'source':name,'failed_row':failure})
        out['rows'].append({'number':number,'simplex':simplex,'chosen':chosen,'attempts':attempts})
        out['elapsed_seconds']=time.monotonic()-started
        out['complete']=len(out['rows'])==len(domain['simplices']);out['passed']=sum(r['chosen'] is not None for r in out['rows'])
        (HERE/f'probe_{index}_{sign}.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
        print(json.dumps({'event':'cell','index':index,'sign':sign,'number':number,'chosen':{k:v for k,v in chosen.items() if k not in ('zero_faces','bad_faces')} if chosen else None,'passed':out['passed'],'elapsed':out['elapsed_seconds']}),flush=True)
    return out

def main():
    signal.alarm(540);ap=argparse.ArgumentParser();ap.add_argument('--index',type=int,required=True);ap.add_argument('--sign',type=int,choices=(-1,1),required=True);ap.add_argument('--bound',type=F,default=F(10000));ap.add_argument('--limit',type=int);ap.add_argument('--angle-map',choices=('identity','a=u,b=uv','a=uv,b=v'),default='identity');ap.add_argument('--dual-audit',type=Path);a=ap.parse_args();run(a.index,a.sign,a.bound,a.limit,a.angle_map,a.dual_audit)
if __name__=='__main__':main()

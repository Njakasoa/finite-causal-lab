"""Bounded exact mass/gradient separator discovery for the eight w<x cards.

Nonnegative Bernstein coefficients and strict physical faces are verified
exactly.  Failure concerns this finite multiplier ansatz, never feasibility.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,time
from experiments.round74_construct.model import reconstruct,projected_rows
from experiments.round65_separator.domain import build
from experiments.round74_construct.mass_probe import physical_zero_faces
from experiments.round74_construct.separator_probe import find_separator
from experiments.round75_construct.curate import coefficients,source_polynomials
from .common import HERE,ANGLE_ORDER,transform,audited_reference,obligations

def run(index,sign,bound,limit,start,checkpoint=None):
    assert (index,sign) in obligations()
    began=time.monotonic();data=reconstruct(index,sign);domain=build(projected_rows(data))
    angle_map='a=uv,b=v' if index in ANGLE_ORDER else 'identity'
    reference=audited_reference(index,angle_map)
    sources={name:transform(poly,angle_map) for name,poly in source_polynomials(data).items()
             if name not in ('Ga','Gb','-Ga','-Gb')}
    ga_poly,gb_poly=(transform(data[name],angle_map) for name in ('Ga','Gb'))
    all_polys=list(sources.values())+[ga_poly,gb_poly]
    degree=max(sum(k[:4]) for poly in all_polys for k in poly.terms)
    angles=tuple(max(k[i] for poly in all_polys for k in poly.terms) for i in (4,5))
    out={'status':'BOUNDED_EXACT_W_LT_X_SEPARATOR_DISCOVERY','index':index,'sign':sign,
         'bound':str(bound),'domain':domain,'profile_degree':degree,'angular_degrees':angles,
         'angle_map':angle_map,'dual_audit_reference':reference,'rows':[]}
    if checkpoint:checkpoint.write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps({'event':'start','index':index,'sign':sign,'cells':len(domain['simplices']),
                      'degree':degree,'angles':angles,'angle_map':angle_map,'start':start,'limit':limit}),flush=True)
    for number,simplex in enumerate(domain['simplices']):
        if number<start:continue
        if limit is not None and len(out['rows'])>=limit:break
        vertices=[domain['vertices'][i] for i in simplex]
        co={name:coefficients(poly,vertices,degree,angles) for name,poly in sources.items()}
        ga,gb=(coefficients(poly,vertices,degree,angles) for poly in (ga_poly,gb_poly))
        chosen=None;attempts=[]
        direct=list(co.items())+[(name,values) for name,values in
                (('Ga',ga),('-Ga',{k:-v for k,v in ga.items()}),('Gb',gb),('-Gb',{k:-v for k,v in gb.items()}))]
        for name,values in direct:
            if all(v>=0 for v in values.values()):
                zero,bad=physical_zero_faces(values,vertices,degree)
                if not bad:
                    chosen={'source':name,'c':'0','d':'0','zero_faces':zero,'bad_faces':bad,'method':'direct'};break
        if chosen is None:
            for name in sorted(co,key=lambda name:sum(v<0 for v in co[name].values())):
                point,failure=find_separator(co[name],ga,gb,bound)
                if point is None:
                    attempts.append({'source':name,'failed_row':failure});continue
                values={k:co[name].get(k,F(0))+point[0]*ga.get(k,F(0))+point[1]*gb.get(k,F(0))
                        for k in set(co[name])|set(ga)|set(gb)}
                zero,bad=physical_zero_faces(values,vertices,degree)
                trial={'source':name,'c':str(point[0]),'d':str(point[1]),'zero_faces':zero,'bad_faces':bad,'method':'two_gradients'}
                if not bad:chosen=trial;break
                attempts.append(trial)
        out['rows'].append({'number':number,'simplex':simplex,'chosen':chosen,'attempts':attempts})
        out['elapsed_seconds']=time.monotonic()-began
        out['complete']=start==0 and len(out['rows'])==len(domain['simplices'])
        out['passed']=sum(row['chosen'] is not None for row in out['rows'])
        if checkpoint:checkpoint.write_text(json.dumps(out,indent=2,default=str)+'\n')
        print(json.dumps({'event':'cell','index':index,'sign':sign,'number':number,
                          'chosen':{k:v for k,v in chosen.items() if k not in ('zero_faces','bad_faces')} if chosen else None,
                          'passed':out['passed'],'elapsed':out['elapsed_seconds']}),flush=True)
    out['scope']='Exact finite Bernstein separator ansatz, continuous marginal relaxation and independently audited physical angles. Unchosen cells are unresolved, never physical counterexamples.'
    return out

def main():
    signal.alarm(540);ap=argparse.ArgumentParser();ap.add_argument('--index',type=int,required=True)
    ap.add_argument('--sign',type=int,choices=(-1,1),required=True);ap.add_argument('--bound',type=F,default=F(10000))
    ap.add_argument('--limit',type=int);ap.add_argument('--start',type=int,default=0);ap.add_argument('--output',type=Path,required=True)
    a=ap.parse_args();out=run(a.index,a.sign,a.bound,a.limit,a.start,a.output);a.output.write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('rows','domain')}),flush=True)
if __name__=='__main__':main()

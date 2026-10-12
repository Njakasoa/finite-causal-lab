"""Bounded retry on independently audited physical triangles, preserving failures.

Original Ga/Gb are combined before substitution; these are not gradients in u,v.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,hashlib,json,signal,time
from experiments.round74_construct.model import reconstruct,projected_rows
from experiments.round74_construct.separator_probe import find_separator
from experiments.round65_separator.domain import build
from .common import ROOT,ANGLE_ORDER,ANGLE_MAP,transform,coefficients,source_polynomials,physical_zero_faces
HERE=Path(__file__).resolve().parent

def run(index,sign,bound,audit_path):
    started=time.monotonic();old=json.loads((HERE/f'probe_{index}_{sign}.json').read_text())
    assert old['complete'];assert index in ANGLE_ORDER
    audit=json.loads(audit_path.read_text())
    assert audit['status']=='PASS_INDEPENDENT_DUAL_CONTENT_RECONSTRUCTION'
    assert index in audit['indices'] and audit['exact_angular_inverses']
    assert any(r['index']==index and r['ab_order']==0 and r['double_link_union']==196+index%2 for r in audit['rows'])
    angle_map=ANGLE_MAP[ANGLE_ORDER[index]]
    reference={'path':str(audit_path.resolve().relative_to(ROOT)),
               'sha256':hashlib.sha256(audit_path.read_bytes()).hexdigest(),
               'physical_angle_order':ANGLE_ORDER[index]}
    data=reconstruct(index,sign);domain=build(projected_rows(data));assert json.loads(json.dumps(domain,default=str))==old['domain']
    sources={n:transform(p,angle_map) for n,p in source_polynomials(data).items() if n not in ('Ga','Gb','-Ga','-Gb')}
    ga,gb=transform(data['Ga'],angle_map),transform(data['Gb'],angle_map)
    all_polys=list(sources.values())+[ga,gb]
    degree=max(sum(k[:4]) for p in all_polys for k in p.terms)
    angles=tuple(max(k[i] for p in all_polys for k in p.terms) for i in (4,5))
    failed=[r for r in old['rows'] if r['chosen'] is None]
    out={'status':'BOUNDED_EXACT_TRIANGULAR_MASS_GRADIENT_RETRY','index':index,'sign':sign,
         'angle_map':angle_map,'physical_angle_order':ANGLE_ORDER[index],
         'dual_audit_reference':reference,'diagonal_double_link_union':196+index%2,
         'diagonal':'a=b excluded separately by MX72/DL65; all eight union columns tight for same dual',
         'domain':domain,'profile_degree':degree,'angular_degrees':angles,'rows':[],'bound':str(bound),
         'scope':'Only previously failed cells retried. u,v in (0,1), diagonal separate. Failed coefficient ansatz is not a physical example.'}
    print(json.dumps({'event':'retry_start','index':index,'sign':sign,'cells':len(failed),'map':angle_map,'degree':degree,'angles':angles}),flush=True)
    for original in failed:
        number=original['number'];simplex=original['simplex'];vertices=[domain['vertices'][i] for i in simplex]
        co={n:coefficients(p,vertices,degree,angles) for n,p in sources.items()}
        ca,cb=coefficients(ga,vertices,degree,angles),coefficients(gb,vertices,degree,angles)
        chosen=None;attempts=[]
        for name,values in list(co.items())+[('Ga',ca),('-Ga',{k:-v for k,v in ca.items()}),('Gb',cb),('-Gb',{k:-v for k,v in cb.items()})]:
            if all(v>=0 for v in values.values()):
                zero,bad=physical_zero_faces(values,vertices,degree)
                if not bad:chosen={'source':name,'c':'0','d':'0','zero_faces':zero,'bad_faces':bad,'method':'direct'};break
        if chosen is None:
            for name in sorted(co,key=lambda n:sum(v<0 for v in co[n].values())):
                point,failure=find_separator(co[name],ca,cb,bound)
                if point is not None:
                    combined={k:co[name].get(k,F(0))+point[0]*ca.get(k,F(0))+point[1]*cb.get(k,F(0)) for k in set(co[name])|set(ca)|set(cb)}
                    zero,bad=physical_zero_faces(combined,vertices,degree)
                    row={'source':name,'c':str(point[0]),'d':str(point[1]),'zero_faces':zero,'bad_faces':bad,'method':'two_gradients'}
                    if not bad:chosen=row;break
                    attempts.append(row)
                else:attempts.append({'source':name,'failed_row':failure})
        out['rows'].append({'number':number,'simplex':simplex,'chosen':chosen,'attempts':attempts})
        out['elapsed_seconds']=time.monotonic()-started;out['passed']=sum(r['chosen'] is not None for r in out['rows']);out['complete']=len(out['rows'])==len(failed)
        (HERE/f'triangle_{index}_{sign}.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
        summary={k:v for k,v in chosen.items() if k not in ('zero_faces','bad_faces')} if chosen else None
        print(json.dumps({'event':'retry_cell','index':index,'sign':sign,'number':number,'chosen':summary,'passed':out['passed'],'elapsed':out['elapsed_seconds']}),flush=True)
    return out

def main():
    signal.alarm(540);p=argparse.ArgumentParser();p.add_argument('--index',type=int,required=True);p.add_argument('--sign',type=int,choices=(-1,1),required=True);p.add_argument('--bound',type=F,default=F(10000));p.add_argument('--dual-audit',type=Path,required=True);a=p.parse_args();run(a.index,a.sign,a.bound,a.dual_audit)
if __name__=='__main__':main()

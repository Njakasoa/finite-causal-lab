"""Exact coefficient feasibility for -mass+c*Ga+d*Gb on each profile cell.

The coefficient search is bounded in its two multipliers. Success gives a
candidate certificate; failure means only no separator of this chosen form
and transform within the explicit search box.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,time
from .model import reconstruct,projected_rows
from .mass_probe import physical_zero_faces
from experiments.round65_separator.domain import build
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein

HERE=Path(__file__).resolve().parent


def clip(polygon,A,B,C):
    if not polygon:return []
    out=[]
    previous=polygon[-1];pv=A+B*previous[0]+C*previous[1]
    for current in polygon:
        cv=A+B*current[0]+C*current[1]
        if (pv<0)!=(cv<0):
            step=pv/(pv-cv)
            out.append(tuple(x+step*(y-x) for x,y in zip(previous,current)))
        if cv>=0:out.append(current)
        previous,pv=current,cv
    return out


def find_separator(m,ga,gb,bound):
    polygon=[(-bound,-bound),(bound,-bound),(bound,bound),(-bound,bound)]
    rows=[(m.get(k,F(0)),ga.get(k,F(0)),gb.get(k,F(0))) for k in set(m)|set(ga)|set(gb)]
    rows=sorted(set(rows),key=lambda r:(r[0]>=0,r))
    impossible=None
    for row in rows:
        polygon=clip(polygon,*row)
        if not polygon:impossible=row;break
    if not polygon:return None,impossible
    point=tuple(sum(v[i] for v in polygon)/len(polygon) for i in (0,1))
    assert all(A+B*point[0]+C*point[1]>=0 for A,B,C in rows)
    return point,None


def run(index,sign,bound):
    started=time.monotonic();d=reconstruct(index,sign);domain=build(projected_rows(d));rows=[]
    sources={m['name']:-m['numerator'] for m in d['masses'] if m['name'] in ('2_line_00','2_cube_110')}
    sources.update(Ga=d['Ga'],Gb=d['Gb'])
    degree=max(sum(k[:4]) for p in sources.values() for k in p.terms)
    ad=max(k[4] for p in sources.values() for k in p.terms);bd=max(k[5] for p in sources.values() for k in p.terms)
    for number,simplex in enumerate(domain['simplices']):
        vertices=[domain['vertices'][i] for i in simplex];vertices+=[vertices[0]]*(5-len(vertices))
        coefficients={}
        for name,p in sources.items():
            aff,scale=affine_integer(p.terms,vertices,degree);co,extra=bernstein(aff,degree,(ad,bd))
            coefficients[name]={k:F(v,scale*extra) for k,v in co.items()}
        for name in sources:
            if name in ('Ga','Gb'):continue
            point,failure=find_separator(coefficients[name],coefficients['Ga'],coefficients['Gb'],bound)
            if point:
                out={k:coefficients[name].get(k,F(0))+point[0]*coefficients['Ga'].get(k,F(0))+point[1]*coefficients['Gb'].get(k,F(0))
                     for k in set().union(*(coefficients[n] for n in (name,'Ga','Gb')))}
                assert min(out.values())>=0
                zero,bad=physical_zero_faces(out,vertices,degree)
            else:zero,bad=[],[]
            rows.append({'simplex':simplex,'source':name,'multipliers':point,'failed_coefficient_row':failure,
                         'zero_faces':zero,'unresolved_zero_faces':bad})
        print(json.dumps({'event':'cell_complete','index':index,'sign':sign,'cell':number,
                          'successes':sum(v['multipliers'] is not None and not v['unresolved_zero_faces'] for v in rows)}),flush=True)
    return {'status':'BOUNDED_EXACT_BERNSTEIN_SEPARATOR_DISCOVERY','index':index,'sign':sign,'bound':bound,
            'domain':domain,'profile_degree':degree,'angular_degrees':[ad,bd],'rows':rows,
            'elapsed_seconds':time.monotonic()-started,
            'scope':'Cellwise constant c,d in the displayed box for -mass+c*Ga+d*Gb. A failed coefficient row is not a parameter counterexample. No exhaustion of general polynomial separators.'}


def main():
    signal.alarm(540);ap=argparse.ArgumentParser();ap.add_argument('--index',type=int,default=144);ap.add_argument('--sign',type=int,default=-1);ap.add_argument('--bound',type=F,default=F(100));ap.add_argument('--output',type=Path,default=HERE/'separator_probe.json');a=ap.parse_args()
    out=run(a.index,a.sign,a.bound);a.output.write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps({'status':out['status'],'elapsed_seconds':out['elapsed_seconds'],'successful_cells':len({tuple(r['simplex']) for r in out['rows'] if r['multipliers'] is not None and not r['unresolved_zero_faces']})}),flush=True)

if __name__=='__main__':main()

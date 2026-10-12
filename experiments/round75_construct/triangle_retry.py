"""Second bounded ansatz on the physical b<=a triangle, preserved separately."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,time
from experiments.round74_construct.model import reconstruct,projected_rows
from experiments.round74_construct.mass_probe import physical_zero_faces
from experiments.round74_construct.separator_probe import find_separator
from experiments.round74_construct.curate import coefficients
from experiments.round62_pure_cube.universal_polynomial import variable
from experiments.round65_separator.domain import build

HERE=Path(__file__).resolve().parent

def run(index,sign,bound):
    started=time.monotonic();old=json.loads((HERE/f'probe_{index}_{sign}.json').read_text())
    data=reconstruct(index,sign);domain=build(projected_rows(data))
    assert index in (126,127,128,129)
    replacements=tuple(variable(i) for i in range(5))+(variable(4)*variable(5),)
    sources={m['name']:(-m['numerator']).substitute(replacements) for m in data['masses']}
    sources.update(scale_X=(-data['scale_X']).substitute(replacements),scale_w=(-data['scale_w']).substitute(replacements))
    ga=data['Ga'].substitute(replacements);gb=data['Gb'].substitute(replacements)
    polynomials=list(sources.values())+[ga,gb]
    degree=max(sum(k[:4]) for p in polynomials for k in p.terms)
    angles=tuple(max(k[i] for p in polynomials for k in p.terms) for i in (4,5))
    out={'status':'BOUNDED_EXACT_TRIANGULAR_MASS_GRADIENT_RETRY','index':index,'sign':sign,'angle_map':'a=u,b=uv',
         'diagonal':'a=b excluded separately by MX72/DL65; no extra mass dropped',
         'domain':domain,'profile_degree':degree,'angular_degrees':angles,'rows':[],'bound':str(bound),
         'scope':'Exact retry only for failed profile cells, u,v in(0,1). No conclusion from failed coefficients.'}
    for original in old['rows']:
        if original['chosen'] is not None:continue
        number=original['number'];simplex=original['simplex'];vertices=[domain['vertices'][i] for i in simplex]
        co={name:coefficients(p,vertices,degree,angles) for name,p in sources.items()}
        ca=coefficients(ga,vertices,degree,angles);cb=coefficients(gb,vertices,degree,angles)
        chosen=None;attempts=[]
        for name in sorted(co,key=lambda n:sum(v<0 for v in co[n].values())):
            if all(v>=0 for v in co[name].values()):
                zero,bad=physical_zero_faces(co[name],vertices,degree)
                if not bad:chosen={'source':name,'c':'0','d':'0','zero_faces':zero,'bad_faces':bad,'method':'direct'};break
            point,failure=find_separator(co[name],ca,cb,bound)
            if point is not None:
                combined={k:co[name].get(k,F(0))+point[0]*ca.get(k,F(0))+point[1]*cb.get(k,F(0)) for k in set(co[name])|set(ca)|set(cb)}
                zero,bad=physical_zero_faces(combined,vertices,degree)
                row={'source':name,'c':str(point[0]),'d':str(point[1]),'zero_faces':zero,'bad_faces':bad,'method':'two_gradients'}
                if not bad:chosen=row;break
                attempts.append(row)
            else:attempts.append({'source':name,'failed_row':failure})
        out['rows'].append({'number':number,'simplex':simplex,'chosen':chosen,'attempts':attempts})
        out['elapsed_seconds']=time.monotonic()-started;out['passed']=sum(r['chosen'] is not None for r in out['rows'])
        (HERE/f'triangle_{index}_{sign}.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
        print(json.dumps({'event':'retry_cell','index':index,'sign':sign,'number':number,'chosen':chosen,'elapsed':out['elapsed_seconds']}),flush=True)
    return out

def main():
    signal.alarm(540);p=argparse.ArgumentParser();p.add_argument('--index',type=int,required=True);p.add_argument('--sign',type=int,choices=(-1,1),required=True);p.add_argument('--bound',type=F,default=F(10000));a=p.parse_args();run(a.index,a.sign,a.bound)
if __name__=='__main__':main()

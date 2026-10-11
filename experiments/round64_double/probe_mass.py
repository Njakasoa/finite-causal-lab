"""Search nonnegative combinations of G=0 and Ntheta>=0 for196 negative."""
from fractions import Fraction as F
from pathlib import Path
import json,signal,time
from .domain import domain
from .model import moments
from .hard_mass import numerator
from .strict_probe import faces
from experiments.round63_gradient.probe import separator
from experiments.round62_pure_cube.universal_polynomial import variable
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
HERE=Path(__file__).resolve().parent


def main():
    signal.alarm(540);start=time.monotonic();data=domain(196,-1)
    transform=[variable(i) if i!=4 else (1+variable(4))*F(1,2) for i in range(6)]
    polys=[P.substitute(transform).terms for P in (moments(196,-1)['G'],numerator())];degree=max(sum(k[:4]) for P in polys for k in P);contrast=max(k[4] for P in polys for k in P);rows=[]
    for simplex in data['simplices']:
        vv=[data['vertices'][i] for i in simplex];values=[]
        for P in polys:
            trans,scale=affine_integer(P,vv,degree);coeff,extra=bernstein(trans,degree,(contrast,0));values.append({k:F(v,scale*extra) for k,v in coeff.items()})
        result=separator(*values)
        if result['feasible']:
            low,high=result['lower'],result['upper'];high=min(high,F(0)) if high is not None else F(0)
            result['feasible']=low is None or low<=high
            if result['feasible']:
                c=(low+high)/2 if low is not None else high-1;result['c']=c
                combined={k:values[0].get(k,F(0))+c*values[1].get(k,F(0)) for k in values[0].keys()|values[1].keys()}
                zero,bad=faces(combined,vv,degree);result.update(zero_faces=zero,bad_zero_faces=bad)
        rows.append({'simplex':simplex,**result});print(simplex,result['feasible'],str(result.get('lower')),str(result.get('upper')),flush=True)
    out={'status':'EXACT_SEPARATOR_DIAGNOSTIC','degree':degree,'contrast_degree':contrast,'rows':rows,'elapsed_seconds':time.monotonic()-start}
    (HERE/'mass_separator.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
if __name__=='__main__':main()

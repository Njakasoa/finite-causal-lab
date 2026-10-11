"""Exact discovery of local constant gradient separators; no proof by default."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,time
from experiments.round62_pure_cube.universal_polynomial import moments
from experiments.round62_pure_cube.profile_domain import domain
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
HERE=Path(__file__).resolve().parent


def coefficients(poly,vertices,degree):
    transformed,scale=affine_integer(poly,vertices,degree)
    values,other=bernstein(transformed,degree,(2,3))
    return {key:F(v,scale*other) for key,v in values.items()}


def separator(left,right):
    lower=upper=None;zero_failures=[]
    for key in left.keys()|right.keys():
        a,b=left.get(key,F(0)),right.get(key,F(0))
        if b>0:lower=max(lower,-a/b) if lower is not None else -a/b
        elif b<0:upper=min(upper,-a/b) if upper is not None else -a/b
        elif a<0:zero_failures.append(key)
    if zero_failures:return {'feasible':False,'zero_failures':len(zero_failures),'lower':lower,'upper':upper}
    if lower is not None and upper is not None and lower>upper:return {'feasible':False,'lower':lower,'upper':upper}
    c=((lower+upper)/2 if lower is not None and upper is not None else
       (lower+1 if lower is not None else (upper-1 if upper is not None else F(0))))
    vals={key:left.get(key,F(0))+c*right.get(key,F(0)) for key in left.keys()|right.keys()}
    assert min(vals.values())>=0
    return {'feasible':True,'lower':lower,'upper':upper,'c':c,'positive':sum(v>0 for v in vals.values()),'zero':sum(v==0 for v in vals.values())}


def main():
    signal.alarm(540);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--sign',type=int,choices=(-1,1),required=True);args=parser.parse_args()
    data=domain(78,args.sign);mm=moments(78,args.sign);degree=max(sum(k[:4]) for key in ('Ga','Gb') for k in mm[key].terms);rows=[]
    for simplex in data['simplices']:
        vertices=[data['vertices'][i] for i in simplex]
        a=coefficients(mm['Ga'].terms,vertices,degree);b=coefficients(mm['Gb'].terms,vertices,degree)
        result=separator(a,b);rows.append({'simplex':simplex,**result})
    out={'status':'EXACT_LOCAL_SEPARATOR_DISCOVERY_ONLY','index':78,'sign':args.sign,'degree':degree,'vertices':data['vertices'],'simplices':len(rows),'separated':sum(r['feasible'] for r in rows),'rows':rows,'elapsed_seconds':time.monotonic()-start}
    (HERE/('initial_plus.json' if args.sign==1 else 'initial_minus.json')).write_text(json.dumps(out,indent=2,default=str)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ('vertices','rows')}));print(json.dumps(rows,default=str))
if __name__=='__main__':main()

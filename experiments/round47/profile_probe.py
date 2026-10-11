"""Exact audit of a deliberately chosen IG profile in the unexcluded low-plus simplex."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path[:0]=[str(ROOT/'experiments/round39_central'),str(ROOT/'experiments/round42')]
from stationarity import parameters,reduction,reconstruction_polynomials,full_candidate
from polynomial_roots import isolate,root_sign
from ig_profile_class import reconstruct

def encode(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,dict):return {str(k):encode(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [encode(v) for v in x]
    return x

def barycentric(vertices,point):
    a=[[F(1)]*5+[F(1)]]+[[v[k] for v in vertices]+[point[k]] for k in range(4)]
    for i in range(5):
        j=next(j for j in range(i,5) if a[j][i]);a[i],a[j]=a[j],a[i];v=a[i][i];a[i]=[x/v for x in a[i]]
        for j in range(5):
            if i!=j:
                v=a[j][i];a[j]=[x-v*y for x,y in zip(a[j],a[i])]
    return [r[-1] for r in a]

def probe(profile):
    l,r,a,b,s=profile;assert s==1;domain=next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['s']==s and d['triangle']=='low' and d['event']=='p10' and d['ordering']=='A<B');point=[F(a,l),F(b,r),F(1,l),F(1,r)];ids=domain['simplices'][1];vs=[tuple(map(F,domain['vertices'][j])) for j in ids];weights=barycentric(vs,point);assert min(weights)>=0
    assert all(sum(F(v)*x for v,x in zip(row,[F(1)]+point))>=0 for _,row in domain['inequalities'])
    arithmetic=reconstruct(*profile);assert arithmetic['status']=='REALIZED_FRACTION_CLASS'
    doc=reduction(parameters(*profile),'1000','A<B','low',6);assert not doc['soft']['kernel'] and min(doc['soft']['weights'])>=0;rec=reconstruction_polynomials(doc);roots=[]
    for box in isolate(doc['critical'],bits=36):
        checks={};mass_signs=[];residual=[]
        for name,poly in doc['checks'].items():checks[name],box=root_sign(poly,doc['critical'],box)
        for row in rec['masses']:
            assert row['xi_coefficient']==[0];sgn,box=root_sign(row['constant'],doc['critical'],box);mass_signs.append(dict(layer=row['layer'],kind=row['kind'],indices=row['indices'],sign=sgn))
        for poly in rec['residual_numerators']:sgn,box=root_sign(poly,doc['critical'],box);residual.append(sgn)
        strict={'D_positive','X_positive','U_positive','X_minus_U_positive','nu_minus_lambda'}
        admissible=all(v>0 if k in strict else v>=0 for k,v in checks.items()) and all(r['sign']>=0 for r in mass_signs) and not any(residual)
        roots.append(dict(box=box,checks=checks,mass_signs=mass_signs,residual_signs=residual,passes_necessary_checks=admissible))
    return dict(profile=profile,triangle='low',simplex=1,barycentric_weights=weights,IG_class=arithmetic,critical=doc['critical'],D=doc['D'],NX=doc['NX'],NU=doc['NU'],N=doc['N'],roots=roots,scope='One chosen realized parameter profile in simplex1. Exact roots and necessary signs only; a surviving root requires complete exposure and global certificate.')

def main():
    signal.alarm(550);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--profile',nargs=5,type=int,default=[37,43,9,31,1]);p.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'));args=p.parse_args();doc=probe(args.profile);doc['elapsed_seconds']=time.monotonic()-start;args.output.write_text(json.dumps(encode(doc),indent=2,sort_keys=True)+'\n');print(json.dumps(encode({k:v for k,v in doc.items() if k not in ('critical','D','NX','NU','N')}),sort_keys=True))
if __name__=='__main__':main()

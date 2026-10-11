"""Independent category-count reconstruction, radial identities and direct coefficients."""
from pathlib import Path
from fractions import Fraction as F
from copy import deepcopy
from math import comb
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round45_planar'))
from planar_model import build,plus,times,scaled,variable,constant
from check_high_minus import direct_coefficients,independent_faces
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from certificate_tools import digest,strip_positive_size,interval_lambda
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein

def sources():
    o=build(1,'low');nu=variable(5);lam=variable(4);one=constant(1)
    radial=plus(times(o['beta'],plus(o['psi'][1],times(nu,o['psi'][3]))),scaled(times(plus(o['b4'][1],times(nu,o['b4'][3])),o['gamma']),-1),o['Theta'])
    assert max(k[4] for k in radial)==1
    NZ={k:v for k,v in radial.items() if k[4]==0}
    NX={k[:4]+(0,k[5]):-v for k,v in radial.items() if k[4]==1}
    a=[one,one,{},nu,one];z=[{},scaled(nu,-1),one,{},{}]
    dot=lambda x,y:plus(*(times(i,j) for i,j in zip(x,y)))
    ma=[dot(row,a) for row in o['M']];mz=[dot(row,z) for row in o['M']]
    k00,k01,k11=dot(a,ma),dot(a,mz),dot(z,mz);d0,d1=dot(a,o['b']),dot(z,o['b'])
    D=plus(times(k00,k11),scaled(times(k01,k01),-1))
    assert NX==plus(times(k11,d0),scaled(times(k01,d1),-1))
    assert NZ==plus(times(k00,d1),scaled(times(k01,d0),-1))
    assert plus(times(k00,NX),times(k01,NZ))==times(D,d0)
    assert plus(times(k01,NX),times(k11,NZ))==times(D,d1)
    v=[plus(times(ai,NX),times(zi,NZ)) for ai,zi in zip(a,z)]
    Rw=plus(dot(o['M'][4],v),scaled(times(o['b'][4],D),-1))
    v0=plus(scaled(variable(0),6),scaled(variable(1),3),scaled(variable(2),-2),variable(3),constant(-3))
    H=scaled(plus(Rw,times(v0,o['tau'],NX)),-1)
    return {name:{k[:4]+(k[5],):v for k,v in poly.items()} for name,poly in [('NZ',NZ),('line11_obstruction',H)]}

def expected():
    d=next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['s']==1 and d['triangle']=='low' and d['event']=='p10' and d['ordering']=='A<B')
    ids=d['simplices'][0];vs=[tuple(map(F,d['vertices'][i])) for i in ids];records=[]
    for name,raw in sources().items():
        minimum=tuple(min(k[i] for k in raw) if i<4 else 0 for i in range(5));poly={tuple(k[i]-minimum[i] for i in range(5)):v for k,v in raw.items()};poly,factors=strip_positive_size(poly)
        n=max(sum(k[:4]) for k in poly);m=max(k[4] for k in poly);power,a=affine_integer(interval_lambda(poly,F(1,3),F(1)),vs,n)
        direct=direct_coefficients(power,n,m);coef,b=integer_to_bernstein(power,n,m)
        assert direct=={k:F(v,b) for k,v in coef.items()} and integer_from_bernstein(coef,n,m)==power
        assert all(v>0 for v in direct.values());faces=independent_faces(direct,n,vs);assert all(f['excluded_by_strict_size_or_ratio'] for f in faces)
        count=comb(n+4,4)*(m+1)
        records.append(dict(form=name,positive_monomial=list(minimum),positive_size_factors=factors,parameter_degree=n,lambda_degree=m,basis_count=count,positive_count=len(direct),negative_count=0,zero_count=count-len(direct),positive_scale=[a,b],power_digest=digest([(list(k),v) for k,v in sorted(power.items())]),coefficient_digest=digest([(list(k),v) for k,v in sorted(coef.items())]),negative_examples=[],interior_zero_faces=faces,lower_endpoint_zero_faces=[],strict_for_positive_sizes_and_strict_ratio=True))
    return dict(version=1,s=1,triangle='low',event='p10',ordering='A<B',simplex=0,vertex_indices=ids,domain_digest=digest(d),nu_interval=['1/3','1'],records=records,basis_count=sum(c['basis_count'] for c in records),scope='Only low-plus simplex0: NZ>0 and -Rw-(3mu1-3)tau NX>0 imply a negative hard line11 mass at full stationarity; no extra full phase excluded.')

def require(actual,wanted):
    if actual!=wanted:raise ValueError('independent reverse certificate mismatch')

def main():
    signal.alarm(550);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'reverse_verification.json');args=p.parse_args()
    actual=json.loads((HERE/'reverse_certificate.json').read_text());wanted=expected();require(actual,wanted);mutations=[]
    changes=[('wrong sign',lambda d:d.__setitem__('s',-1)),('wrong triangle',lambda d:d.__setitem__('triangle','high')),('unproved simplex',lambda d:d.__setitem__('simplex',1)),('wrong interval',lambda d:d.__setitem__('nu_interval',['0','1'])),('lost size factor',lambda d:d['records'][1].__setitem__('positive_size_factors',0)),('omitted polynomial',lambda d:d['records'].pop()),('changed coefficients',lambda d:d['records'][0].__setitem__('coefficient_digest','0'*64)),('false zero face',lambda d:d['records'][1].__setitem__('interior_zero_faces',[])),('changed degree',lambda d:d['records'][1].__setitem__('lambda_degree',3)),('changed vertices',lambda d:d['vertex_indices'].reverse())]
    for name,change in changes:
        altered=deepcopy(actual);change(altered)
        try:require(altered,wanted)
        except ValueError:mutations.append(name)
        else:raise AssertionError(name)
    report=dict(status='PASS',scope='Independent outer-product model45 versus pair model40; radial and adjugate identities, direct coefficient formula, inverse conversion and all parameter faces.',coefficients=wanted['basis_count'],positive_coefficients=sum(r['positive_count'] for r in wanted['records']),zero_coefficients=sum(r['zero_count'] for r in wanted['records']),mutations_rejected=mutations,simplexes=1,newly_excluded_full_cases=0,certificate_digest=digest(actual),elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n');print(json.dumps(report,indent=2,sort_keys=True))
if __name__=='__main__':main()

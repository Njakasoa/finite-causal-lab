"""Independent model39, direct Bernstein coefficients and all zero faces for H."""
from copy import deepcopy
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from math import comb
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round39_central'));sys.path.insert(0,str(ROOT/'experiments/round40'))
from symbolic_reduction import cleared,inverse_reduction
from polynomial_exact import plus,times,scaled,diff,variable,constant
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein
from check_extreme_gap import direct_bernstein
from extreme_gap_cut import interval_substitute

def digest(value):return sha256(json.dumps(value,default=str,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def faces(coeff,n,vertices,endpoint=False):
    supports=[]
    for k,v in coeff.items():
        assert v>0
        if endpoint and k[4]:continue
        exponents=(n-sum(k[:4]),)+k[:4]
        supports.append({i for i,e in enumerate(exponents) if e})
    zero=[]
    for size in range(1,6):
        for ids in combinations(range(5),size):
            if any(t<=set(ids) for t in supports):continue
            excluded=[]
            for name,f in [('p',lambda v:v[2]),('q',lambda v:v[3]),('2p-q',lambda v:2*v[2]-v[3]),('2q-p',lambda v:2*v[3]-v[2])]:
                if all(f(vertices[i])==0 for i in ids):excluded.append(name)
            assert excluded,'unexcluded physical zero face'
            zero.append(dict(vertices=list(ids),excluded_by_strict_size_or_ratio=excluded))
    maximal=[z for z in zero if not any(set(z['vertices'])<set(w['vertices']) for w in zero)]
    return sorted(maximal,key=lambda z:sum(1<<i for i in z['vertices']))

def endpoint(poly,value):
    out={}
    for k,v in poly.items():
        j=k[:4]+(0,);out[j]=out.get(j,F(0))+v*value**k[4]
    return {k:v for k,v in out.items() if v}

def identities(d,s):
    K=d['K'];ds=plus(*d['d']);S=plus(K[0][0],scaled(K[0][1],2),K[1][1]);G=plus(d['NU'],scaled(d['NX'],-1));L=plus(scaled(times(diff(ds),S),2),scaled(times(ds,diff(S)),-1));DS=times(d['D'],S)
    assert times(d['N'],S)==plus(times(d['D'],ds,ds),times(G,G))
    assert times(d['critical'],S,S)==plus(times(d['D'],d['D'],ds,L),scaled(times(G,diff(G),DS),2),scaled(times(G,G,diff(DS)),-1))
    al,ro,p,q=[variable(i) for i in range(4)];one=constant(1);f=plus(al,scaled(p,F(-s,3)));g=plus(ro,scaled(q,F(s,3)))
    fm=plus(one,scaled(f,-1));gm=plus(one,scaled(g,-1))
    ds1=plus(scaled(times(q,f,fm),9),scaled(times(p,g,gm),9))
    ds0=plus(scaled(times(q,plus(scaled(al,3),scaled(p,-s)),fm),3),scaled(times(p,plus(ro,scaled(q,s)),gm),3),scaled(times(p,q),-2*s))
    assert endpoint(ds,F(0))==ds0 and endpoint(ds,F(1))==ds1
    assert max(k[4] for k in ds)==1
    if s==1:
        lhs=plus(times(plus(scaled(al,3),scaled(p,-1)),fm),scaled(p,F(-2,3)))
        rhs=scaled(plus(times(plus(scaled(al,9),scaled(p,-5)),plus(one,scaled(al,-1))),times(plus(al,scaled(p,-1)),p)),F(1,3))
        assert lhs==rhs
    return plus(L,G)

def expected_certificate():
    rows=[];ids=0
    domains=json.loads((ROOT/'experiments/round41/lower_domains.json').read_text())['domains']
    for dom in domains:
        model=inverse_reduction(cleared('1000','A<B','low',dom['phase'],dom['s']));H=identities(model,dom['s']);ids+=5+(dom['s']==1)
        poly=interval_substitute(H,F(1,2),F(1));n=7;m=3
        assert max(sum(k[:4]) for k in H)==n and max(k[4] for k in H)==m
        for i,indices in enumerate(dom['simplices']):
            vertices=[tuple(map(F,dom['vertices'][j])) for j in indices];power,a=affine_integer(poly,vertices,n)
            coeff=direct_bernstein(power,n,m);prod,b=integer_to_bernstein(power,n,m)
            assert coeff=={k:F(v,b) for k,v in prod.items()} and integer_from_bernstein(prod,n,m)==power
            assert all(v>0 for v in coeff.values())
            cd=sha256(''.join(str(k)+':'+str(v/a)+'\n' for k,v in sorted(coeff.items())).encode()).hexdigest()
            rows.append(dict(s=dom['s'],event=dom['event'],simplex=i,vertex_indices=indices,domain_digest=digest(dom),H_digest=digest([(list(k),str(v)) for k,v in sorted(H.items())]),degree=[n,m],basis_count=comb(n+4,4)*(m+1),positive_count=len(coeff),coefficient_sha256=cd,interior_zero_faces=faces(coeff,n,vertices),lower_endpoint_zero_faces=faces(coeff,n,vertices,True)))
    return dict(version=1,status='EXACT_H_POSITIVE_CERTIFICATE',H='L+G',L='2dsprime S-ds Sprime',G='NU-NX',normalization='Mhat=9pq(p+q)M,bhat=3pq b',lambda_interval=['1/2','1'],upper_endpoint_included=False,removed_size_factors=0,charts=rows,coefficients=sum(r['basis_count'] for r in rows)),ids

def validate(candidate,expected):
    if candidate!=expected:raise ValueError('independent complete certificate comparison')

def mutations(doc,expected):
    cases=[]
    def changed(name,f):
        row=deepcopy(doc);f(row);cases.append((name,row))
    changed('critical multiplier sign',lambda d:d.__setitem__('H','L-G'))
    changed('gap orientation',lambda d:d.__setitem__('G','NX-NU'))
    changed('normalization',lambda d:d.__setitem__('normalization','unscaled'))
    changed('lower endpoint',lambda d:d.__setitem__('lambda_interval',['0','1']))
    changed('upper endpoint claimed',lambda d:d.__setitem__('upper_endpoint_included',True))
    changed('positive factor',lambda d:d.__setitem__('removed_size_factors',1))
    changed('missing simplex',lambda d:d['charts'].pop())
    changed('duplicate simplex',lambda d:d['charts'].append(deepcopy(d['charts'][0])))
    changed('coefficient',lambda d:d['charts'][0].__setitem__('coefficient_sha256','0'*64))
    changed('polynomial',lambda d:d['charts'][0].__setitem__('H_digest','0'*64))
    changed('domain',lambda d:d['charts'][0].__setitem__('domain_digest','0'*64))
    changed('degree',lambda d:d['charts'][0].__setitem__('degree',[6,3]))
    changed('event',lambda d:d['charts'][0].__setitem__('event','p01'))
    changed('strictness omitted face',lambda d:d['charts'][0]['interior_zero_faces'].append(dict(vertices=[0,1,2,3,4],excluded_by_strict_size_or_ratio=[])))
    for name,candidate in cases:
        try:validate(candidate,expected)
        except ValueError:pass
        else:raise AssertionError('accepted mutation '+name)
    return [name for name,_ in cases]

def main():
    signal.alarm(550);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=Path(__file__).with_name('gap_zero_verification.json'));args=p.parse_args()
    expected,count=expected_certificate();source=json.loads(Path(__file__).with_name('gap_zero_certificate.json').read_text());validate(source,expected);rejected=mutations(source,expected)
    result=dict(status='PASS',scope='H=L+G>0 on[1/2,1), four necessary domains; energy and ds identities; no upper endpoint assertion',charts=len(expected['charts']),coefficients=expected['coefficients'],positive_coefficients=sum(r['positive_count'] for r in expected['charts']),polynomial_and_degree_identities=count,mutations_rejected=len(rejected),mutation_names=rejected,model='frozen39 outer products, direct combinatorial Bernstein and all31faces; constructor40 pair differences',certificate_sha256=sha256(Path(__file__).with_name('gap_zero_certificate.json').read_bytes()).hexdigest(),elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()

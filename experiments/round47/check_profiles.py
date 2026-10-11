"""Replay four exact profile diagnostics and the symbolic arithmetic family."""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import argparse,json,signal,sys,time
from profile_probe import probe,encode,ROOT
from stationarity import add,mul

def family():
    domains=json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains']
    d=next(x for x in domains if x['event']=='p10' and x['ordering']=='A<B' and x['s']==1 and x['triangle']=='low')
    weights=[[-2,7],[0,15],[28,14],[18,18],[-42,-45,9]]
    l=[1,3];r=[2,3];a=[-3,1];b=[3,2];L=mul(l,r)
    assert add(*weights)==L
    vertices=[list(map(F,d['vertices'][j])) for j in d['simplices'][1]]
    for k,target in enumerate([mul(a,r),mul(b,l),r,l]):
        actual=add(*[[v[k]*x for x in w] for v,w in zip(vertices,weights)])
        assert actual==target
    Q=[F(12),F(45,2)];A=add(mul([0,3],Q),[-x for x in r])
    assert add([2*x for x in A],[-3*x for x in a],[1])==[3*x for x in mul(l,[2,15])]
    assert add(A,[-3*x for x in b],[-1])==[F(3,2)*x for x in mul(r,[-4,15])]
    # n=10+k makes positivity elementary coefficientwise; no bounded inference.
    shifted=[sum(F(c)*comb(j,i)*10**(j-i) for j,c in enumerate(w) if j>=i) for w in weights for i in range(len(w))]
    assert min(shifted)>0
    return dict(polynomial_identities=7,domain='even integers n>=10',calendar='(45n+24)/2',scope='Realized IG parameter family only; critical polynomials tested at three n values.')

def main():
    signal.alarm(60);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=Path(__file__).with_name('profiles_verification.json'));args=p.parse_args()
    rows=[]
    for name in ('profile_probe.json','profile_n10.json','profile_n100.json','profile_n1000.json'):
        saved=json.loads(Path(__file__).with_name(name).read_text());actual=encode(probe(saved['profile']))
        assert actual=={k:v for k,v in saved.items() if k!='elapsed_seconds'}
        assert actual['roots']==[]
        rows.append(dict(file=name,profile=actual['profile'],critical_roots_in_open_unit_interval=0))
    result=dict(status='PASS',profiles=rows,family=family(),elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()

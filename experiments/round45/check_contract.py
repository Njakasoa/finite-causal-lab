"""Independent margins, signed complement, price identity and coverage audit45."""
from pathlib import Path
from fractions import Fraction as F
from copy import deepcopy
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(ROOT/'experiments/round42'),str(ROOT/'experiments/round39_central')]
from phase_tables import supports,RHS
# Local definitions deliberately avoid importing this file by its own name.
def column(cell):
    kind,idx=cell
    if kind=='cube':I,J,K=idx;return [1,0,J,K,0,I]
    n,L=idx;return [0,1,0,0,L,n]
def comp(cells):return {(kind,tuple(1-x for x in idx) if kind=='cube' else (2-idx[0],1-idx[1])) for kind,idx in cells}
def add(*ps):
    out={}
    for p in ps:
        for k,v in p.items():out[k]=out.get(k,F(0))+v
    return {k:v for k,v in out.items() if v}
def neg(p):return {k:-v for k,v in p.items()}
def mul(p,q):
    out={}
    for k,v in p.items():
        for j,w in q.items():
            key=tuple(a+b for a,b in zip(k,j));out[key]=out.get(key,F(0))+v*w
    return {k:v for k,v in out.items() if v}
def validate_coverage(candidate):
    old=json.loads((ROOT/'experiments/round43/coverage_after.json').read_text())
    expected={('1000','A<B','high',6,-1),('1000','A<B','high',7,-1),('1110','A<B','low',5,1),('1110','A<B','low',6,1)}
    actual=set();assert len(candidate['records'])==len(old['records'])==240
    for before,after in zip(old['records'],candidate['records']):
        key=tuple(after[k] for k in ('motif','ordering','triangle','phase','s'))
        assert all(before[k]==after[k] for k in ('motif','ordering','triangle','phase','s'))
        if before['status']!=after['status']:
            assert before['status']=='unresolved' and after['status']=='excluded_by_MP45'
            actual.add(key)
        else:assert before==after
    assert actual==expected
    assert sum(r['status']=='unresolved' for r in candidate['records'])==36
    for motif,ordering,triangle,phase,s in expected:
        source=supports(motif,ordering,triangle,phase)[1]
        target=supports('1000','A<B','high',6)[1]
        assert set(source)<=(set(target) if motif=='1000' else comp(target))

def main():
    signal.alarm(50);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=Path(__file__).with_name('contract_verification.json'));args=parser.parse_args()
    target=[('cube',(1,1,0)),('cube',(1,0,1)),('cube',(0,1,1)),('line',(1,0)),('line',(2,0)),('line',(0,1))]
    rows=[[2,0,0,0,-2],[2,-2,0,0,0],[-2,2,0,0,2],[6,-2,-4,-2,-2],[-5,2,4,1,2],[0,0,0,1,0]]
    assert supports('1000','A<B','high',6)[1]==target
    assert all([sum(column(target[j])[i]*rows[j][k] for j in range(6)) for k in range(5)]==RHS[i] for i in range(6))
    reflected=supports('1110','A<B','low',6)[1]
    assert comp(target)==set(reflected) and comp(reflected)==set(target)
    assert [p for p in range(-1,14) if set(supports('1000','A<B','high',p)[1])<=set(target)]==[5,6,7]
    assert [p for p in range(-1,14) if set(supports('1110','A<B','low',p)[1])<=set(reflected)]==[5,6,7]
    one={(0,0):F(1)};lam={(1,0):F(1)};nu={(0,1):F(1)}
    p10=add(mul(lam,add(one,neg(mul(lam,nu)))),mul(lam,lam))
    yc=mul(add(one,neg(lam)),add(one,neg(nu)))
    p01c=add(mul(lam,yc),mul(lam,nu))
    assert add(lam,lam,neg(p10))==p01c
    coverage=json.loads(Path(__file__).with_name('coverage_after.json').read_text());validate_coverage(coverage)
    rejected=[]
    for name,mutation in [('wrong sign',lambda r:r.__setitem__('s',1)),('wrong triangle',lambda r:r.__setitem__('triangle','low')),('wrong order',lambda r:r.__setitem__('ordering','A>B')),('extra exclusion',lambda r:r.__setitem__('status','unresolved'))]:
        candidate=deepcopy(coverage);row=next(r for r in candidate['records'] if r['status']=='excluded_by_MP45' and r['motif']=='1000');mutation(row)
        try:validate_coverage(candidate)
        except AssertionError:rejected.append(name)
        else:raise AssertionError('mutation accepted')
    result=dict(status='PASS',margin_identities=6,complement_involution=True,price_identity='2lambda-p10(1000)=p01(1110)',direct_sign=-1,complement_sign=1,direct_triangle='high',complement_triangle='low',order='A<B',newly_excluded=4,remaining=36,mutations_rejected=rejected,scope='Contained supports including zero masses; extra active collision columns not covered.',elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()

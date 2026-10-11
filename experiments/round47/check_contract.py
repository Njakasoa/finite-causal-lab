"""Independent support and signed-complement coverage for ML47 plus MR46."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from copy import deepcopy
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from phase_tables import supports,RHS
KEYS=('motif','ordering','triangle','phase','s')
EXPECTED={('1000','A<B','low',6,1),('1110','A<B','high',6,-1)}
def complement(cells):return {(kind,tuple(1-x for x in ix) if kind=='cube' else (2-ix[0],1-ix[1])) for kind,ix in cells}
def column(cell):
    kind,ix=cell
    if kind=='cube':i,j,k=ix;return [1,0,j,k,0,i]
    n,l=ix;return [0,1,0,0,l,n]
def coverage():
    old=json.loads((ROOT/'experiments/round45/coverage_after.json').read_text());out=deepcopy(old);changed=[]
    for row in out['records']:
        if tuple(row[k] for k in KEYS) in EXPECTED:
            assert row['status']=='unresolved';row['status']='excluded_by_ML47';changed.append({k:row[k] for k in KEYS})
    out.update(newly_excluded=changed,status_counts=dict(sorted(Counter(r['status'] for r in out['records']).items())),unresolved_1000=sum(r['status']=='unresolved' and r['motif']=='1000' for r in out['records']),scope='240 signed off-collision cases; ML47 plus MR46 close low-plus p10/A<B and its high-minus p01 complement. Only contained supports; complete active collisions separate.')
    return out

def validate(candidate):
    assert candidate==coverage()
    assert candidate['status_counts']['unresolved']==34 and candidate['unresolved_1000']==17
    target=set(supports('1000','A<B','low',6)[1]);reflected=complement(target)
    actual=set()
    old=json.loads((ROOT/'experiments/round45/coverage_after.json').read_text())
    for before,after in zip(old['records'],candidate['records']):
        assert all(before[k]==after[k] for k in KEYS)
        if before!=after:
            key=tuple(after[k] for k in KEYS);actual.add(key)
            assert before['status']=='unresolved' and after['status']=='excluded_by_ML47'
            assert set(supports(after['motif'],after['ordering'],after['triangle'],after['phase'])[1]) <= (target if after['motif']=='1000' else reflected)
    assert actual==EXPECTED

def main():
    signal.alarm(60);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'contract_verification.json');p.add_argument('--write-coverage',action='store_true');args=p.parse_args()
    target=[('cube',(1,0,0)),('cube',(1,1,0)),('cube',(1,0,1)),('line',(1,0)),('line',(2,0)),('line',(0,1))]
    rows=[[2,-2,0,0,-2],[0,2,0,0,0],[0,0,0,0,2],[4,0,-4,-2,0],[-3,0,4,1,0],[0,0,0,1,0]]
    assert supports('1000','A<B','low',6)[1]==target
    for i in range(6):assert [sum(column(target[j])[i]*rows[j][k] for j in range(6)) for k in range(5)]==RHS[i]
    assert complement(target)==set(supports('1110','A<B','high',6)[1])
    assert complement(complement(target))==set(target)
    domain=next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['s']==1 and d['triangle']=='low' and d['ordering']=='A<B' and d['event']=='p10')
    assert domain['simplices']==[[0,1,2,3,4],[0,1,2,4,5]]
    # The barycentric coordinate of V2 equals7(1-alpha-rho-q) on simplex1.
    for j in domain['simplices'][1]:
        al,ro,pp,qq=map(F,domain['vertices'][j]);assert 7*(1-al-ro-qq)==int(j==2)
    doc=coverage()
    if args.write_coverage:(HERE/'coverage_after.json').write_text(json.dumps(doc,indent=2,sort_keys=True)+'\n')
    else:assert json.loads((HERE/'coverage_after.json').read_text())==doc
    validate(doc);mutations=[]
    for name,change in [('wrong sign',lambda r:r.__setitem__('s',-1)),('wrong triangle',lambda r:r.__setitem__('triangle','high')),('wrong order',lambda r:r.__setitem__('ordering','A>B')),('lost exclusion',lambda r:r.__setitem__('status','unresolved'))]:
        bad=deepcopy(doc);row=next(r for r in bad['records'] if r['status']=='excluded_by_ML47' and r['motif']=='1000');change(row)
        try:validate(bad)
        except AssertionError:mutations.append(name)
        else:raise AssertionError(name)
    report=dict(status='PASS',margin_identities=6,corrector_coordinate_identities=5,complement_involution=True,newly_excluded=2,remaining=34,remaining_after_complement=17,parameter_simplexes_remaining=20,mutations_rejected=mutations,scope='Coverage audit assumes ML47 certificate and previously verified MR46; does not itself prove the critical inequality.',elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n');print(json.dumps(report,sort_keys=True))
if __name__=='__main__':main()

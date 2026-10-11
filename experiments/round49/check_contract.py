"""Exact support containment and coverage of the final fourteen open signed cases."""
from pathlib import Path
from collections import Counter
from copy import deepcopy
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from phase_tables import supports
KEYS=('motif','ordering','triangle','phase','s')
def complement(cells):return {(kind,tuple(1-x for x in ix) if kind=='cube' else (2-ix[0],1-ix[1])) for kind,ix in cells}
TARGETS=[('ML49','low',6,(-1,)),('P01L49','low',8,(-1,)),('P01H49','high',8,(-1,1)),('EX49','high',12,(-1,1))]
def coverage():
 old=json.loads((ROOT/'experiments/round48/coverage_after.json').read_text());out=deepcopy(old);changed=[]
 for row in out['records']:
  if row['status']!='unresolved':continue
  actual=set(supports(row['motif'],row['ordering'],row['triangle'],row['phase'])[1])
  for theorem,triangle,phase,signs in TARGETS:
   tri=triangle if row['motif']=='1000' else ('high' if triangle=='low' else 'low')
   ss=signs if row['motif']=='1000' else tuple(-s for s in signs)
   if row['triangle']!=tri or row['s'] not in ss:continue
   if theorem!='EX49' and row['ordering']!='A<B':continue
   target=set(supports('1000','A<B',triangle,phase)[1]);target=target if row['motif']=='1000' else complement(target)
   if actual<=target:
    row['status']='excluded_by_'+theorem;changed.append({k:row[k] for k in KEYS}|dict(theorem=theorem));break
 out.update(newly_excluded=changed,status_counts=dict(sorted(Counter(r['status'] for r in out['records']).items())),unresolved_1000=sum(r['status']=='unresolved' and r['motif']=='1000' for r in out['records']),scope='All240 signed off-collision catalogue cases covered by accumulated regional obstructions. New ML49,P01L49,P01H49,EX49 and contained/complemented supports; full active collisions and absent populations require separate analysis.')
 return out
def validate(doc):
 assert doc==coverage();assert len(doc['records'])==240 and doc['unresolved_1000']==0 and doc['status_counts'].get('unresolved',0)==0
 assert len(doc['newly_excluded'])==14
 counts=Counter(r['theorem'] for r in doc['newly_excluded']);assert counts==dict(ML49=4,P01L49=2,P01H49=4,EX49=4),counts
 old=json.loads((ROOT/'experiments/round48/coverage_after.json').read_text())
 for a,b in zip(old['records'],doc['records']):
  assert all(a[k]==b[k] for k in KEYS)
  if a!=b:assert a['status']=='unresolved' and b['status'].startswith('excluded_by_')
def main():
 signal.alarm(60);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'contract_verification.json');p.add_argument('--write-coverage',action='store_true');args=p.parse_args()
 # Complete thirty-chart p10 low-minus union, not just a count of certificates.
 old=json.loads((ROOT/'experiments/round46/parameter_coverage.json').read_text())
 cert=json.loads((ROOT/'experiments/round49_critical/certificate.json').read_text())
 regional=[r['simplex'] for r in old['records'] if r['s']==-1 and r['triangle']=='low' and r['status']=='MS46']
 assert sorted(regional+cert['simplex_indices'])==list(range(30))
 for s,tri,event,phase,cells in [(-1,'low','p01',8,[('cube',(1,0,0)),('cube',(1,1,0)),('cube',(1,0,1)),('line',(2,0)),('line',(0,1)),('line',(1,1))]),(1,'high','p01',8,[('cube',(1,1,0)),('cube',(1,0,1)),('cube',(0,1,1)),('line',(2,0)),('line',(0,1)),('line',(1,1))]),(1,'high','twoA',12,[('cube',(1,1,0)),('cube',(1,0,1)),('cube',(0,1,1)),('cube',(1,1,1)),('line',(2,0)),('line',(2,1))])]:
  assert set(supports('1000','A<B',tri,phase)[1])==set(cells)
  assert complement(complement(cells))==set(cells)
 doc=coverage();validate(doc)
 if args.write_coverage:(HERE/'coverage_after.json').write_text(json.dumps(doc,indent=2,sort_keys=True)+'\n')
 else:assert json.loads((HERE/'coverage_after.json').read_text())==doc
 rejected=[]
 for name,change in [('wrong sign',lambda r:r.__setitem__('s',1)),('wrong triangle',lambda r:r.__setitem__('triangle','high')),('wrong order',lambda r:r.__setitem__('ordering','A>B')),('lost exclusion',lambda r:r.__setitem__('status','unresolved'))]:
  bad=deepcopy(doc);row=next(r for r in bad['records'] if r['status']=='excluded_by_ML49' and r['motif']=='1000');change(row)
  try:validate(bad)
  except AssertionError:rejected.append(name)
  else:raise AssertionError(name)
 result=dict(status='PASS',newly_excluded=14,new_by_theorem=dict(Counter(r['theorem'] for r in doc['newly_excluded'])),remaining=0,remaining_after_complement=0,mutations_rejected=rejected,scope='Exact catalogue coverage conditional on the four independently verified regional theorems,MS46 and prior exclusions; not a proof covering full active collisions.',elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()

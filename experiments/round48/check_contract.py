"""Exact support coverage of MH48 and P1148 on the frozen 240-case catalogue."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from copy import deepcopy
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from phase_tables import supports,RHS
KEYS=('motif','ordering','triangle','phase','s')
def complement(cells):return {(kind,tuple(1-x for x in ix) if kind=='cube' else (2-ix[0],1-ix[1])) for kind,ix in cells}
def column(cell):
 kind,ix=cell
 if kind=='cube':i,j,k=ix;return [1,0,j,k,0,i]
 n,l=ix;return [0,1,0,0,l,n]
def expected_keys():
 mh={('1000','A<B','high',i,1) for i in (6,7)}|{('1110','A<B','low',i,-1) for i in (5,6)}
 p11={(motif,order,tri,i,s) for motif,tri,ids,rev in [('1000','high',(9,10,11),10),('1110','low',(1,2,3),2)] for order,phases in [('A<B',ids),('A>B',(rev,))] for i in phases for s in (-1,1)}
 return {'excluded_by_MH48':mh,'excluded_by_P1148':p11}
def coverage():
 old=json.loads((ROOT/'experiments/round47/coverage_after.json').read_text());out=deepcopy(old);changed=[]
 for row in out['records']:
  if row['status']!='unresolved':continue
  actual=set(supports(row['motif'],row['ordering'],row['triangle'],row['phase'])[1])
  for name,phase,signs in [('MH48',6,(1,)),('P1148',10,(-1,1))]:
   if row['triangle']!=('high' if row['motif']=='1000' else 'low'):continue
   if row['s'] not in (signs if row['motif']=='1000' else tuple(-s for s in signs)):continue
   if name=='MH48' and row['ordering']!='A<B':continue
   target=set(supports('1000','A<B','high',phase)[1]);target=target if row['motif']=='1000' else complement(target)
   if actual<=target:
    row['status']='excluded_by_'+name;changed.append({k:row[k] for k in KEYS}|dict(theorem=name));break
 out.update(newly_excluded=changed,status_counts=dict(sorted(Counter(r['status'] for r in out['records']).items())),unresolved_1000=sum(r['status']=='unresolved' and r['motif']=='1000' for r in out['records']),scope='240 signed off-collision cases. MH48 plus MS46 close high-plus p10/A<B; P1148 closes high p11 in both orders and signs. Complements and contained supports included; full active collisions remain separate.')
 return out
def validate(doc):
 assert doc==coverage()
 assert doc['status_counts']['unresolved']==14 and doc['unresolved_1000']==7
 for status,expected in expected_keys().items():assert {tuple(r[k] for k in KEYS) for r in doc['records'] if r['status']==status}==expected
 assert len(doc['newly_excluded'])==20
 old=json.loads((ROOT/'experiments/round47/coverage_after.json').read_text())
 for a,b in zip(old['records'],doc['records']):
  assert all(a[k]==b[k] for k in KEYS)
  if a!=b:assert a['status']=='unresolved' and b['status'] in expected_keys()
def main():
 signal.alarm(60);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'contract_verification.json');p.add_argument('--write-coverage',action='store_true');args=p.parse_args()
 cells=[('cube',(1,1,0)),('cube',(1,0,1)),('cube',(0,1,1)),('line',(2,0)),('line',(1,1)),('line',(2,1))]
 rows=[[2,0,0,0,-2],[2,-2,0,0,0],[-2,2,0,0,2],[1,0,0,-1,0],[6,-2,-4,0,-2],[-6,2,4,1,2]]
 for ordering in ('A<B','A>B'):
  assert supports('1000',ordering,'high',10)[1]==cells
  assert complement(cells)==set(supports('1110',ordering,'low',2)[1])
 for i in range(6):assert [sum(column(cells[j])[i]*rows[j][k] for j in range(6)) for k in range(5)]==RHS[i]
 assert complement(complement(cells))==set(cells)
 # All 18 high-plus charts are covered, without converting charts into phases.
 coverage46=json.loads((ROOT/'experiments/round46/parameter_coverage.json').read_text())
 cert=json.loads((ROOT/'experiments/round48_critical/certificate.json').read_text())
 assert cert['simplex_indices']==list(range(7))
 regional=[r for r in coverage46['records'] if r['s']==1 and r['triangle']=='high']
 assert [r['simplex'] for r in regional if r['status']=='MS46']==list(range(7,18))
 assert sorted(cert['simplex_indices']+[r['simplex'] for r in regional if r['status']=='MS46'])==list(range(18))
 doc=coverage()
 if args.write_coverage:(HERE/'coverage_after.json').write_text(json.dumps(doc,indent=2,sort_keys=True)+'\n')
 else:assert json.loads((HERE/'coverage_after.json').read_text())==doc
 validate(doc);rejected=[]
 for name,change in [('wrong sign',lambda r:r.__setitem__('s',-1)),('wrong triangle',lambda r:r.__setitem__('triangle','low')),('wrong order',lambda r:r.__setitem__('ordering','A>B')),('lost exclusion',lambda r:r.__setitem__('status','unresolved'))]:
  bad=deepcopy(doc);row=next(r for r in bad['records'] if r['status']=='excluded_by_MH48' and r['motif']=='1000');change(row)
  try:validate(bad)
  except AssertionError:rejected.append(name)
  else:raise AssertionError(name)
 result=dict(status='PASS',margin_identities=6,complement_involution=True,newly_excluded=20,new_MH48=4,new_P1148=16,remaining=14,remaining_after_complement=7,mutations_rejected=rejected,scope='Support and signed-case coverage assuming independently verified MH48, MS46 and P1148; no full active collision exclusion.',elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()

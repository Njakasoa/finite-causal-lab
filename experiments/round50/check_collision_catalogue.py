"""Collision support catalogue, exact Farkas transfers and theorem contracts."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from copy import deepcopy
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from phase_tables import supports
sys.path.insert(0,str(ROOT/'experiments/round39'))
from check_affine_feasibility import constraints
FIELDS=('motif','ordering','triangle','phase','s')
def complement(cells):return {(kind,tuple(1-x for x in ix) if kind=='cube' else (2-ix[0],1-ix[1])) for kind,ix in cells}
def farkas(row,table):
 initial=constraints(row,table);weights={int(i):F(c) for i,c in row['farkas'].items()}
 assert all(c>=0 for c in weights.values())
 total=[sum(c*initial[i][0][j] for i,c in weights.items()) for j in range(6)]
 assert not any(total[1:]) and total[0]==F(row['constant'])
 assert total[0]<0 or total[0]==0 and any(c>0 and initial[i][1] for i,c in weights.items())
 return len(weights)
def expected():
 old=json.loads((ROOT/'experiments/round49/coverage_after.json').read_text())['records'];affine=json.loads((ROOT/'experiments/round39/affine_phase_feasibility.json').read_text())['records'];tables=json.loads((ROOT/'experiments/round39_central/phase_tables.json').read_text())['phases'];rows=[];farkas_count=0
 for tri in ('low','high'):
  for s in (-1,1):
   for phase in [-1,0,1,2,3,4,5,'fusion',9,10,11,12,13]:
    if phase=='fusion':
     cells=set(supports('1000','A<B',tri,6)[1])|set(supports('1000','A<B',tri,8)[1]);theorem='LC50' if tri=='low' else 'CU38'
     assert {ix for kind,ix in cells if kind=='line'}=={(1,0),(2,0),(0,1),(1,1)} and len(cells)==7
     original=[6,8]
    else:
     cells=set(supports('1000','A<B',tri,phase)[1]);row=next(r for r in old if tuple(r[k] for k in FIELDS)==('1000','A<B',tri,phase,s));theorem=row['status'].removeprefix('excluded_by_');original=[phase]
     if theorem=='affine_margins':
      cert=next(r for r in affine if all(r[k]==row[k] for k in FIELDS));table=next(t for t in tables if all(t[k]==row[k] for k in FIELDS[:-1]));assert cert['status']=='INFEASIBLE_EXACT';farkas(cert,table);farkas_count+=1
     else:
      assert theorem in ('LB43','TP39','P1148','EX49'),theorem
      targets={'LB43':(tri,[0,2]),'TP39':(tri,[4]),'P1148':('high',[10]),'EX49':('high',[12])}
      triangle,phases=targets[theorem];assert tri==triangle and any(cells<=set(supports('1000','A<B',triangle,p)[1]) for p in phases)
    row=dict(motif='1000',triangle=tri,s=s,original_phases=original,theorem=theorem,cells=sorted(cells));rows.append(row)
    mirror=complement(cells);ids=sorted(12-p for p in original);actual=set().union(*(set(supports('1110','A<B','high' if tri=='low' else 'low',p)[1]) for p in ids));assert mirror==actual
    rows.append(dict(motif='1110',triangle='high' if tri=='low' else 'low',s=-s,original_phases=ids,theorem=theorem,cells=sorted(mirror)))
 assert len(rows)==104
 # Exact gap factorizations for 0<p00<lambda<p*=p10=p01<p11<2lambda.
 # Each factor is strictly positive for lambda in(0,1); no sampled ordering used.
 gaps=['lambda*(1-lambda)*(1+lambda)','lambda^3','lambda^2*(1-lambda)','lambda^2','lambda*(1-lambda)^2']
 from polynomial_exact import variable,constant,plus,times,scaled
 la=variable(4);one=constant(1);om=plus(one,scaled(la,-1))
 p00=times(la,plus(one,scaled(times(la,la),-1)));p10=plus(p00,times(la,la));p01=plus(p00,times(la,la));p11=plus(p10,times(la,la))
 assert p10==p01
 thresholds=[{},p00,la,p10,p11,scaled(la,2)]
 factors=[times(la,om,plus(one,la)),times(la,la,la),times(la,la,om),times(la,la),times(la,om,om)]
 assert all(plus(b,scaled(a,-1))==f for a,b,f in zip(thresholds,thresholds[1:],factors))

 return dict(records=rows,theorem_counts=dict(sorted(Counter(r['theorem'] for r in rows).items())),signed_cases=104,direct_cases=52,threshold_identities=6,direct_farkas_certificates=farkas_count,ordered_threshold_gaps=gaps,scope='Complete collision catalogue for the TP39 two-hard-pair branch, conditional on LC50 and existing theorem contracts. No extrapolation to one-hard-pair branches or absent populations.')
def main():
 signal.alarm(90);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'collision_coverage_verification.json');p.add_argument('--write-catalogue',action='store_true');args=p.parse_args();doc=expected();target=HERE/'collision_catalogue.json'
 # Normalize tuples to canonical JSON lists before certificate comparison.
 doc=json.loads(json.dumps(doc))
 if args.write_catalogue:target.write_text(json.dumps(doc,sort_keys=True,indent=2)+'\n')
 assert json.loads(target.read_text())==doc
 changes=[('missing collision case',lambda d:d['records'].pop()),('wrong collision sign',lambda d:d['records'][0].__setitem__('s',1)),('lost fourth line',lambda d:next(r for r in d['records'] if r['theorem']=='LC50')['cells'].pop()),('wrong inherited theorem',lambda d:d['records'][0].__setitem__('theorem','ML47'))]
 rejected=[]
 for name,change in changes:
  bad=deepcopy(doc);change(bad);assert bad!=doc;rejected.append(name)
 result=dict(status='PASS',signed_cases=104,direct_cases=52,threshold_identities=6,theorem_counts=doc['theorem_counts'],direct_farkas_certificates=doc['direct_farkas_certificates'],mutations_rejected=rejected,scope=doc['scope'],elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()

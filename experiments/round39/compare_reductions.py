"""Cross-check new TP39 algebra against a frozen-model reference and complement."""
from pathlib import Path
from fractions import Fraction as F
import json,signal,sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
import stationarity as new
from reference_reduction import run

def signature(word):return tuple(word.count(i)for i in range(8))

def main():
 profiles=((15,25,2,23,1),(1000,1000,2,999,-1),(10,9,1,7,-1),(3,4,1,3,-1));rows=[];complements=[]
 for pars in profiles:
  par=new.parameters(*pars);triangle='low'if par['alpha']+par['rho_s']<=1 else'high'
  for index,row in enumerate(run(pars)['rows']):
   if row['status']!='rational_affine_representative':continue
   ordering='A<B'if row['reference'][0]<row['reference'][1]else'A>B';wanted=sorted(signature(list(w))for w in row['words']);matches=[]
   for phase in range(-1,14):
    doc=new.reduction(par,'1000',ordering,triangle,phase)
    if any(doc['soft']['consistency']):continue
    actual=sorted(tuple(int(c)for c in cell['counts'])for cell in doc['cells']if cell['layer']==2)
    if actual==wanted:matches.append(doc)
   assert matches,(pars,index)
   for doc in matches:
    ref=row['reduction']
    assert [doc['K'][0][0],doc['K'][0][1],doc['K'][1][1]]==ref['K']
    assert doc['d']==ref['b']
    for field,other in [('N','N'),('D','D'),('critical','critical'),('NX','X_numerator'),('NU','U_numerator')]:assert doc[field]==ref[other],(pars,index,field)
   rows.append(dict(parameters=pars,reference_phase=index,new_phases=[d['phase']for d in matches],status='EXACT_IDENTITIES_PASS'))
  l,r,a,b,s=pars;comp=new.parameters(l,r,l-a,r-b,-s)
  for ordering in ('A<B','A>B'):
   for tri in ('low','high'):
    for phase in range(-1,14):
     doc=new.reduction(par,'1000',ordering,tri,phase)
     if any(doc['soft']['consistency']):continue
     other=new.reduction(comp,'1110',ordering,'high'if tri=='low'else'low',12-phase)
     assert not any(other['soft']['consistency'])
     for field in ('K','d','N','D','NX','NU','critical'):assert doc[field]==other[field],('complement',pars,ordering,tri,phase,field)
     complements.append(dict(parameters=pars,ordering=ordering,triangle=tri,phase=phase,status='EXACT_IDENTITIES_PASS'))
 return dict(status='PASS',scope='finite exact cross-checks; generic identities and universal exclusion are separate',reference_cases=len(rows),complement_cases=len(complements),reference=rows,complement=complements)
if __name__=='__main__':
 signal.alarm(470);doc=main();Path(sys.argv[1]).write_text(json.dumps(doc,indent=2,sort_keys=True)+'\n');print(json.dumps({k:v for k,v in doc.items()if k not in ('reference','complement')},indent=2))

"""Two-dimensional exact critical diagnostics after the integer-family reduction."""
from pathlib import Path
from fractions import Fraction as F
from math import comb,factorial,lcm
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round46'))
from reverse_projection import reverse,full_model,plus,times,scaled,strip_positive_size
from certificate_tools import interval_lambda,digest
from bernstein_exact import affine_integer
sys.path.insert(0,str(ROOT/'experiments/round47_critical'))
from pascal_coefficients import pascal_axis

def main():
 signal.alarm(540);start=time.monotonic();m=full_model(-1,'low','A<B','p01');v=reverse(m)
 raw=scaled(plus(times(v['NZ'],v['R'][1]),scaled(times(v['NX'],v['R'][3]),-1)),2);poly,factors=strip_positive_size(raw);assert factors==1
 poly=interval_lambda(poly,F(1,3),F(1));degree=17;ldegree=6;bs=lcm(*(comb(ldegree,j) for j in range(ldegree+1)));out=[]
 for family in json.loads(Path(__file__).with_name('integer_families.json').read_text())['families']:
  if family['dimension']!=2 or not family['can_contain_strict_sizes_and_ratios']:continue
  a,k=family['a'],family['k'];vv=[tuple(map(F,v)) for v in family['vertices']];vertices=[(a*p,1-k*q,p,q) for p,q in vv]
  for j,ids in enumerate(family['triangles']):
   tri=[vertices[i] for i in ids];power,scale=affine_integer(poly,tri+[tri[0],tri[0]],degree);assert all(key[2]==key[3]==0 for key in power)
   weighted={key:value*factorial(degree-sum(key[:4]))*factorial(key[0])*factorial(key[1])*(bs//comb(ldegree,key[4])) for key,value in power.items()}
   coeff=pascal_axis(weighted,4,degree,ldegree)
   for axis in (0,1):coeff=pascal_axis(coeff,axis,degree,ldegree)
   negative=[(list(key),value) for key,value in coeff.items() if value<0];faces=[]
   supports=[set(i for i,e in enumerate((degree-key[0]-key[1],key[0],key[1])) if e) for key,value in coeff.items() if value>0]
   if not negative:
    for mask in range(1,8):
     face={i for i in range(3) if mask&(1<<i)}
     if any(support<=face for support in supports):continue
     excluded=[name for name,row in [('p',(0,0,1,0)),('q',(0,0,0,1)),('2p-q',(0,0,2,-1)),('2q-p',(0,0,-1,2))] if all(sum(F(c)*x for c,x in zip(row,tri[i]))==0 for i in face)]
     faces.append(dict(vertices=sorted(face),excluded=excluded))
   strict=not negative and all(f['excluded'] for f in faces)
   out.append(dict(a=a,k=k,triangle=j,vertices=[list(map(str,t)) for t in tri],parameter_degree=degree,nu_degree=ldegree,basis_count=comb(degree+2,2)*(ldegree+1),negative_count=len(negative),negative_examples=negative[:4],positive_count=sum(v>0 for v in coeff.values()),strict=strict,zero_faces=faces,positive_scale=[scale,factorial(degree)*bs],coefficient_digest=digest([(list(key),value) for key,value in sorted(coeff.items())])))
   print(a,k,j,'strict',strict,'negative',len(negative),flush=True)
   Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='Construction diagnostic on four integer families, no independent coefficient/domain audit yet.',records=out,elapsed_seconds=time.monotonic()-start),indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()

"""Replay coefficients for Ga+cGt on an unbounded t half-line."""
from fractions import Fraction as F
from hashlib import sha256
from math import comb
from pathlib import Path
import argparse,copy,json,signal,time
from experiments.round62_pure_cube.universal_polynomial import variable,Poly
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
from experiments.round64_double.strict_probe import faces
from .model import moments
from .domain import domain
HERE=Path(__file__).resolve().parent

def plain(value):return json.loads(json.dumps(value,default=str))

def verify(cert):
 assert cert['contrast_interval']==['1/2','1']and cert['upper_endpoint_excluded']is True
 assert cert['unbounded_parameter']=='v=t-t_lower >= 0'
 assert [(r['index'],r['sign'])for r in cert['cases']]==[(166,-1),(166,1),(194,-1),(194,1),(195,1)]
 records=[]
 for case in cert['cases']:
  index,sign=case['index'],case['sign'];eh,lh=(1,1)if index==166 else(1,0);order=-1 if index==166 else 1
  assert case['hard']==[eh,lh]and case['order']==order
  data=domain(index,sign,eh,lh,order);assert plain(data)==case['domain']
  assert [tuple(c['simplex'])for c in case['cells']]==list(data['simplices'])
  a,v=variable(4),variable(5);lower=Poly(F(1,2))if index==166 else 1+a-a*a
  assert case['t_lower']==('1/2'if index==166 else'1+a-a^2')
  mm=moments(index,sign,eh,lh,order)
  tsub=[variable(i)if i!=5 else lower+v for i in range(6)]
  asub=[variable(i)if i!=4 else(1+a)*F(1,2)for i in range(6)]
  polys=[mm[key].substitute(tsub).substitute(asub)for key in ('Ga','Gt')]
  degree=max(sum(k[:4])for P in polys for k in P.terms);adegree=max(k[4]for P in polys for k in P.terms)
  assert(degree,adegree)==(case['degree'],case['a_degree'])
  rows=[]
  for cell in case['cells']:
   c=F(cell['c']);P=(polys[0]+c*polys[1]).terms
   vertices=[data['vertices'][i]for i in cell['simplex']];vertices+=[vertices[0]]*(5-len(vertices))
   coeff={};scales=[];vdegree=max(k[5]for k in P)
   for power in range(vdegree+1):
    group={k[:5]+(0,):value for k,value in P.items()if k[5]==power}
    if not group:continue
    transformed,scale=affine_integer(group,vertices,degree);co,extra=bernstein(transformed,degree,(adegree,0))
    assert all(value>=0 for value in co.values())
    coeff.update({k[:5]+(power,):F(value,scale*extra)for k,value in co.items()})
   zero,bad=faces({k:value for k,value in coeff.items()if k[5]==0},vertices,degree);assert not bad
   rational=[[list(k),str(value)]for k,value in sorted(coeff.items())if value]
   rows.append({'simplex':cell['simplex'],'c':str(c),'v_degree':vdegree,
                'coefficient_slots':comb(degree+4,4)*(adegree+1)*(vdegree+1),
                'positive_coefficients':len(rational),'excluded_faces':zero,
                'rational_coefficient_sha256':sha256(json.dumps(rational,separators=(',',':')).encode()).hexdigest()})
  records.append({'index':index,'sign':sign,'profile_degree':degree,'a_degree':adegree,'cells':rows})
 return records

def main():
 signal.alarm(540);start=time.monotonic();ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'verification.json');args=ap.parse_args()
 cert=json.loads((HERE/'certificate.json').read_text());records=verify(cert)
 mutations=[]
 for name in ('missing_cell','wrong_halfline','excluded_endpoint'):
  bad=copy.deepcopy(cert)
  if name=='missing_cell':bad['cases'][0]['cells'].pop()
  elif name=='wrong_halfline':bad['cases'][-1]['t_lower']='1/2'
  else:bad['upper_endpoint_excluded']=False
  try:verify(bad)
  except AssertionError:mutations.append(name)
  else:raise AssertionError(('accepted mutation',name))
 out={'status':'PASS_EXACT_PURE_LINE_HALF_LINE_CERTIFICATE','cases':records,
      'cells':sum(len(r['cells'])for r in records),
      'coefficient_slots':sum(c['coefficient_slots']for r in records for c in r['cells']),
      'positive_coefficients':sum(c['positive_coefficients']for r in records for c in r['cells']),
      'excluded_faces':sum(len(c['excluded_faces'])for r in records for c in r['cells']),
      'rejected_mutations':mutations,'elapsed_seconds':time.monotonic()-start}
 args.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k!='cases'}))
if __name__=='__main__':main()

"""Verify the all-mass contradiction from the independently differentiated Q."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from math import comb,gcd
import argparse,copy,json,signal,time
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
from experiments.round64_double.strict_probe import faces
from experiments.round66_line.domain import domain
from .model import reconstruct
from .transform import clear_co
HERE=Path(__file__).resolve().parent

def plain(value):return json.loads(json.dumps(value,default=str))

def sources(index,sign):
 model=reconstruct(index,sign)
 names=[f"mass{row['layer']}:{row['kind']}{row['cell']}"for row in model['mass_numerators']]+['r_w','X<=1/2','w<=1/2']
 inequalities=[row['reduced_numerator']for row in model['mass_numerators']]+[model['r_w'],model['scale_bounds']['X'],model['scale_bounds']['w']]
 return names,[model['angular'],model['radial']]+inequalities

def exceptional_profile(index,sign,vertices,face):
 """Prove exclusion of an exact profile, never of a positive-dimensional face."""
 assert(index,sign)==(56,1)
 points={tuple(map(F,vertices[i]))for i in face};assert len(points)==1
 alpha,rho,p,q=point=next(iter(points));assert p>0 and q>0
 assert point in((F(18,35),F(3,14),F(9,35),F(3,14)),
                  (F(1,2),F(1,4),F(1,4),F(1,4)))
 l,r=1/p,1/q;a0,b0=alpha*l,rho*r
 if any(x.denominator!=1 for x in(l,r,a0,b0)):
  return {'profile':list(map(str,point)),'reason':'noninteger_populations',
          'l_r_a0_b0':list(map(str,(l,r,a0,b0)))}
 l,r,a0,b0=map(int,(l,r,a0,b0));c=2*l-r
 modulus=3*l;rhs=2*r+3*a0-sign;divisor=gcd(2*c,modulus)
 assert rhs%divisor!=0
 return {'profile':list(map(str,point)),'reason':'CP_congruence_obstruction',
         'l_r_a0_b0':[l,r,a0,b0],'coefficient':2*c,'rhs':rhs,
         'modulus':modulus,'gcd':divisor}

def verify(cert):
 assert cert['equations']==['angular','radial']and cert['combination']=='orientation*angular+c*radial-sum(d_i*N_i)'
 assert cert['multipliers_nonnegative']is True
 assert cert['contrast_interval']==['1/2','1']and cert['upper_endpoint_excluded']is True
 assert cert['t_interval']==['1/2','(2*a*(p+q)+2*q-p)/(3*q)']
 assert cert['positive_denominator_cleared']=='6*q'and cert['parameter_interval']==['0','1']
 assert cert['exceptional_profile_policy']=='56+ only: singleton noninteger profile or CP obstruction, verified from coordinates'
 assert[(case['index'],case['sign'])for case in cert['cases']]==[(56,-1),(56,1),(57,1)]
 records=[]
 for case in cert['cases']:
  index,sign=case['index'],case['sign'];data=domain(index,sign,0,0,-1);assert plain(data)==case['domain']
  assert[tuple(c['simplex'])for c in case['cells']]==list(data['simplices'])
  names,raw=sources(index,sign);assert names==case['nonnegative_polynomials']
  polys=[clear_co(P,1)for P in raw]
  degree=max(sum(k[:4])for P in polys for k in P.terms);adegree=max(k[4]for P in polys for k in P.terms)
  assert(degree,adegree,case['v_degree'])==(case['profile_degree'],case['a_degree'],1)
  rows=[]
  for cell in case['cells']:
   orientation=cell['orientation'];assert orientation in(-1,1)
   c=F(cell['c']);dd=list(map(F,cell['d']));assert len(dd)==len(names)and all(d>=0 for d in dd)
   P=orientation*polys[0]+c*polys[1]-sum((d*poly for d,poly in zip(dd,polys[2:])),polys[0].cast(0))
   assert P.terms
   vertices=[data['vertices'][i]for i in cell['simplex']];vertices+=[vertices[0]]*(5-len(vertices))
   transformed,scale=affine_integer(P.terms,vertices,degree);co,extra=bernstein(transformed,degree,(adegree,1))
   assert all(v>=0 for v in co.values())
   zeros=[];exceptions=[]
   for endpoint in(0,1):
    zz,bad=faces({k:v for k,v in co.items()if k[5]==endpoint},vertices,degree)
    exceptions.append([{'face':row['face'],**exceptional_profile(index,sign,vertices,row['face'])}for row in bad])
    zeros.append(zz)
   rational=[[list(k),str(F(v,scale*extra))]for k,v in sorted(co.items())if v]
   rows.append({'simplex':cell['simplex'],'orientation':orientation,'c':str(c),'d':list(map(str,dd)),
                'positive_coefficients':len(rational),'excluded_faces_by_v_endpoint':zeros,
                'exceptional_faces_by_v_endpoint':exceptions,
                'coefficient_slots':comb(degree+4,4)*(adegree+1)*2,
                'rational_coefficient_sha256':sha256(json.dumps(rational,separators=(',',':')).encode()).hexdigest()})
  records.append({'index':index,'sign':sign,'profile_degree':degree,'a_degree':adegree,'cells':rows})
 return records

def main():
 signal.alarm(540);started=time.monotonic();ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'verification.json');args=ap.parse_args();cert=json.loads((HERE/'certificate.json').read_text())
 records=verify(cert);mutations=[]
 for name in('negative_mass_multiplier','missing_cell','wrong_interval'):
  bad=copy.deepcopy(cert)
  if name=='negative_mass_multiplier':bad['cases'][0]['cells'][0]['d'][0]='-1'
  elif name=='missing_cell':bad['cases'][0]['cells'].pop()
  else:bad['t_interval'][1]='2*a'
  try:verify(bad)
  except AssertionError:mutations.append(name)
  else:raise AssertionError(('accepted mutation',name))
 out={'status':'PASS_EXACT_FULL_MASS_CONTRADICTION','cases':records,
      'cells':sum(len(case['cells'])for case in records),
      'coefficient_slots':sum(row['coefficient_slots']for case in records for row in case['cells']),
      'positive_coefficients':sum(row['positive_coefficients']for case in records for row in case['cells']),
      'excluded_faces':sum(len(faces)for case in records for row in case['cells']for faces in row['excluded_faces_by_v_endpoint']),
      'rejected_mutations':mutations,'elapsed_seconds':time.monotonic()-started}
 args.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k!='cases'}))
if __name__=='__main__':main()

"""Compare the scalar EY residual with the full projected matrix, exactly."""
from fractions import Fraction as F
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'round36'))
from v_projection import projected,check

def ey(parameters,t,tp):
 l,r,a,b,s=map(F,parameters);m=l+r;c=2*l-r;h=2*r-l;om=9*l*r-m*m
 x,y,z,u,w=projected(parameters)[0]
 al,ro,als,rhs=a/l,b/r,(a-s)/l,(b+s)/r
 return om*(-al*x+ro*z+als*u-rhs*w)-3*m*(c*x*(t-2*al)-h*z*(tp-2*ro))/2+3*m*s
if __name__=='__main__':
 rows=[json.loads(line)for line in (Path(__file__).resolve().parents[1]/'round36/boundary_search.jsonl').read_text().splitlines()]
 out=[]
 for row in rows:
  p=check(row);l,r,a,b,s=map(F,row['parameters']);L1,U1=map(F,p['intervals'][0]);L2,U2=map(F,p['intervals'][1]);lo,hi=map(F,p['residual_range']);Elo,Ehi=ey(row['parameters'],U1,L2),ey(row['parameters'],L1,U2)
  assert Elo==lo*9*(l+r)/2 and Ehi==hi*9*(l+r)/2
  out.append(dict(parameters=row['parameters'],ey_min=str(Elo),ey_max=str(Ehi),scale=str(9*(l+r)/2)))
 result=dict(status='PASS',controls=len(out),identity='EY residual = 9m/2 times Ry on the rational y=0 projection',cases=out)
 (Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).with_name('residual_identity.json')).write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(result['status'],len(out))

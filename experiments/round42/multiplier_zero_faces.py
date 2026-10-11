from pathlib import Path
from fractions import Fraction as F
from math import lcm
import json,sys,signal,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round39'))
from line_bernstein_attempt import prepare
from bernstein_exact import affine_integer,integer_to_bernstein

def main():
 signal.alarm(550);start=time.monotonic()
 domains=json.loads((ROOT/'experiments/round41/lower_domains.json').read_text())['domains']
 domain=next(d for d in domains if d['event']=='zero' and d['s']==-1)
 P,S,removed=prepare(domain);n=max(sum(k[:4]) for p in (P,S) for k in p);m=max(k[4] for p in (P,S) for k in p)
 vertices=[tuple(map(F,domain['vertices'][j])) for j in domain['simplices'][0]]
 scale=lcm(*(v.denominator for p in (P,S) for v in p.values()))
 pp,a=affine_integer(P,vertices,n,scale);ss,b=affine_integer(S,vertices,n,scale);assert a==b
 cp,ps=integer_to_bernstein(pp,n,m);cs,ss=integer_to_bernstein(ss,n,m);assert ps==ss
 rows=[]
 for key,value in cs.items():
  if value<0 and cp.get(key,0)==0:
   exp=(n-sum(key[:4]),)+key[:4];ids=[i for i,x in enumerate(exp) if x]
   faces=[name for name,row in domain['inequalities'] if all(F(row[0])+sum(F(x)*y for x,y in zip(row[1:],vertices[i]))==0 for i in ids)]
   rows.append(dict(key=key,support=ids,zero_inequalities=faces,S=str(value)))
 result=dict(scope='Coefficient obstructions only, not pointwise counterexamples',degree=[n,m],vertices=vertices,inequalities=domain['inequalities'],obstructions=rows,elapsed_seconds=time.monotonic()-start)
 p=Path(__file__).with_suffix('.json');p.write_text(json.dumps(result,default=str,indent=2,sort_keys=True)+'\n')
 print(len(rows),[(r['key'],r['zero_inequalities']) for r in rows[:12]],flush=True)
if __name__=='__main__':main()

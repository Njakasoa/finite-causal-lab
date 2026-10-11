"""Independent linear-extension audit of weak-order completeness and affine data."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,time,signal,hashlib,argparse
HERE=Path(__file__).resolve().parent

def output_path():
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'orders_verification.json');return p.parse_args().output

def rank(rows):
 a=[list(map(F,r))for r in rows];k=0
 if not a:return 0
 for j in range(len(a[0])):
  p=next((i for i in range(k,len(a))if a[i][j]),None)
  if p is None:continue
  a[k],a[p]=a[p],a[k];v=a[k][j];a[k]=[x/v for x in a[k]]
  for i in range(k+1,len(a)):
   v=a[i][j];a[i]=[x-v*y for x,y in zip(a[i],a[k])]
  k+=1
  if k==len(a):break
 return k

def canonical(rows):return tuple(tuple(sorted(tuple(e)for e in group))for group in rows)
def reconstruct(row):
 eh,lh,t,ab=(row[k]for k in ('epsilon_h','L_h','t_order','ab_order'))
 events=[(kind,i,j)for kind in ('c','l')for i,j in product((0,1),repeat=2)]
 value={e:(F(e[1])+F((1,2,3)[t+1],2)*e[2] if e[0]=='c' else F((1,2,3)[ab+1],2)*e[1]+e[2])for e in events}
 groups=[]
 for kind in ('c','l'):
  for v in sorted({value[e]for e in events if e[0]==kind}):groups.append(tuple(e for e in events if e[0]==kind and value[e]==v))
 index={e:i for i,g in enumerate(groups)for e in g};edges=set()
 for x in events:
  for y in events:
   if x[0]==y[0] and value[x]<value[y]:edges.add((index[x],index[y]))
 # Sign of eh-J-ab+e*a+L*b proved by four factorizations.
 for j in (0,1):
  for e,l in product((0,1),repeat=2):
   n=eh-j
   sign=(-1 if n<=0 else 1) if e==l==0 else (-1 if n<0 else 1)
   a,b=index['c',j,lh],index['l',e,l]
   edges.add((a,b)if sign>0 else (b,a))
 def linear(prefix,left):
  if not left:yield prefix;return
  for i in sorted(left):
   if not any(y==i and x in left for x,y in edges):yield from linear(prefix+[i],left-{i})
 out=set()
 for permutation in linear([],set(range(len(groups)))):
  for cuts in product((False,True),repeat=len(groups)-1):
   blocks=[[permutation[0]]]
   for cut,i in zip(cuts,permutation[1:]):
    if cut:blocks.append([i])
    else:blocks[-1].append(i)
   if any(x in block and y in block for block in blocks for x,y in edges):continue
   out.add(canonical([[e for i in block for e in groups[i]]for block in blocks]))
 return out

def check(doc):
 assert len(doc['orders'])==36
 seen=set();phases=0;expected_supports=set()
 for row in doc['orders']:
  key=tuple(row[k]for k in ('epsilon_h','L_h','t_order','ab_order'));assert key not in seen;seen.add(key)
  actual={canonical(x)for x in row['weak_orders']};assert len(actual)==len(row['weak_orders'])
  assert actual==reconstruct(row),key
  assert row['phase_instances']==sum(2*(2*len(o)+1)for o in actual)
  phases+=row['phase_instances']
  for order in actual:
   pos={e:2*i for i,g in enumerate(order)for e in g}
   for phase in range(-1,2*len(order)):
    for jkset in (((0,0),(1,0),(0,1)),((1,0),(0,1),(1,1))):
     cells=[]
     for j,k in jkset:
      cells.extend(('cube',(i,j,k))for i in (0,1)if (i==0 and phase<=pos['c',j,k])or(i==1 and phase>=pos['c',j,k]))
     for l in (0,1):
      if phase<=pos['l',0,l]:cells.append(('line',(0,l)))
      if pos['l',0,l]<=phase<=pos['l',1,l]:cells.append(('line',(1,l)))
      if phase>=pos['l',1,l]:cells.append(('line',(2,l)))
     expected_supports.add(tuple(sorted(cells)))
 rhs=[[2,0,0,0,0],[1,0,0,0,0],[0,2,0,0,0],[0,0,0,0,2],[0,0,0,1,0],[0,0,4,0,0]]
 assert expected_supports=={tuple((kind,tuple(ix))for kind,ix in r['cells'])for r in doc['supports']}
 assert len(expected_supports)==len(doc['supports'])
 counts={}
 for row in doc['supports']:
  cells=row['cells'];cols=[]
  for kind,ix in cells:
   if kind=='cube':i,j,k=ix;cols.append([1,0,j,k,0,i])
   else:n,l=ix;cols.append([0,1,0,0,l,n])
  matrix=list(map(list,zip(*cols)));rr=rank(matrix);assert rr==row['rank'];counts[str(rr)]=counts.get(str(rr),0)+1
  particular=[[F(x)for x in v]for v in row['particular']];kernel=[[F(x)for x in v]for v in row['kernel']];residual=[[F(x)for x in v]for v in row['consistency']]
  assert len(kernel)==len(cells)-rr and rank(kernel)==len(kernel)
  for v in kernel:assert all(sum(x*y for x,y in zip(eq,v))==0 for eq in matrix)
  errors=[[sum(matrix[i][j]*particular[j][k]for j in range(len(cells)))-rhs[i][k]for k in range(5)]for i in range(6)]
  assert rank(residual)==rank(errors)==rank(residual+errors)
 return dict(weak_orders=sum(len(r['weak_orders'])for r in doc['orders']),phase_instances=phases,affine_supports=len(doc['supports']),ranks=counts)
if __name__=='__main__':
 signal.alarm(540);start=time.monotonic();d=json.loads((HERE/'soft_orders.json').read_text());out=check(d);mutations=[]
 import copy
 for label,change in [('omitted order',lambda x:x['orders'][0]['weak_orders'].pop()),('wrong affine mass',lambda x:x['supports'][0]['particular'][0].__setitem__(0,'99')),('wrong rank',lambda x:x['supports'][0].__setitem__('rank',0))]:
  bad=copy.deepcopy(d);change(bad)
  try:check(bad)
  except (AssertionError,ValueError):mutations.append(label)
  else:raise AssertionError('mutation accepted '+label)
 out.update(status='PASS',scope='Combinatorial over-cover and affine kernels; no feasibility or stationarity claim',mutations_rejected=mutations,sha256=hashlib.sha256((HERE/'soft_orders.json').read_bytes()).hexdigest(),elapsed_seconds=time.monotonic()-start)
 output_path().write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))

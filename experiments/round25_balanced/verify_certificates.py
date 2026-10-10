"""Independent Fraction checker. No experiment, constructor or solver imports.
Rebuilds every orbit, every layer margin and every optimality identity.
"""
from fractions import Fraction as F
from itertools import product
from math import comb,lcm
from pathlib import Path
import hashlib,json,sys,time


def frac(x):return x-x.numerator//x.denominator

def compositions(n,k):
 if k==1:yield(n,);return
 for a in range(n+1):
  for tail in compositions(n-a,k-1):yield(a,)+tail

def rank(rows):
 a=[list(map(F,row))for row in rows];p=0
 if not a:return 0
 for j in range(len(a[0])):
  i=next((i for i in range(p,len(a))if a[i][j]),None)
  if i is None:continue
  a[p],a[i]=a[i],a[p];scale=a[p][j];a[p]=[x/scale for x in a[p]]
  for z in range(p+1,len(a)):
   scale=a[z][j]
   if scale:a[z]=[x-scale*y for x,y in zip(a[z],a[p])]
  p+=1
  if p==len(a):break
 return p


def rebuild(d):
 m,T,r,q=(d[k]for k in('m','T','r','q'));l=m-r;k=T*r//m;rem=T*r-k*m;mass=(m-rem)*q+r*(k+1-T);dl=F((T-k)*mass,T*l);dh=F(k*mass,T*r);fl=frac(dl);fh=frac(dh);ul=F((T-k)*(m-rem),T*l);uh=F(k*(m-rem),T*r);P=lcm(ul.denominator,uh.denominator);layers=[k]+([k+1]if rem else[])
 assert sum(n for n,a,cats in d['groups'])==T
 flat=[]
 for g,(n,a,cats)in enumerate(d['groups']):
  assert n>0 and 0<=a<=r
  assert sum(mul for mul,x,hi in cats if not hi)==l
  assert sum(mul for mul,x,hi in cats if hi)==r
  assert sum(mul*F(x)for mul,x,hi in cats)==0
  assert all(mul>0 and hi in(0,1)for mul,x,hi in cats)
  assert sum(mul for mul,x,hi in cats if hi and F(x)==1-fh)==a
  for mul,x,hi in cats:
   assert F(x)in({-fh,1-fh}if hi else{-fl,1-fl})
   flat.append((g,n,mul,F(x),hi))
 K=[n*mul for g,n,mul,x,hi in flat];delta=[x for g,n,mul,x,hi in flat];N=sum(a*x*x for a,x in zip(K,delta))
 assert K==d['K'] and delta==list(map(F,d['delta']))
 assert sum(a*x for a,x,e in zip(K,delta,flat)if e[4])==0
 assert N==F(d['N'])==T*(l*fl*(1-fl)+r*fh*(1-fh))
 D=sum((m-rem if j==k else rem)*frac((T-j)*dl+j*dh)*(1-frac((T-j)*dl+j*dh))for j in layers);assert D==F(d['D'])
 orbits=[]
 for rows in product(*(tuple(compositions(n,len(cats)))for n,a,cats in d['groups'])):
  c=sum((tuple(row)for row in rows),());j=sum(x*e[4]for x,e in zip(c,flat))
  if j not in layers:continue
  S=sum(x*y for x,y in zip(c,delta));f=frac((T-j)*dl+j*dh);card=1
  for row,(n,a,cats)in zip(rows,d['groups']):
   rest=n
   for x,(mul,v,hi)in zip(row,cats):card*=comb(rest,x)*mul**x;rest-=x
  orbits.append(dict(layer=j,counts=c,sum=S,face=S==-f or bool(f)and S==1-f,cardinality=card))
 assert len(orbits)==len(d['orbits'])
 for o,old in zip(orbits,d['orbits']):
  assert o['layer']==old['layer']and o['counts']==tuple(old['counts'])and o['sum']==F(old['sum'])and o['face']==old['face']and o['cardinality']==old['cardinality']
 A=[];b=[]
 for j in layers:
  for i,(g,n,mul,x,hi)in enumerate(flat):
   A.append([F(o['counts'][i])if o['layer']==j else F(0)for o in orbits]);u=uh if hi else ul;b.append(K[i]*(u if j==k else 1-u))
 assert A==[list(map(F,row))for row in d['A']]and b==list(map(F,d['b']))
 gauges=[[F(mul)if z==g else F(0)for z,n,mul,x,hi in flat]for g in range(len(d['groups']))];assert gauges==[list(map(F,row))for row in d['gauges']]
 return dict(m=m,T=T,r=r,q=q,l=l,k=k,rem=rem,ul=ul,uh=uh,fl=fl,fh=fh,period=P,residue=q%P,K=K,delta=delta,N=N,D=D,orbits=orbits,A=A,b=b,gauges=gauges,groups=d['groups'])


def primal_dual(cert):
 d=rebuild(cert['instance']);K=d['K'];T=d['T'];orbits=d['orbits'];A=d['A'];b=d['b'];h=list(map(F,cert['potential']));w=list(map(F,cert['weights']));y=list(map(F,cert['global_dual']));E=F(cert['energy'])
 assert len(h)==len(K)and len(w)==len(orbits)and len(y)==len(A)and min(w)>=0
 assert all(sum(a*x for a,x in zip(row,w))==rhs for row,rhs in zip(A,b))
 assert all(sum(a*x for a,x in zip(row,h))==0 for row in d['gauges'])
 s=[sum(F(c)*x for c,x in zip(o['counts'],h))for o in orbits];cost=[T*sum(F(c)*x*x for c,x in zip(o['counts'],h))-ss*ss for o,ss in zip(orbits,s)]
 assert all(T*K[i]*h[i]-sum(x*o['counts'][i]*ss for x,o,ss in zip(w,orbits,s))==K[i]*d['delta'][i]for i in range(len(K)))
 assert sum(k*x*y for k,x,y in zip(K,d['delta'],h))==E==sum(x*c for x,c in zip(w,cost))
 slack=[sum(v*row[j]for v,row in zip(y,A))-cost[j]for j in range(len(w))];assert min(slack)>=0 and sum(v*x for v,x in zip(y,b))==E
 assert all(not ww or not ss for ww,ss in zip(w,slack))
 return d,h,w,s,cost,slack


def variance(d,vf):
 V=F(vf['variance']);y=list(map(F,vf['dual']));w=list(map(F,vf['point']));A=d['A'];b=d['b'];o=d['orbits'];n=len(o)
 assert len(y)==len(A)and len(w)==n and min(w)>=0
 assert all(sum(a*x for a,x in zip(row,w))==rhs for row,rhs in zip(A,b))
 slack=[sum(v*row[j]for v,row in zip(y,A))+o[j]['sum']**2 for j in range(n)]
 assert min(slack)>=0 and sum(v*x for v,x in zip(y,b))==-V
 assert sum(x*e['sum']**2 for x,e in zip(w,o))==V
 assert vf['ids']==[j for j,x in enumerate(slack)if not x]
 return V


def cp(d,certificate):
 m,T,r,l,k,rem=(d[x]for x in('m','T','r','l','k','rem'));u=[d['ul']]*l+[d['uh']]*r;v=[F(r*(T-k)*(k+1-T),T*l)]*l+[F(k*(k+1-T),T)]*r
 groups=certificate['delta'];assert len(groups)==T and all(len(row)==m for row in groups);delta=[list(map(F,row))for row in groups]
 expected=[]
 for n,a,cats in d['groups']:
  row=[F(x)for mul,x,hi in cats if not hi for _ in range(mul)]+[F(x)for mul,x,hi in cats if hi for _ in range(mul)]
  expected.extend([row]*n)
 assert delta==expected
 assert all(sum(row)==0 for row in delta)and sum(sum(row[l:])for row in delta)==0
 assert sum(x*x for row in delta for x in row)==d['N']
 assert certificate['period']==d['period']and certificate['residue']==d['residue']
 bounds=[F(2*m*T)]
 for row in delta:
  for i,(uu,vv,x)in enumerate(zip(u,v,row)):
   if uu>0:bounds.append((-vv-x)/uu)
   else:assert vv+x>=0
   if uu<1:bounds.append((vv+x-int(i>=l))/(1-uu))
   else:assert vv+x<=int(i>=l)
 Q=max(bounds);Q=-((-Q.numerator)//Q.denominator);assert Q==certificate['threshold']
 for z,real in enumerate(certificate['realizations']):
  q=real['q'];assert q>=Q and q%d['period']==d['residue']
  if z:assert q==certificate['realizations'][z-1]['q']+d['period']
  lower=[[F(0)]*m for t in range(T)];upper=[[F(0)]*m for t in range(T)];masses={k:0,k+1:0};total=0;seen=set()
  for cell,count in real['cells']:
   assert isinstance(count,int)and count>0 and len(cell)==T and all(isinstance(i,int)and 0<=i<m for i in cell)and tuple(cell)not in seen;seen.add(tuple(cell))
   j=sum(i>=l for i in cell);assert j in masses;masses[j]+=count;total+=count
   for t,i in enumerate(cell):(lower if j==k else upper)[t][i]+=count
  assert total==m*q+r and real['layer_masses']==[masses[k],masses[k+1]]==[(m-rem)*q+r*(k+1-T),rem*q+r*(T-k)]
  assert lower==[list(map(F,row))for row in real['lower_degrees']]and upper==[list(map(F,row))for row in real['upper_degrees']]
  for t,row in enumerate(delta):
   for i,(uu,vv,x)in enumerate(zip(u,v,row)):
    assert lower[t][i]==uu*q+vv+x and lower[t][i]+upper[t][i]==q+int(i>=l)
 return dict(period=d['period'],residue=d['residue'],threshold=Q,seed_q=certificate['realizations'][0]['q'])


def closure(rec):
 cert=rec['certificate'];d,h,w,s,cost,slack=primal_dual(cert);ids=cert['support_ids'];ref=list(map(F,cert['reference_weights']));A=d['A'];o=d['orbits'];n=len(d['K']);moves=[]
 assert set(ids)<=set(cert['face_ids'])and len(set(ids))==len(ids)
 assert len(ref)==len(w)and all(ref[j]>0 for j in ids)and all(not ref[j]and not w[j]for j in range(len(w))if j not in ids)
 assert all(sum(x*y for x,y in zip(row,ref))==rhs for row,rhs in zip(A,d['b']))
 faceA=[[row[j]for j in ids]for row in A]
 for c in cert['circuits']:
  move=list(map(F,c['move']));u=list(map(F,c['u']));v=list(map(F,c['v']));scale=F(c['scale']);assert len(move)==len(ids)and len(u)==len(v)==n;moves.append(move)
  assert all(sum(x*y for x,y in zip(row,move))==0 for row in faceA)
  assert all(sum(z*o[j]['counts'][p]*o[j]['counts'][q]for z,j in zip(move,ids))==scale*(u[p]*v[q]+v[p]*u[q])/2 for p in range(n)for q in range(n))
  assert c['branch']in(0,1);branch=u if c['branch']==0 else v;assert sum(x*y for x,y in zip(branch,h))==0
 assert len(moves)==rank(moves)==len(ids)-rank(faceA)
 vf=dict(variance=cert['minimum_variance'],dual=cert['variance_dual'],point=w,ids=cert['face_ids']);V=variance(d,vf)
 assert sum(x*e['sum']**2 for x,e in zip(ref,o))==V
 st=rec['structure'];tight=[j for j,x in enumerate(slack)if not x];assert tight==st['tight_ids']and st['positive_ids']==[j for j,x in enumerate(w)if x]and F(st['strict_slack'])==min(x for x in slack if x)
 M=[[row[j]for j in tight]for row in A]+[[o[j]['counts'][i]*s[j]for j in tight]for i in range(n)];R=rank(M);ker=[list(map(F,row))for row in st['joint_kernel']]
 assert R==st['joint_rank']and rank(ker)==len(ker)==len(tight)-R
 assert all(len(z)==len(tight)and all(sum(x*y for x,y in zip(row,z))==0 for row in M)for z in ker)
 for family in st['optimal_families']:
  direction=list(map(F,family['direction']));lo,hi=map(F,family['interval']);assert len(ker)==1 and lo<hi
  assert all(not direction[j]for j in range(len(w))if j not in tight)
  zz=[direction[j]for j in tight];assert rank([ker[0],zz])==1
  assert lo==max(-w[j]/x for j,x in enumerate(direction)if x>0)and hi==min(-w[j]/x for j,x in enumerate(direction)if x<0)
  assert all(w[j]+a*x>=0 for j,x in enumerate(direction)for a in(lo,hi))
  assert all(w[j]+(lo+hi)/2*direction[j]>0 for j in tight)
 cpout=cp(d,st['cp'])
 return dict(archive_index=rec['archive_index'],energy=cert['energy'],support=len(ids),support_dimension=len(ids)-rank(faceA),tight=len(tight),joint_kernel_dimension=len(ker),strict_slack=st['strict_slack'],**cpout)


def check(doc):
 assert doc['schema']=='finite-causal-lab/balanced-round25-certificates/v1';direct={rec['archive_index']:rec for rec in doc['closures']};closures=[closure(x)for x in doc['closures']];mirror_indices=[]
 for rec in doc['mirrors']:
  c=rec['certificate'];d,h,w,s,cost,slack=primal_dual(c);cp(d,rec['cp']);sourceindex=rec['source_archive_index']
  if sourceindex in direct:
   old=direct[sourceindex]['certificate'];p=c['source_category_permutation'];op=c['source_orbit_permutation'];assert sorted(p)==list(range(len(p)))and sorted(op)==list(range(len(op)))
   assert d['K']==[old['instance']['K'][j]for j in p]and d['delta']==[-F(old['instance']['delta'][j])for j in p]and h==[-F(old['potential'][j])for j in p]and w==[F(old['weights'][j])for j in op]
  mirror_indices.append(rec['archive_index'])
 attainers=[]
 for c in doc['scalar_attainers']:
  d,h,w,s,cost,slack=primal_dual(c);N=d['N'];D=d['D'];T=d['T'];assert F(c['energy'])==N*N/(T*N-D)and h==[x/(T-D/N)for x in d['delta']]
  assert sum(x*e['sum']**2 for x,e in zip(w,d['orbits']))==D;cp(d,c['cp']);attainers.append(d)
 excluded=[]
 for rec in doc['global_exclusions']:
  d=rebuild(rec['instance']);other=attainers[rec['competitor_index']];assert all(d[x]==other[x]for x in('m','T','r','period','residue','N','D'))
  if 'variance_certificate'in rec:assert variance(d,rec['variance_certificate'])>d['D']
  else:
   ids=[j for j,o in enumerate(d['orbits'])if o['face']];A=[[row[j]for j in ids]for row in d['A']]+[[d['orbits'][j]['sum']*d['orbits'][j]['counts'][i]for j in ids]for i in range(len(d['K']))];b=d['b']+[d['D']/d['N']*k*x for k,x in zip(d['K'],d['delta'])];f=rec['eigen_farkas'];y=list(map(F,f['dual']));assert f['feasible']is False and len(y)==len(b)
   assert all(sum(x*row[j]for x,row in zip(y,A))>=0 for j in range(len(ids)))and sum(x*v for x,v in zip(y,b))==F(f['dual_value'])<0
  excluded.append(rec['archive_index'])
 globalout=[]
 for rec in doc['global_minima']:
  cert=direct[rec['archive_index']]['certificate'];d=rebuild(cert['instance']);m,T,r,q=(d[x]for x in('m','T','r','q'));N=d['N'];E=F(cert['energy']);assert rec['parameters']==[m,T,r,q]and F(rec['energy'])==E and F(rec['minimum_norm'])==N
  assert F(rec['nonminimal_norm_bound'])==(N+2)/T>E
  other=rebuild(rec['other_instance']);assert all(other[x]==d[x]for x in('m','T','r','period','residue','N','D'));V=variance(other,rec['other_variance']);assert F(rec['other_scalar_bound'])==N*N/(T*N-V)>E
  # Exhaustive enumeration of high up-counts only for these two fixed T=3 instances.
  K=d['l']*d['fl']+r*d['fh'];H=T*r*d['fh'];assert K.denominator==H.denominator==1;choices=range(max(0,int(K)-d['l']),min(r,int(K))+1);profiles=sorted({tuple(sorted(a))for a in product(choices,repeat=T)if sum(a)==H});assert profiles==[tuple(row)for row in rec['all_minimal_high_counts']]and len(profiles)==2
  def counts(inst):return tuple(sorted(a for n,a,c in inst['groups']for _ in range(n)))
  assert {counts(cert['instance']),counts(rec['other_instance'])}==set(profiles)
  p=F(r,m);beta=F(d['rem'],m);c=T*p*(1-p)/(T*T*p*(1-p)-beta*(1-beta));assert F(rec['ig_coefficient'])==c*c*E/(2*m)
  globalout.append({k:rec[k]for k in('parameters','energy','ig_coefficient','other_scalar_bound','nonminimal_norm_bound')})
 assert set(excluded)==set(range(1,19))-{4,5,6};assert set(direct)=={2,4,6}and set(mirror_indices)=={1,3,5}
 assert doc['scope']['archived_open']==18 and doc['scope']['global_excluded']==15 and doc['scope']['remaining_closed']==[4,5,6]
 return dict(closures=closures,mirror_closures=mirror_indices,strict_global_exclusions=excluded,scalar_attainers=len(attainers),global_minima=globalout)


def main(path):
 start=time.monotonic();raw=path.read_bytes();out=check(json.loads(raw));out.update(sha256=hashlib.sha256(raw).hexdigest(),seconds=time.monotonic()-start);print(json.dumps(out,sort_keys=True,indent=2))
if __name__=='__main__':main(Path(sys.argv[1]))

"""Exact certificates for targeted rational closures and global exclusions.
No new profile scan. Numerical discovery is read only to choose two supports.
All conclusions are checked by primal/dual identities over Fraction.
"""
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import gzip,hashlib,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round21_escape.search import instance,LinearProgram,rref
from experiments.round21_escape.scan_actual import variance_face
from experiments.round23_algebraic.close_supports import close_support
from experiments.round22_minimal.factor_circuits import nullspace
from experiments.round19.analyze_obstruction import solve
from experiments.round21_escape.build_profiles import expand,threshold,coefficients,ceil,construct_profile


def read(path):
 p=ROOT/path;raw=p.read_bytes();return json.loads(gzip.decompress(raw)if p.suffix=='.gz'else raw)
def document(row):
 return instance(row['m'],row['T'],row['r'],row['q'],[(n,a,[(mul,F(x),hi)for mul,x,hi in cats])for n,a,cats in row['groups']])
def key(d):
 m,T,r,q=(d[x]for x in('m','T','r','q'));k=T*r//m;h=T*r-k*m
 return m,T,r,q%lcm(F((T-k)*(m-h),T*(m-r)).denominator,F(k*(m-h),T*r).denominator)
def dual_for(d,cost):
 lp=LinearProgram(d['A'],d['b']);w,E,_=lp.maximize(cost)
 y=solve([[row[j]for row in d['A']]for j in lp.last_basis],[cost[j]for j in lp.last_basis])
 return w,E,y

def cp(d):
 m,T,r,q=(d[x]for x in('m','T','r','q'));delta=expand(d['groups']);l,k,h,u,v,P=coefficients(m,T,r);Q=threshold(m,T,r,delta);s=q%P;q0=s+P*ceil(F(Q-s,P))
 return dict(period=P,residue=s,threshold=Q,delta=delta,realizations=[construct_profile(m,T,r,qq,delta)for qq in(q0,q0+P)])

def structure(cert):
 d=cert['instance'];ids=cert['support_ids'];h=list(map(F,cert['potential']));w=list(map(F,cert['weights']));y=list(map(F,cert['global_dual']));K=list(map(F,d['K']));s=[sum(F(c)*x for c,x in zip(o['counts'],h))for o in d['orbits']]
 cost=[d['T']*sum(F(c)*x*x for c,x in zip(o['counts'],h))-ss*ss for o,ss in zip(d['orbits'],s)];slack=[sum(p*F(row[j])for p,row in zip(y,d['A']))-cost[j]for j in range(len(w))];tight=[j for j,x in enumerate(slack)if not x]
 M=[[F(row[j])for j in tight]for row in d['A']]+[[F(d['orbits'][j]['counts'][i])*s[j]for j in tight]for i in range(len(K))]
 kernel=nullspace(M);families=[]
 if len(kernel)==1:
  direction=[F(0)]*len(w)
  for j,x in zip(tight,kernel[0]):direction[j]=x
  lo=max(-w[j]/x for j,x in enumerate(direction)if x>0);hi=min(-w[j]/x for j,x in enumerate(direction)if x<0)
  assert lo<hi;families=[dict(direction=direction,interval=[lo,hi])]
 return dict(tight_ids=tight,positive_ids=[j for j,x in enumerate(w)if x],strict_slack=min(x for x in slack if x),joint_rank=len(rref(M,[F(0)]*len(M))[1]),joint_kernel=kernel,optimal_families=families,cp=cp(d))

def mirror(source,target):
 sd=source['instance'];td=document(target);sg=sd['groups'];tg=td['groups'];permutation=[];used=set();offsets=[];p=0
 for n,a,cats in sg:offsets.append(p);p+=len(cats)
 for n,a,cats in tg:
  match=None
  for g,(nn,aa,cc)in enumerate(sg):
   if g in used or nn!=n:continue
   if sorted((mul,-F(x),hi)for mul,x,hi in cc)==sorted((mul,F(x),hi)for mul,x,hi in cats):match=g;break
  assert match is not None;used.add(match)
  cc=sg[match][2]
  for mul,x,hi in cats:permutation.append(offsets[match]+next(j for j,(mm,xx,hh)in enumerate(cc)if mm==mul and-F(xx)==F(x)and hh==hi))
 assert len(permutation)==len(sd['K']);lookup={(o['layer'],tuple(o['counts'])):j for j,o in enumerate(sd['orbits'])};orbitperm=[]
 for o in td['orbits']:
  c=[0]*len(permutation)
  for i,j in enumerate(permutation):c[j]=o['counts'][i]
  orbitperm.append(lookup[o['layer'],tuple(c)])
 h=[-F(source['potential'][j])for j in permutation];w=[F(source['weights'][j])for j in orbitperm];layers=sorted(set(o['layer']for o in td['orbits']));n=len(permutation);y=[F(source['global_dual'][a*n+j])for a in range(len(layers))for j in permutation]
 return dict(instance=td,energy=source['energy'],potential=h,weights=w,global_dual=y,source_category_permutation=permutation,source_orbit_permutation=orbitperm)

def main(destination):
 start=time.monotonic();archive=read('experiments/round23_algebraic/support_closures.json.gz');rows={i:x['failure']['row']for i,x in enumerate(archive['failures'])if i};target=read('experiments/round25_balanced/targeted.json');closures={}
 for rec in target['results']:
  i=rec['archive_index'];row=dict(rows[i]);row['instance']=document(row['instance']);row['optimization']=dict(row['optimization'],face=dict(row['optimization']['face'],h=rec['certificate']['potential']))
  c=close_support(row,rec['certificate']['support']);closures[i]=dict(archive_index=i,certificate=c,structure=structure(c))
 hint=read('experiments/round25_balanced/closures.json')['results'][0]['certificate'];row=dict(rows[2]);row['instance']=document(row['instance']);row['optimization']=dict(row['optimization'],face=dict(row['optimization']['face'],h=hint['potential']))
 initial=close_support(row,hint['support_ids']);closures[2]=dict(archive_index=2,certificate=initial,structure=structure(initial))
 boundary=read('experiments/round23_algebraic/boundary_case.json')['certificates'][0];mirrors=[]
 for i,src,sourceindex in((1,boundary,0),(3,initial,2),(5,closures[4]['certificate'],4)):
  m=mirror(src,rows[i]['instance']);mirrors.append(dict(archive_index=i,source_archive_index=sourceindex,certificate=m,cp=cp(m['instance'])))
 sources={};allrows=[]
 for fn in('ternary_new.jsonl','higher_new.jsonl'):
  path='experiments/round21_escape/'+fn;sources[path]=[json.loads(line)for line in(ROOT/path).read_text().splitlines()]
  allrows.extend((path,j+1,z)for j,z in enumerate(sources[path])if z.get('status')=='scalar_attainment')
 exclusions=[];attainers=[];bykey={}
 for i,row in rows.items():
  d=document(row['instance']);matches=[(p,j,z)for p,j,z in allrows if key(z)==key(d)]
  if not matches:continue
  p,j,z=min(matches,key=lambda t:t[2]['orbits']);kk=key(d)
  if kk not in bykey:
   cd=document(z);ids=[a for a,o in enumerate(cd['orbits'])if o['face']];N=cd['N'];D=cd['D'];AA=[[row[a]for a in ids]for row in cd['A']];bb=cd['b'][:]
   for c in range(len(cd['K'])):
    AA.append([cd['orbits'][a]['sum']*cd['orbits'][a]['counts'][c]for a in ids]);bb.append(D/N*cd['delta'][c]*cd['K'][c])
   lp=LinearProgram(AA,bb);point,_,_=lp.maximize([F(0)]*len(ids));w=[F(0)]*len(cd['orbits'])
   for a,x in zip(ids,point):w[a]=x
   h=[x/(cd['T']-D/N)for x in cd['delta']];E=N*N/(cd['T']*N-D);cost=[cd['T']*sum(F(c)*x*x for c,x in zip(o['counts'],h))-sum(F(c)*x for c,x in zip(o['counts'],h))**2 for o in cd['orbits']];_,val,y=dual_for(cd,cost);assert val==E
   bykey[kk]=len(attainers);attainers.append(dict(instance=cd,energy=E,potential=h,weights=w,global_dual=y,origin=dict(path=p,line=j),cp=cp(cd)))
  source=sources[row['origin']['path']][row['origin']['line']-1];dual=source.get('eigen_dual')
  if dual is None:
   vf=source['variance_face'];assert F(vf['variance'])>d['D']
   exclusions.append(dict(archive_index=i,instance=d,competitor_index=bykey[kk],variance_certificate=vf,origin=row['origin']))
   continue
  assert dual['feasible']is False
  ids=[a for a,o in enumerate(d['orbits'])if o['face']];AA=[[row[a]for a in ids]for row in d['A']]+[[d['orbits'][a]['sum']*d['orbits'][a]['counts'][c]for a in ids]for c in range(len(d['K']))];bb=d['b']+[d['D']/d['N']*x*k for x,k in zip(d['delta'],d['K'])];y=list(map(F,dual['dual']));assert len(y)==len(bb)
  assert all(sum(p*row[a]for p,row in zip(y,AA))>=0 for a in range(len(ids)));assert sum(p*x for p,x in zip(y,bb))==F(dual['dual_value'])<0
  exclusions.append(dict(archive_index=i,instance=d,competitor_index=bykey[kk],eigen_farkas=dual,origin=row['origin']))
 globals=[]
 for i,source_line in((4,308),(6,486)):
  c=closures[i]['certificate'];d=c['instance'];z=sources['experiments/round21_escape/ternary_new.jsonl'][source_line-1];other=document(z);vf=variance_face(other);N=d['N'];bound=N*N/(d['T']*N-vf['variance']);E=F(c['energy']);assert bound>E;assert (N+2)/d['T']>E
  m,T,r,q=(d[k]for k in('m','T','r','q'));rem=T*r%m;beta=F(rem,m);p=F(r,m);scale=T*p*(1-p)/(T*T*p*(1-p)-beta*(1-beta));coefficient=scale*scale*E/(2*m)
  globals.append(dict(archive_index=i,parameters=[m,T,r,q],energy=E,ig_coefficient=coefficient,minimum_norm=N,nonminimal_norm_bound=(N+2)/T,other_instance=other,other_variance=vf,other_scalar_bound=bound,all_minimal_high_counts=([[2,4,4],[3,3,4]]if i==4 else[[3,5,5],[4,4,5]])))
 out=dict(schema='finite-causal-lab/balanced-round25-certificates/v1',closures=[closures[i]for i in sorted(closures)],mirrors=mirrors,scalar_attainers=attainers,global_exclusions=exclusions,global_minima=globals,scope=dict(archived_open=18,global_excluded=len(exclusions),remaining_closed=[4,5,6],pivot_reason='scalar competitors remove initial choices 2 and 8'))
 destination.write_text(json.dumps(out,default=str,sort_keys=True,indent=2)+'\n')
 print(json.dumps(dict(rational_closures=[(i,closures[i]['certificate']['energy'])for i in sorted(closures)],mirror_closures=[x['archive_index']for x in mirrors],excluded_indices=[x['archive_index']for x in exclusions],global_minima=[{k:x[k]for k in('parameters','energy','ig_coefficient','other_scalar_bound','nonminimal_norm_bound')}for x in globals],seconds=time.monotonic()-start),default=str,sort_keys=True),flush=True)
if __name__=='__main__':signal.alarm(470);main(Path(sys.argv[1]))

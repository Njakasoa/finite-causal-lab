"""P11 reverse critical equation from count outer products, no pair model40."""
from count_model import build,plus,times,scaled,variable,constant,cell_row

def source(s):
 o=build(s,'high');one=constant(1);nu=variable(5)
 a=[one,one,{},nu,one];z=[{},scaled(nu,-1),one,{},{}]
 dot=lambda x,y:plus(*(times(u,v) for u,v in zip(x,y)))
 ma=[dot(r,a) for r in o['M']];mz=[dot(r,z) for r in o['M']]
 k00,k01,k11=dot(a,ma),dot(a,mz),dot(z,mz);d0,d1=dot(a,o['b']),dot(z,o['b'])
 D=plus(times(k00,k11),scaled(times(k01,k01),-1))
 NX=plus(times(k11,d0),scaled(times(k01,d1),-1));NZ=plus(times(k00,d1),scaled(times(k01,d0),-1))
 assert plus(times(k00,NX),times(k01,NZ))==times(D,d0)
 assert plus(times(k01,NX),times(k11,NZ))==times(D,d1)
 v=[plus(times(x,NX),times(y,NZ)) for x,y in zip(a,z)]
 R=[plus(dot(r,v),scaled(times(b,D),-1)) for r,b in zip(o['M'],o['b'])]
 assert not dot(a,R) and not dot(z,R)
 N=plus(times(d0,NX),times(d1,NZ))
 diff=lambda p:{k[:5]+(k[5]-1,):v*k[5] for k,v in p.items() if k[5]}
 C=plus(times(diff(N),D),scaled(times(N,diff(D)),-1))
 assert C==scaled(plus(times(NZ,R[1]),scaled(times(NX,R[3]),-1)),2)
 tau=o['tau'];mt=[[{} for _ in range(5)] for _ in range(5)];me=[[{} for _ in range(5)] for _ in range(5)]
 for i,j,sgn in [(0,1,-1),(2,3,-1),(0,4,1)]:mt[i][j]=mt[j][i]=scaled(tau,sgn)
 me[0][0]=scaled(tau,-2);me[0][4]=me[4][0]=tau
 # Derive the free-mass directions from actual hard category counts.
 theta_cells=[('cube',(1,0,0),1),('cube',(0,1,0),-1),('cube',(0,0,1),-1),('cube',(0,1,1),1),('line',(0,1),1),('line',(1,1),-1)]
 eta_cells=[('line',(1,0),-1),('line',(2,0),1),('line',(0,1),1),('line',(1,1),-1)]
 for expected,cells in [(mt,theta_cells),(me,eta_cells)]:
  derived=[[{} for _ in range(5)] for _ in range(5)]
  for kind,indices,weight in cells:
   row=cell_row(1,kind,indices)
   for i in range(5):
    for j in range(5):derived[i][j]=plus(derived[i][j],scaled(tau,-weight*row[i]*row[j]))
  assert derived==expected
 for m in (mt,me):
  for u in (a,z):
   for w in (a,z):assert not dot(u,[dot(r,w) for r in m])
 assert dot(mt[1],v)==scaled(times(tau,NX),-1)
 assert dot(mt[3],v)==scaled(times(tau,NZ),-1)
 assert not dot(me[1],v) and not dot(me[3],v)
 assert all(k[4]==0 for k in C)
 # Beta has a simple proof independent of the support and triangle.
 al,r,p,q,la,nu=[variable(i) for i in range(6)]
 beta=scaled(times(p,plus(scaled(times(r,plus(one,scaled(r,-1))),3),scaled(times(r,q),-s),scaled(times(q,nu),s))),2)
 assert beta==o['beta']
 return {k[:4]+(k[5],):v for k,v in C.items()}

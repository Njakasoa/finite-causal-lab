#!/usr/bin/env python3
"""Exact rational counterexample to Claude's exceptional universal finiteness."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json
HERE=Path(__file__).resolve().parent
m,T,r=4,2,2
B=[[0]*m for _ in range(m)]
B[0][2]=B[1][3]=B[2][0]=B[3][1]=1
x=[[-1,1,0,0],[0,0,-1,1]]
tau=[[F(1,2),F(1,2),F(-1,2),F(-1,2)]]*2
high=lambda i:i<r
margin=lambda A,t,i:sum(A[i]) if t==0 else sum(row[i] for row in A)
lowdegree=lambda A,t,i:sum(A[a][b] for a in range(m) for b in range(m) if (a if t==0 else b)==i and int(high(a))+int(high(b))==1)
dot=lambda d,u:sum(d[t][i]*u[t][i] for t in range(T) for i in range(m))
graph=lambda A,u:sum(F(A[a][b])*(u[0][a]-u[1][b])**2 for a in range(m) for b in range(m))
assert all(margin(B,t,i)==1 for t in range(T) for i in range(m))
assert sum(map(sum,B))==m
assert all(lowdegree(B,t,i)==1 for t in range(T) for i in range(m))
assert all(sum(row)==0 for row in x)
records=[]
for q in [16,17,100,10**6]:
 A=[[0,0,q,1],[0,2,0,q-1],[q,0,0,0],[1,q-1,0,0]]
 assert all(v>=0 and isinstance(v,int) for row in A for v in row)
 assert sum(map(sum,A))==m*q+r
 assert all(margin(A,t,i)==q+int(high(i)) for t in range(T) for i in range(m))
 assert all(A[a][b]==0 for a in range(m) for b in range(m) if int(high(a))+int(high(b)) not in [1,2])
 assert sum(A[a][b] for a in range(m) for b in range(m) if int(high(a))+int(high(b))==1)==4*q
 assert sum(A[a][b] for a in range(m) for b in range(m) if int(high(a))+int(high(b))==2)==2
 delta=[[F(lowdegree(A,t,i)-q) for i in range(m)] for t in range(T)]
 assert delta==[[1,-1,0,0],[1,-1,0,0]]
 assert all(sum(row)==0 for row in delta)
 assert dot(delta,tau)==0 and graph(B,x)==0 and dot(delta,x)==-2
 c=F(1,2)
 for n in [0,1,2,17,10**6]:
  u=[[n*v for v in row] for row in x]
  objective=-c/F(T)*dot(delta,u)-F(m,2*T*T)*graph(B,u)
  assert objective==F(n,2)
 records.append({'q':q,'A':A,'delta':[[str(v) for v in row] for row in delta]})
result={'status':'PASS_EXACT_RATIONAL_EXCEPTIONAL_KERNEL_COUNTEREXAMPLE',
 'scope':'Exact verification of displayed finite examples and algebraic J(n*x)=n/2; Lean formalization of the counterexample remains open.',
 'm':m,'T':T,'r':r,'B':B,'x':x,'Q_B_x':'0','delta_dot_x':'-2','delta_dot_tau':'0','c':'1/2',
 'symbolic_objective_identity':'J_B(delta,n*x)=n/2 for every natural n, because Q_B(x)=0 and delta dot x=-2',
 'checked_examples':records,'candidate_A_formula':'[[0,0,q,1],[0,2,0,q-1],[q,0,0,0],[1,q-1,0,0]]',
 'all_naturals_formalized_in_lean':False,'g037_affected':False,'claude_universal_finiteness_claim_accepted':False,
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'floating_point_used':False,
 'external_publication':False,'goal_complete':False}
p=HERE/'exceptional_kernel_counterexample.json';assert not p.exists();p.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':result['status'],'checked_q':len(records),'lean_formalization':'open','g037_affected':False}))

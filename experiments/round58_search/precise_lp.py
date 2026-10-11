"""Bounded floating probe of the EF56 segment with one fixed layer3 LP basis.
This is discovery only: failure here does not exclude the face globally.
"""
from pathlib import Path
from itertools import product
from fractions import Fraction as F
import json,time,signal,math
from experiments.round56_exposure_search.search import solve,dot
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent

def lp(A,b,c):
 n=len(c);r=len(b);AA=[row+[float(i==j) for j in range(r)] for i,row in enumerate(A)];basis=list(range(n,n+r))
 for phase in(1,2):
  cost=([0.0]*n+[1.0]*r) if phase==1 else c
  for _ in range(2001):
   B=[[row[i] for i in basis] for row in AA];weights=solve(B,b);prices=solve(list(map(list,zip(*B))),[cost[i] for i in basis])
   reduced=[cost[i]-sum(AA[j][i]*prices[j] for j in range(r)) for i in range(len(cost))]
   candidates=[i for i in range(len(cost)) if i not in basis and reduced[i]<-1e-13]
   if not candidates:break
   e=min(candidates);direction=solve(B,[row[e] for row in AA]);ratios=[(weights[i]/d,i) for i,d in enumerate(direction) if d>1e-12]
   _,leave=min(ratios,key=lambda z:(round(z[0],12),basis[z[1]]));basis[leave]=e
  else:raise RuntimeError('simplex_iteration_bound')
  if phase==1:assert all(i<n for i in basis),'degenerate_artificial_basis'
 return basis,weights,min(reduced)

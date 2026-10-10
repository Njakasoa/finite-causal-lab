"""Exhaustive coefficient test of the four exterior count configurations."""
from fractions import Fraction as F
from itertools import product
import json,signal
signal.alarm(470)


def rank(rows):
    a=[[F(x)for x in row]for row in rows];p=0
    for j in range(len(a[0])):
        i=next((i for i in range(p,len(a))if a[i][j]),None)
        if i is None:continue
        a[p],a[i]=a[i],a[p];s=a[p][j];a[p]=[x/s for x in a[p]]
        for i in range(p+1,len(a)):
            s=a[i][j];a[i]=[x-s*y for x,y in zip(a[i],a[p])]
        p+=1
        if p==len(a):break
    return p


def verify(layer,upper,factor):
    columns=set()
    for choices in product(range(4),repeat=3):
        if sum(x>=2 for x in choices)!=layer:continue
        marks=sum(x%2 for x in choices)
        if (marks>=2)!=upper:continue
        c=[0]*8
        for t,x in enumerate(choices):c[x+(4 if t==2 else 0)]+=1
        columns.add(tuple(c))
    columns=sorted(columns);A=[[c[i]for c in columns]for i in range(8)];r=rank(A)
    # Coordinates x,y,z,u,w; both factors have y coefficient one.
    basis=[]
    for index in (0,2,3,4):
        v=[F(0)]*5;v[index]=1;v[1]=-F(factor[index]);basis.append(v)
    sums=[]
    for x,y,z,u,w in basis:
        potential=[0,x,y,y+z,0,u,0,w]
        sums.append([sum(a*b for a,b in zip(c,potential))for c in columns])
    checks=0
    for i in range(4):
        for j in range(i,4):
            polynomial=[a*b for a,b in zip(sums[i],sums[j])]
            if rank(A+[polynomial])!=r:raise ValueError('quadratic survives claimed factor')
            checks+=1
    return dict(layer=layer,upper=upper,columns=len(columns),margin_rank=r,quadratic_coefficients=checks,factor=factor)

if __name__=='__main__':
    results=[verify(j,upper,[-1,1,1,1,-1]if upper else[0,1,0,0,0])for j in (1,2)for upper in (False,True)]
    rejected=[]
    for upper,factor in [(False,[1,1,0,0,0]),(True,[0,1,1,1,-1])]:
        try:verify(1,upper,factor)
        except ValueError:rejected.append('wrong_factor_'+str(upper))
        else:raise ValueError('accepted incorrect factor')
    print(json.dumps(dict(status='PASS',configurations=results,rejected=rejected),indent=2))

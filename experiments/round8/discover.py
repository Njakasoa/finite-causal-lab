"""Floating discovery on balanced margins, with a separate exact exclusion gap."""
import argparse
from collections import Counter
from itertools import permutations
import json
import math
from pathlib import Path
import time


def vectors(total, length, caps=None):
    if length == 1:
        if caps is None or total <= caps[0]:
            yield (total,)
        return
    maximum = total if caps is None else min(total, caps[0])
    for first in range(maximum+1):
        for tail in vectors(total-first, length-1, None if caps is None else caps[1:]):
            yield (first,)+tail


def tables(rows, columns):
    if len(rows) == 1:
        if sum(columns) == rows[0]:
            yield tuple(columns)
        return
    for row in vectors(rows[0], 4, columns):
        remaining = tuple(c-x for c, x in zip(columns, row))
        for tail in tables(rows[1:], remaining):
            yield row+tail


def gram(a):
    return [[sum(a[4*k+i]*a[4*k+j] for k in range(4))
             for j in range(4)] for i in range(4)]


def eigenvalue(g):
    a = [list(map(float, row)) for row in g]
    for _ in range(80):
        i, j = max(((i,j) for i in range(4) for j in range(i+1,4)), key=lambda ij:abs(a[ij[0]][ij[1]]))
        if abs(a[i][j]) < 1e-13:
            break
        angle = 0.5*math.atan2(2*a[i][j], a[j][j]-a[i][i])
        c, s = math.cos(angle), math.sin(angle)
        for k in range(4):
            if k not in (i,j):
                x,y=a[k][i],a[k][j]
                a[k][i]=a[i][k]=c*x-s*y
                a[k][j]=a[j][k]=s*x+c*y
        x,y,z=a[i][i],a[j][j],a[i][j]
        a[i][i]=c*c*x+s*s*y-2*c*s*z
        a[j][j]=s*s*x+c*c*y+2*c*s*z
        a[i][j]=a[j][i]=0.0
    return max(a[i][i] for i in range(4))


def canonical(a):
    rows=tuple(tuple(a[4*i+j] for j in range(4)) for i in range(4))
    return min(tuple(x for row in sorted(tuple(row[j] for j in cols) for row in matrix) for x in row)
               for matrix in (rows,tuple(zip(*rows))) for cols in permutations(range(4)))


def run(numbers):
    start=time.monotonic()
    cases=[]
    for n in numbers:
        q,r=divmod(n,4)
        margins=(q+1,)*r+(q,)*(4-r)
        gap=min(sum(x*x for x in v) for v in vectors(n,4) if sorted(v)!=sorted(margins))/4
        best=math.inf
        next_value=math.inf
        classes=Counter()
        count=0
        for a in tables(margins,margins):
            count+=1
            if count%4096==0 and time.monotonic()-start>590:
                raise TimeoutError('Discovery exceeded 590 seconds')
            value=eigenvalue(gram(a))
            if value<best-1e-8:
                next_value,best,classes=best,value,Counter({canonical(a):1})
            elif abs(value-best)<=1e-8:
                classes[canonical(a)]+=1
            elif value<next_value:
                next_value=value
        multiplier=math.comb(4,r)**2
        cases.append({'n':n,'m':4,'margins':margins,'fixed_margin_count':count,
                      'all_balanced_margin_count':count*multiplier,'all_integer_matrix_count':math.comb(n+15,15),
                      'unbalanced_margin_norm_squared_lower_bound':gap,
                      'minimum_approx':best,'next_balanced_approx':next_value,
                      'types':[{'matrix':[list(a[i:i+4]) for i in (0,4,8,12)],
                                'multiplicity':c*multiplier,'fixed_margin_multiplicity':c}
                               for a,c in sorted(classes.items())]})
    return {'cases':cases,'elapsed_seconds':time.monotonic()-start,'workers':1,'seed':None,
            'scope':'Floating discovery; exact certificates must justify both the margin exclusion and remaining spectrum.'}


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--n',type=int,nargs='+',default=[9,10,11])
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    with args.output.open('x') as stream:
        stream.write(json.dumps(run(args.n),indent=2,sort_keys=True)+'\n')

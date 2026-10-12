"""Exact Fourier--Motzkin discovery on the full independent-support margins.

The row order is (1, alpha, rho, p, q, theta). All strict rows are retained
in a certificate. No integer-profile bound or floating-point solver is used.
"""
from fractions import Fraction as F
from math import gcd, lcm

from experiments.round76_independent.linear import dot, transpose
from experiments.round76_independent.model import margin_map, hard_cells, anchored_hard_family


def primitive(row):
    scale = lcm(*(x.denominator for x in row))
    ints = [int(x*scale) for x in row]
    common = gcd(*ints)
    if not common:
        return tuple(ints), F(1)
    return tuple(x//common for x in ints), F(scale, common)


def target_rows(layer, sign):
    # Each margin coordinate is an affine linear row in 1,alpha,rho,p,q,theta.
    if layer == 1:
        return [(2,0,0,0,0,0), (1,0,0,0,0,0), (0,4,0,0,0,0),
                (0,0,2,0,0,0), (0,0,1,0,sign,0), (0,2,0,-2*sign,0,0)]
    return [(2,0,0,0,0,0), (1,0,0,0,0,0), (0,2,0,0,0,0),
            (0,0,2,0,2*sign,0), (0,1,0,-sign,0,0), (0,0,4,0,0,0)]


def margins(soft_cells, context, sign):
    rows=[]
    def add(name, row, strict=False):
        rows.append((name, tuple(map(F,row)), strict))
    for name,row in (
        ('p', (0,0,0,1,0,0)), ('q',(0,0,0,0,1,0)),
        ('c',(0,0,0,-1,2,0)), ('h',(0,0,0,2,-1,0)),
        ('AL1',(0,1,0,0,0,0)), ('AL0',(1,-1,0,0,0,0)),
        ('AH1',(0,0,1,0,0,0)), ('AH0',(1,0,-1,0,0,0)),
        ('SL1',(0,1,0,-sign,0,0)), ('SL0',(1,-1,0,sign,0,0)),
        ('SH1',(0,0,1,0,sign,0)), ('SH0',(1,0,-1,0,-sign,0))):
        add(name,row,True)
    smap,_,compatibility=margin_map(2,soft_cells)
    srhs=target_rows(2,sign)
    for i,row in enumerate(smap):
        add('soft_mass_'+str(i),[dot(row,col) for col in transpose(srhs)])
    for i,row in enumerate(compatibility):
        form=[dot(row,col) for col in transpose(srhs)]
        add('compatibility_plus_'+str(i),form)
        add('compatibility_minus_'+str(i),[-x for x in form])
    hc=hard_cells(*context)
    hrhs=target_rows(1,sign)
    # Apply the affine anchored mass map separately to every profile monomial.
    base_columns=[]; direction=None
    for col in transpose(hrhs):
        base,direction,_=anchored_hard_family(hc,col,False)
        base_columns.append(base)
    for i,row in enumerate(transpose(base_columns)):
        form=list(row);form[-1]+=direction[i]
        add('hard_mass_'+str(i),form)
    return rows


def eliminate(initial_rows, max_rows=100000):
    """Return a rational Farkas contradiction, or the exact nonempty result."""
    width=len(initial_rows[0][1]); source_count=len(initial_rows)
    def normal(row,strict,certificate):
        ints,scale=primitive(row)
        return ints,strict,tuple(value*scale for value in certificate)
    table={}
    max_width=0; history=[]
    def add(table,item):
        row,strict,certificate=item
        old=table.get(row)
        if old is None or (strict and not old[1]) or (strict==old[1] and sum(bool(x) for x in certificate)<sum(bool(x) for x in old[2])):
            table[row]=item
    for i,(name,row,strict) in enumerate(initial_rows):
        cert=[F(0)]*source_count;cert[i]=1
        add(table,normal(row,strict,cert))
    remaining=set(range(1,width))
    while True:
        for row,strict,certificate in table.values():
            if all(not row[j] for j in range(1,width)) and (row[0]<0 or row[0]==0 and strict):
                return dict(status='INFEASIBLE',row=row,strict=strict,certificate=certificate,
                            elimination=history,max_rows=max_width)
        if not remaining:
            return dict(status='NONEMPTY_REAL_MARGIN_CONE',elimination=history,max_rows=max_width)
        counts={j:(sum(row[j]>0 for row in table),sum(row[j]<0 for row in table)) for j in remaining}
        pivot=min(remaining,key=lambda j:counts[j][0]*counts[j][1])
        positive=[item for item in table.values() if item[0][pivot]>0]
        negative=[item for item in table.values() if item[0][pivot]<0]
        new={row:item for row,item in table.items() if not row[pivot]}
        if len(positive)*len(negative)>max_rows:
            return dict(status='ROW_LIMIT',elimination=history,pivot=pivot,pairs=len(positive)*len(negative))
        for pr,ps,pc in positive:
            for nr,ns,nc in negative:
                pa,na=pr[pivot],-nr[pivot]
                row=[na*x+pa*y for x,y in zip(pr,nr)]
                certificate=[na*x+pa*y for x,y in zip(pc,nc)]
                add(new,normal(row,ps or ns,certificate))
        history.append(dict(variable=pivot,rows_before=len(table),positive=len(positive),negative=len(negative),rows_after=len(new)))
        table=new;remaining.remove(pivot);max_width=max(max_width,len(table))

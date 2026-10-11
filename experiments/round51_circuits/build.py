"""Exact structural circuit classification of the nontrivial SC51 soft kernels."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
from math import gcd
from pathlib import Path
import json
import signal

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent/'round51/soft_orders.json'


def primitive(v):
    d = gcd(*v)
    w = [x//d for x in v]
    return [-x for x in w] if next(x for x in w if x) < 0 else w


def source_contexts(doc):
    contexts = defaultdict(set)
    for row in doc['orders']:
        context = tuple(row[k] for k in ('epsilon_h','L_h','t_order','ab_order'))
        for order in row['weak_orders']:
            pos = {tuple(e): 2*i for i,group in enumerate(order) for e in group}
            for phase in range(-1,2*len(order)):
                for triangle in (((0,0),(1,0),(0,1)),((1,0),(0,1),(1,1))):
                    cells = []
                    for j,k in triangle:
                        cells.extend(('cube',(i,j,k)) for i in (0,1)
                                     if (i == 0 and phase <= pos['c',j,k]) or (i == 1 and phase >= pos['c',j,k]))
                    for L in (0,1):
                        if phase <= pos['l',0,L]: cells.append(('line',(0,L)))
                        if pos['l',0,L] <= phase <= pos['l',1,L]: cells.append(('line',(1,L)))
                        if phase >= pos['l',1,L]: cells.append(('line',(2,L)))
                    if len(cells) >= 7:
                        contexts[tuple(sorted(cells))].add(context)
    return contexts


def cost_coefficients(kind, ix):
    # Monomial order xz, zw, xw, z², yz, zu.
    if kind == 'cube':
        I,J,K = ix
        return [I*J,I*K,J*K,0,0,0]
    n,L = ix
    return [0,0,0,int(n == 2),n,n*L]


def build():
    source = json.loads(SOURCE.read_text())
    contexts = source_contexts(source)
    rows = []
    for source_index, item in enumerate(source['supports']):
        cells = [(kind,tuple(ix)) for kind,ix in item['cells']]
        if len(cells) < 7:
            continue
        cube = {ix for kind,ix in cells if kind == 'cube'}
        line = {ix for kind,ix in cells if kind == 'line'}
        fibers = [(J,K) for J,K in product((0,1),repeat=2) if (0,J,K) in cube and (1,J,K) in cube]
        pairs = [(e,L) for e,L in product((0,1),repeat=2) if (e,L) in line and (e+1,L) in line]
        circuits = []
        def add_circuit(family, entries):
            v = primitive([entries.get(c,0) for c in cells])
            q = [sum(coef*cost_coefficients(*c)[j] for coef,c in zip(v,cells)) for j in range(6)]
            assert q[2] == 0
            linear = [q[0],q[4],q[3],q[5],q[1]]
            circuits.append(dict(family=family, coefficients=v, quadratic=q, linear_after_dividing_z=linear))
        for J,K in fibers:
            for e,L in pairs:
                add_circuit('mixed',{('cube',(0,J,K)):-1,('cube',(1,J,K)):1,
                                     ('line',(e,L)):1,('line',(e+1,L)):-1})
        if len(pairs) == 2:
            assert set(pairs) == {(1,0),(0,1)}
            add_circuit('line',{('line',(1,0)):-1,('line',(2,0)):1,
                                ('line',(0,1)):1,('line',(1,1)):-1})
        if len(fibers) == 2:
            assert set(fibers) == {(0,1),(1,0)}
            add_circuit('cube',{('cube',(0,0,1)):-1,('cube',(1,0,1)):1,
                                ('cube',(0,1,0)):1,('cube',(1,1,0)):-1})
        family = 'mixed_and_line' if len(cells) == 8 else circuits[0]['family']
        if family == 'mixed_and_line':
            J,K = fibers[0]
            restrictions = [[0,0,1,-1,0],[-J,1,1,0,-K]]
        else:
            restrictions = [circuits[0]['linear_after_dividing_z']]
        cs = sorted(contexts[tuple(cells)])
        remaining = [c for c in cs if not(c[2] == 0 and tuple(c[:2]) in ((1,0),(0,1)))]
        rows.append(dict(source_index=source_index,cells=cells,rank=6,kernel_dimension=len(cells)-6,
                         family=family,complete_fibers=fibers,line_pairs=pairs,circuits=circuits,
                         rational_restrictions=restrictions,source_contexts=cs,
                         one_hard_pair_contexts=remaining,excluded_from_one_hard_pair=not remaining))
    return dict(schema='finite-causal/soft-circuit-classification/v1',source_sha256=sha256(SOURCE.read_bytes()).hexdigest(),
                scope='Exact algebraic classification of SC51 affine kernels. Restriction implications require an exposed support. No feasibility or energy optimum claim.',
                variable_order=['x','y','z','u','w'],quadratic_order=['xz','zw','xw','zz','yz','zu'],supports=rows)


if __name__ == '__main__':
    signal.alarm(540)
    doc = build()
    (HERE/'certificate.json').write_text(json.dumps(doc,indent=2)+'\n')
    print(json.dumps(dict(supports=len(doc['supports']),families=dict(Counter(r['family'] for r in doc['supports'])),
                          minimal_circuits=sum(len(r['circuits']) for r in doc['supports']),
                          excluded_from_one_hard_pair=sum(r['excluded_from_one_hard_pair'] for r in doc['supports']))))

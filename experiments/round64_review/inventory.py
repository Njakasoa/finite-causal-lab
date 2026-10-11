"""Independent SC51 circuit inventory and exact alignment-order strata.

No historical executable is imported. Rational witnesses represent the nine
analytically exhaustive strata (sign(a-b), sign(a+b-1)); they are not a grid
from which a universal parameter claim is inferred.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import argparse
import hashlib
import json
import signal
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCE = ROOT / 'experiments/round51/soft_orders.json'
CK = ROOT / 'experiments/round51_circuits/certificate.json'


def canonical(cells):
    return tuple(sorted((kind, tuple(ix)) for kind, ix in cells))


def columns(cells):
    return [(1, 0, ix[1], ix[2], 0, ix[0]) if kind == 'cube'
            else (0, 1, 0, 0, ix[1], ix[0]) for kind, ix in cells]


def rref(matrix):
    out = [list(map(F, row)) for row in matrix]
    pivots = []
    for column in range(len(out[0])):
        pivot = next((i for i in range(len(pivots), len(out)) if out[i][column]), None)
        if pivot is None:
            continue
        row = len(pivots)
        out[row], out[pivot] = out[pivot], out[row]
        value = out[row][column]
        out[row] = [x / value for x in out[row]]
        for i in range(len(out)):
            if i != row:
                value = out[i][column]
                out[i] = [x - value * y for x, y in zip(out[i], out[row])]
        pivots.append(column)
        if len(pivots) == len(out):
            break
    return out, pivots


def rank(cells):
    cols = columns(cells)
    return len(rref([[col[i] for col in cols] for i in range(6)])[1])


def primitive(row):
    denominator = lcm(*(x.denominator for x in row))
    values = [int(x * denominator) for x in row]
    divisor = gcd(*values)
    if not divisor:
        return tuple(values)
    values = [value // divisor for value in values]
    if next(value for value in values if value) < 0:
        values = [-value for value in values]
    return tuple(values)


def compatibility(cells):
    cols = columns(cells)
    size = len(cols)
    matrix = [[F(col[i]) for col in cols] + [F(i == j) for j in range(6)] for i in range(6)]
    table = matrix
    pivot_count = 0
    for column in range(size):
        pivot = next((i for i in range(pivot_count, 6) if table[i][column]), None)
        if pivot is None:
            continue
        table[pivot_count], table[pivot] = table[pivot], table[pivot_count]
        value = table[pivot_count][column]
        table[pivot_count] = [x / value for x in table[pivot_count]]
        for i in range(6):
            if i != pivot_count:
                value = table[i][column]
                table[i] = [x - value * y for x, y in zip(table[i], table[pivot_count])]
        pivot_count += 1
    conditions = []
    for row in table[pivot_count:]:
        assert not any(row[:size])
        v = row[size:]
        # RHS=(2,1,2alpha,2rhoS,alphaS,4rho).
        condition = primitive([2 * v[0] + v[1], 2 * v[2], 4 * v[5], v[4], 2 * v[3]])
        conditions.append(condition)
    return conditions


def soft_support(order, triangle, phase):
    position = {tuple(event): 2 * j for j, block in enumerate(order) for event in block}
    cells = []
    for j, k in triangle:
        if phase <= position['c', j, k]:
            cells.append(('cube', (0, j, k)))
        if phase >= position['c', j, k]:
            cells.append(('cube', (1, j, k)))
    for mark in (0, 1):
        low, high = position['l', 0, mark], position['l', 1, mark]
        if phase <= low:
            cells.append(('line', (0, mark)))
        if low <= phase <= high:
            cells.append(('line', (1, mark)))
        if phase >= high:
            cells.append(('line', (2, mark)))
    return canonical(cells)


TRIANGLES = (((0, 0), (1, 0), (0, 1)), ((1, 0), (0, 1), (1, 1)))


def collect_contexts(source):
    contexts, instances = defaultdict(set), Counter()
    for row in source['orders']:
        context = tuple(row[k] for k in ('epsilon_h', 'L_h', 't_order', 'ab_order'))
        for order in row['weak_orders']:
            for phase in range(-1, 2 * len(order)):
                for triangle in TRIANGLES:
                    cells = soft_support(order, triangle, phase)
                    contexts[cells].add(context)
                    instances[cells] += 1
    assert sum(instances.values()) == 7800 and len(contexts) == 222
    return contexts, instances


def alignment_orders(source, index_of):
    witnesses = {(-1, -1): (F(1, 4), F(1, 3)), (-1, 0): (F(1, 3), F(2, 3)),
                 (-1, 1): (F(2, 3), F(3, 4)), (0, -1): (F(1, 4), F(1, 4)),
                 (0, 0): (F(1, 2), F(1, 2)), (0, 1): (F(3, 4), F(3, 4))}
    for total in (-1, 0, 1):
        witnesses[1, total] = tuple(reversed(witnesses[-1, total]))
    records = []
    for plan in ('H0', 'H1'):
        for (ab_order, sum_order), (a, b) in sorted(witnesses.items()):
            t = a * b if plan == 'H0' else a + b - a * b
            y = F(0) if plan == 'H0' else 1 - a * b
            events = {('c', j, k): j + t * k for j, k in product((0, 1), repeat=2)}
            events.update({('l', epsilon, mark): y + epsilon * a + mark * b
                           for epsilon, mark in product((0, 1), repeat=2)})
            groups = defaultdict(list)
            for event, value in events.items():
                groups[value].append(event)
            order = tuple(tuple(sorted(groups[value])) for value in sorted(groups))
            hard = (0, 1) if plan == 'H0' else (1, 0)
            source_row = next(row for row in source['orders']
                              if (row['epsilon_h'], row['L_h'], row['t_order'], row['ab_order'])
                              == hard + (-1, ab_order))
            assert order in [tuple(tuple(tuple(e) for e in block) for block in row)
                             for row in source_row['weak_orders']]
            supports = set()
            for phase in range(-1, 2 * len(order)):
                for triangle in TRIANGLES:
                    supports.add(index_of[soft_support(order, triangle, phase)])
            records.append({'plan': plan, 'ab_order': ab_order, 'sum_order': sum_order,
                            'a': a, 'b': b, 't': t, 'order': order, 'source_indices': sorted(supports)})
    assert len(records) == 18
    return records


def classify(cells):
    cube = {ix for kind, ix in cells if kind == 'cube'}
    line = {ix for kind, ix in cells if kind == 'line'}
    fibers = [(j, k) for j, k in product((0, 1), repeat=2)
              if (0, j, k) in cube and (1, j, k) in cube]
    pairs = [(e, mark) for e, mark in product((0, 1), repeat=2)
             if (e, mark) in line and (e + 1, mark) in line]
    restrictions = []
    for j, k in fibers:
        for e, mark in pairs:
            restrictions.append((-j, 1, e, mark, -k))
    if len(pairs) == 2:
        assert set(pairs) == {(1, 0), (0, 1)}
        restrictions.append((0, 0, 1, -1, 0))
    if len(fibers) == 2:
        assert set(fibers) == {(0, 1), (1, 0)}
        restrictions.append((-1, 0, 0, 0, 1))
    dimension = len(cells) - rank(cells)
    if not dimension:
        family = 'independent_5' if len(cells) == 5 else 'independent_6'
    elif len(cells) == 8:
        family = 'mixed_and_line'
    elif len(fibers) == len(pairs) == 1:
        family = 'mixed'
    elif len(pairs) == 2:
        family = 'line'
    else:
        assert len(fibers) == 2 and not pairs
        family = 'cube'
    assert not (len(fibers) >= 2 and pairs)
    return family, fibers, pairs, restrictions


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'inventory.json')
    args = parser.parse_args()
    signal.alarm(540)
    started = time.monotonic()
    source = json.loads(SOURCE.read_text())
    ck = {row['source_index']: row for row in json.loads(CK.read_text())['supports']}
    source_cells = [canonical(row['cells']) for row in source['supports']]
    index_of = {cells: i for i, cells in enumerate(source_cells)}
    assert len(index_of) == 222
    contexts, instances = collect_contexts(source)
    aligned = alignment_orders(source, index_of)
    rows = []
    for index, cells in enumerate(source_cells):
        family, fibers, pairs, restrictions = classify(cells)
        computed_rank = rank(cells)
        assert computed_rank == source['supports'][index]['rank']
        if index in ck:
            historical = ck[index]
            assert family == historical['family']
            assert fibers == [tuple(v) for v in historical['complete_fibers']]
            assert pairs == [tuple(v) for v in historical['line_pairs']]
        viable = sorted(context for context in contexts[cells]
                        if not (context[2] == 0 and context[:2] in ((0, 1), (1, 0))))
        exact_plans, containing_plans = set(), set()
        for aligned_order in aligned:
            plan = aligned_order['plan']
            hard = (0, 1) if plan == 'H0' else (1, 0)
            context = hard + (-1, aligned_order['ab_order'])
            if context not in viable:
                continue
            for target in aligned_order['source_indices']:
                if cells == source_cells[target]:
                    exact_plans.add(plan)
                if set(cells) <= set(source_cells[target]):
                    containing_plans.add(plan)
        forced = []
        if (0, 1, 0, 0, 0) in restrictions:
            forced.append('H0')
        if (-1, 1, 1, 1, -1) in restrictions:
            forced.append('H1')
        condition = compatibility(cells)
        assert len(condition) == 6 - computed_rank
        rows.append({'source_index': index, 'cells': cells, 'columns': len(cells),
                     'rank': computed_rank, 'kernel_dimension': len(cells) - computed_rank,
                     'family': family, 'fibers': fibers, 'line_pairs': pairs,
                     'restrictions_order_x_y_z_u_w': restrictions,
                     'margin_compatibility_order_1_alpha_rho_alphaS_rhoS': condition,
                     'source_contexts': sorted(contexts[cells]), 'contexts_after_t1_second_pair_filter': viable,
                     'source_phase_instances': instances[cells],
                     'forced_alignment_if_all_circuit_columns_tight': forced,
                     'exact_alignment_template_plans': sorted(exact_plans),
                     'contained_in_alignment_template_plans': sorted(containing_plans),
                     'pure_cube_excluded': family == 'cube',
                     'exclusion_reference': ('SP51/TP50' if family == 'cube' and not viable
                                             else 'PC62/PC63' if family == 'cube' else None)})
    families = Counter(row['family'] for row in rows)
    remaining = [row for row in rows if not row['pure_cube_excluded']]
    nontrivial = [row for row in remaining if row['kernel_dimension']]
    summary = {'families': dict(sorted(families.items())),
               'remaining_after_pure_cube': len(remaining),
               'remaining_nontrivial_kernels': len(nontrivial),
               'remaining_nontrivial_alignment_compatible':
                   [row['source_index'] for row in nontrivial if row['contained_in_alignment_template_plans']],
               'direct_alignment_mixed': {plan: [row['source_index'] for row in rows if plan in row['forced_alignment_if_all_circuit_columns_tight']]
                                          for plan in ('H0', 'H1')},
               'line_alignment_compatible': [row['source_index'] for row in rows if row['family'] == 'line' and row['contained_in_alignment_template_plans']],
               'exact_alignment_template_indices': {plan: sorted({i for row in aligned if row['plan'] == plan for i in row['source_indices']})
                                                     for plan in ('H0', 'H1')}}
    result = {'status': 'EXACT_STRUCTURAL_INVENTORY_NOT_A_FEASIBILITY_CLASSIFICATION',
              'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
              'ck51_sha256': hashlib.sha256(CK.read_bytes()).hexdigest(),
              'summary': summary, 'alignment_order_strata': aligned, 'supports': rows,
              'elapsed_seconds': time.monotonic() - started}
    args.output.write_text(json.dumps(result, indent=2, default=str) + '\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()

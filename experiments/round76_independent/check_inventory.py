"""Independently reconstruct all158 SC51 supports with independent columns."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import signal
import time

from .linear import dot, primitive, rank, serialize, transpose, matmul, identity
from .model import margin_matrix, margin_map, dual_map, LOW_TRIANGLE, HIGH_TRIANGLE

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT/'experiments/round51/soft_orders.json'
ARCHIVE = ROOT/'experiments/round64_review/inventory.json'
HERE = Path(__file__).resolve().parent


def canonical(cells):
    return tuple(sorted((kind, tuple(cell)) for kind, cell in cells))


def reconstruct_contexts(source):
    contexts = defaultdict(set)
    instances = Counter()
    for row in source['orders']:
        context = tuple(row[k] for k in ('epsilon_h', 'L_h', 't_order', 'ab_order'))
        for weak_order in row['weak_orders']:
            position = {tuple(event): 2*i for i, block in enumerate(weak_order) for event in block}
            for phase in range(-1, 2*len(weak_order)):
                for triangle in (LOW_TRIANGLE, HIGH_TRIANGLE):
                    cells = []
                    for j,k in triangle:
                        for i in (0,1):
                            if (i == 0 and phase <= position['c',j,k]) or (i == 1 and phase >= position['c',j,k]):
                                cells.append(('cube',(i,j,k)))
                    for mark in (0,1):
                        if phase <= position['l',0,mark]:
                            cells.append(('line',(0,mark)))
                        if position['l',0,mark] <= phase <= position['l',1,mark]:
                            cells.append(('line',(1,mark)))
                        if phase >= position['l',1,mark]:
                            cells.append(('line',(2,mark)))
                    key = canonical(cells)
                    contexts[key].add(context)
                    instances[key] += 1
    assert sum(instances.values()) == 7800
    return contexts, instances


def verify():
    source = json.loads(SOURCE.read_text())
    archive = {row['source_index']:row for row in json.loads(ARCHIVE.read_text())['supports']}
    contexts, instances = reconstruct_contexts(source)
    assert len(contexts) == len(source['supports']) == 222
    records = []
    rhs_map = [[F(2),0,0,0,0], [F(1),0,0,0,0], [0,F(2),0,0,0],
               [0,0,0,0,F(2)], [0,0,0,F(1),0], [0,0,F(4),0,0]]
    for index, source_row in enumerate(source['supports']):
        cells = canonical(source_row['cells'])
        a = margin_matrix(2,cells)
        computed_rank = rank(a)
        if computed_rank != len(cells):
            continue
        assert len(cells) in (5,6)
        family = 'independent_'+str(computed_rank)
        assert family == archive[index]['family']
        assert computed_rank == source_row['rank'] == archive[index]['rank']
        mass_map, mass_kernel, compatibility = margin_map(2,cells)
        assert not mass_kernel and len(compatibility) == 6-computed_rank
        dual_base, dual_kernel = dual_map(cells)
        assert len(dual_kernel) == 6-computed_rank
        assert matmul(transpose(a), dual_base) == identity(len(cells))
        conditions = [primitive([dot(row,col) for col in transpose(rhs_map)]) for row in compatibility]
        assert conditions == [tuple(row) for row in archive[index]['margin_compatibility_order_1_alpha_rho_alphaS_rhoS']]
        fibers = sorted({(ix[1],ix[2]) for kind,ix in cells if kind == 'cube'})
        assert tuple(fibers) in (LOW_TRIANGLE, tuple(sorted(LOW_TRIANGLE)), HIGH_TRIANGLE, tuple(sorted(HIGH_TRIANGLE)))
        cube = {ix for kind,ix in cells if kind == 'cube'}
        line = {ix for kind,ix in cells if kind == 'line'}
        full_fibers = [(j,k) for j,k in fibers if (0,j,k) in cube and (1,j,k) in cube]
        line_pairs = [(n,L) for n,L in line if (n+1,L) in line]
        assert len(full_fibers)+len(line_pairs) == len(cells)-5
        viable = sorted(c for c in contexts[cells] if c[2] != 0 or c[:2] not in ((0,1),(1,0)))
        assert viable == [tuple(c) for c in archive[index]['contexts_after_t1_second_pair_filter']]
        excluded = bool(conditions and conditions[0] in ((0,0,1,0,0),(1,0,-1,0,0)))
        records.append(dict(source_index=index, family=family, cells=cells, matrix=a,
                            mass_map=mass_map, compatibility_covectors=compatibility,
                            profile_compatibility=conditions, dual_base_map=dual_base,
                            dual_kernel=dual_kernel, full_fibers=full_fibers, line_pairs=line_pairs,
                            contexts=viable, phase_instances=instances[cells],
                            violates_eight_positive_categories=excluded))
    counts=Counter(row['family'] for row in records)
    assert counts == {'independent_5':55,'independent_6':103}
    excluded=[row['source_index'] for row in records if row['violates_eight_positive_categories']]
    assert excluded == [0,14,15,29]
    return dict(status='PASS', scope='Exact matrix/dual inventory; four margin contradictions only; no stationarity or CP existence inferred',
                summary=dict(counts=counts, supports=len(records), margin_contradictions=excluded,
                             remaining_support_labels=154,
                             rank6_cube_split=sum(bool(r['full_fibers']) for r in records if r['family']=='independent_6'),
                             rank6_line_split=sum(bool(r['line_pairs']) for r in records if r['family']=='independent_6')),
                input_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
                archive_sha256=hashlib.sha256(ARCHIVE.read_bytes()).hexdigest(), records=records)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=HERE/'inventory_verification.json')
    args=parser.parse_args()
    signal.alarm(540)
    started=time.monotonic()
    result=verify()
    result['elapsed_seconds']=time.monotonic()-started
    result['code_sha256']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (HERE/'check_inventory.py',HERE/'model.py',HERE/'linear.py')}
    output=args.output
    if output.is_dir() or not output.suffix:
        output=output/'inventory_verification.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(serialize(result),indent=2)+'\n')
    print(json.dumps(serialize({k:v for k,v in result.items() if k!='records'}),indent=2))


if __name__=='__main__':
    main()

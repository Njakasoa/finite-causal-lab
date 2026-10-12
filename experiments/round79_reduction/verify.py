"""Exact local circuit and pencil-reduction identities for SC51 113/161/164/165.

One standard-library calculation; no historical executable is imported.
The analytic degree bound is in proof.md, not inferred from a population grid.
"""
import argparse
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import signal
import time
import traceback

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCES = (
    "proofs/cp_transport_connectivity.md",
    "proofs/single_pair_support_reduction.md",
    "proofs/single_pair_soft_catalogue.md",
    "proofs/mixed_full_stationarity_reconstruction.md",
    "experiments/round39_central/phase_tables.py",
    "experiments/round51/soft_orders.json",
    "experiments/round64_review/inventory.json",
    "experiments/round76_independent/model.py",
    "experiments/round76_independent/reduction.md",
)
RAW = (
    (0, 0, 0, 0, 0), (1, 0, 0, 0, 0),
    (0, 1, 0, 0, 0), (0, 1, 1, 0, 0),
    (0, 0, 0, 0, 0), (0, 0, 0, 1, 0),
    (0, 0, 0, 0, 0), (0, 0, 0, 0, 1),
)
ALL_CELLS = tuple(("cube", ix) for ix in product((0, 1), repeat=3)) + tuple(
    ("line", ix) for ix in product(range(3), (0, 1)))
TARGETS = {
    113: dict(normal=(0, 1, 0, 0, 0), y=(0, 0, 0, 0),
              plus=(("cube", (0, 0, 0)), ("line", (1, 0))),
              minus=(("cube", (1, 0, 0)), ("line", (0, 0)))),
    161: dict(normal=(-1, 1, 1, 1, -1), y=(1, -1, -1, 1),
              plus=(("cube", (0, 1, 1)), ("line", (2, 1))),
              minus=(("cube", (1, 1, 1)), ("line", (1, 1)))),
    164: dict(normal=(0, 1, 0, 0, -1), y=(0, 0, 0, 1),
              plus=(("cube", (0, 0, 1)), ("line", (1, 0))),
              minus=(("cube", (1, 0, 1)), ("line", (0, 0)))),
    165: dict(normal=(0, 1, 0, 0, -1), y=(0, 0, 0, 1),
              plus=(("cube", (0, 0, 1)), ("line", (1, 0))),
              minus=(("cube", (1, 0, 1)), ("line", (0, 0)))),
}
# (epsilon_h, L_h, singleton in line 1-L_h), from the six SP51 motifs.
HARD_MOTIFS = ((0, 0, 0), (0, 1, 1), (1, 0, 1),
               (1, 1, 2), (1, 0, 0), (0, 1, 2))


def transpose(a):
    return [list(row) for row in zip(*a)]


def multiply(a, b):
    return [[sum(F(x)*F(y) for x, y in zip(row, col))
             for col in transpose(b)] for row in a]


def vector(a, x):
    return [sum(F(u)*F(v) for u, v in zip(row, x)) for row in a]


def outer(x, y):
    return [[F(u)*F(v) for v in y] for u in x]


def identity(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def zero(n, m):
    return [[F(0)]*m for _ in range(n)]


def rref(a, coefficient_columns=None):
    a = [list(map(F, row)) for row in a]
    columns = len(a[0]) if coefficient_columns is None else coefficient_columns
    pivots = []
    rank = 0
    for j in range(columns):
        pivot = next((i for i in range(rank, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        scale = a[rank][j]
        a[rank] = [x/scale for x in a[rank]]
        for i in range(len(a)):
            if i != rank and a[i][j]:
                scale = a[i][j]
                a[i] = [x-scale*y for x, y in zip(a[i], a[rank])]
        pivots.append(j)
        rank += 1
        if rank == len(a):
            break
    return a, pivots


def nullspace(a):
    reduced, pivots = rref(a)
    free = [j for j in range(len(a[0])) if j not in pivots]
    result = []
    for j in free:
        v = [F(0)]*len(a[0])
        v[j] = F(1)
        for i, pivot in enumerate(pivots):
            v[pivot] = -reduced[i][j]
        assert not any(vector(a, v))
        result.append(v)
    return result


def rank(a):
    return len(rref(a)[1])


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(k): encode(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(v) for v in value]
    return value


def counts(layer, cell):
    kind, ix = cell
    if kind == "cube":
        i, j, k = ix
        categories = (i, 2+j, 4+k) if layer == 1 else (j, 2+i, 6+k)
    else:
        n, mark = ix
        offset, singleton = (0, 6) if layer == 1 else (2, 4)
        categories = (offset+1,)*n + (offset,)*(2-n) + (singleton+mark,)
    result = [0]*8
    for category in categories:
        result[category] += 1
    assert sum(result) == 3
    return result


def column(layer, cell):
    kind, ix = cell
    if kind == "cube":
        i, j, k = ix
        return (1, 0, i, j, 0, k) if layer == 1 else (1, 0, j, k, 0, i)
    n, mark = ix
    return (0, 1, n, 0, mark, 0) if layer == 1 else (0, 1, 0, 0, mark, n)


def raw_row(layer, cell):
    kind, ix = cell
    if kind == "cube":
        i, j, k = ix
        return (i, 1, j, k, 0) if layer == 1 else (j, 1, i, 0, k)
    n, mark = ix
    return (n, 0, 0, 0, mark) if layer == 1 else (0, 2, n, mark, 0)


def cost_matrix(layer, cells, direction):
    result = zero(5, 5)
    for cell, d in zip(cells, direction):
        row = raw_row(layer, cell)
        assert vector(transpose(RAW), counts(layer, cell)) == list(row)
        for i, j in product(range(5), repeat=2):
            result[i][j] += d*row[i]*row[j]
    return result


def energy_variation(layer, cells, direction):
    result = zero(8, 8)
    incidence = [counts(layer, cell) for cell in cells]
    assert not any(vector(transpose(incidence), direction))
    for count, d in zip(incidence, direction):
        for i, j in product(range(8), repeat=2):
            result[i][j] += d*(3*count[i]*(i == j)-count[i]*count[j])
    gauges = ((1, 1, 1, 1, 0, 0, 0, 0),
              (0, 0, 0, 0, 1, 1, 1, 1),
              (0, 0, 1, 1, 0, 0, 1, 1))
    assert all(not any(vector(result, gauge)) for gauge in gauges)
    compressed = multiply(transpose(RAW), multiply(result, RAW))
    expected = cost_matrix(layer, cells, direction)
    assert compressed == [[-x for x in row] for row in expected]
    return result


def affine_mass_map(layer, cells, direction, anchor):
    a = transpose([column(layer, cell) for cell in cells])
    table, pivots = rref([row+unit for row, unit in zip(a, identity(6))], len(cells))
    assert len(pivots) == 6 and len(nullspace(a)) == 1
    result = zero(len(cells), 6)
    for i, pivot in enumerate(pivots):
        result[pivot] = table[i][len(cells):]
    assert multiply(a, result) == identity(6)
    assert direction[anchor] == 1
    anchor_row = result[anchor][:]
    result = [[value-d*shift for value, shift in zip(row, anchor_row)]
              for row, d in zip(result, direction)]
    assert result[anchor] == [F(0)]*6
    assert multiply(a, result) == identity(6)
    assert not any(vector(a, direction))
    assert set(direction) <= {F(-1), F(0), F(1)}
    assert 1 in direction and -1 in direction
    return result


def whole_dual_check(layer, cells, direction):
    a = [counts(layer, cell) for cell in cells]
    table, pivots = rref([row+unit for row, unit in zip(a, identity(7))], 8)
    assert len(pivots) == 6 and len(nullspace(a)) == 2
    particular = zero(8, 7)
    for i, pivot in enumerate(pivots):
        particular[pivot] = table[i][8:]
    projected = multiply(a, particular)
    residual = [[F(i == j)-projected[i][j] for j in range(7)] for i in range(7)]
    nonzero = next(i for i, d in enumerate(direction) if d)
    residual_multipliers = []
    for row in residual:
        multiplier = row[nonzero]/direction[nonzero]
        assert row == [multiplier*d for d in direction]
        residual_multipliers.append(multiplier)
    # These two price gauges vanish on ALL fourteen columns of the layer.
    gamma = (1, 1, 1, 1, -2, -2, -2, -2)
    type_gauge = tuple(3*(i % 4 >= 2)-layer for i in range(8))
    assert rank([gamma, type_gauge]) == 2
    all_incidence = [counts(layer, cell) for cell in ALL_CELLS]
    assert not any(vector(all_incidence, gamma))
    assert not any(vector(all_incidence, type_gauge))
    return dict(rank=6, declared_equalities=7, allowed_columns=14,
                free_price_dimensions=2, free_prices_are_global_gauges=True,
                particular_price_map=particular,
                residual_is_circuit_times=residual_multipliers)


def check():
    started = time.monotonic()
    catalogue = json.loads((ROOT/"experiments/round51/soft_orders.json").read_text())["supports"]
    inventory = json.loads((ROOT/"experiments/round64_review/inventory.json").read_text())["supports"]
    inventory = {row["source_index"]: row for row in inventory}
    soft = []
    hard = []
    flat = []
    embeddings = {}
    for index, spec in TARGETS.items():
        source = catalogue[index]
        cells = tuple((kind, tuple(ix)) for kind, ix in source["cells"])
        assert source["cells"] == inventory[index]["cells"]
        assert source["rank"] == inventory[index]["rank"] == 6
        assert len(source["kernel"]) == inventory[index]["kernel_dimension"] == 1
        assert inventory[index]["family"] == "mixed"
        assert inventory[index]["restrictions_order_x_y_z_u_w"] == [list(spec["normal"])]
        direction = [F(int(cell in spec["plus"])-int(cell in spec["minus"])) for cell in cells]
        assert sum(bool(d) for d in direction) == 4
        saved = list(map(F, source["kernel"][0]))
        ix = next(i for i, d in enumerate(direction) if d)
        assert saved == [saved[ix]/direction[ix]*d for d in direction]
        n = spec["normal"]
        ez = (0, 0, 1, 0, 0)
        expected = [[ez[i]*n[j]+n[i]*ez[j] for j in range(5)] for i in range(5)]
        actual = cost_matrix(2, cells, direction)
        assert actual == expected
        energy_variation(2, cells, direction)
        embedding = [list(row) for row in ((1, 0, 0, 0), spec["y"],
                     (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))]
        embeddings[index] = embedding
        assert rank(embedding) == 4
        assert not any(vector(transpose(embedding), n))
        assert multiply(transpose(embedding), multiply(actual, embedding)) == zero(4, 4)
        # E_s L = n (z-coordinate of L); physical D_s = -(h/3) E_s.
        assert multiply(actual, embedding) == outer(n, embedding[2])
        anchor = cells.index(spec["plus"][1])
        mass_map = affine_mass_map(2, cells, direction, anchor)
        dual = whole_dual_check(2, cells, direction)
        soft.append(dict(index=index, cells=cells, direction=direction, normal=n,
                         raw_cost_cycle_matrix=actual, identity="2*z*(n dot p)",
                         embedding=embedding, normal_energy_coefficient="-(h/3)*z",
                         normalized_tau_anchor=spec["plus"][1], affine_mass_map=mass_map,
                         zero_mass_cells_remain_declared=True, dual=dual))
    for motif in HARD_MOTIFS:
        eh, lh, other = motif
        cells = tuple(("cube", ix) for ix in ((1, 0, 0), (0, 1, 0),
                       (0, 0, 1), (0, 1, 1))) + (
            ("line", (eh, lh)), ("line", (eh+1, lh)), ("line", (other, 1-lh)))
        direction = list(map(F, (1, -1, -1, 1, 1, -1, 0)))
        matrix = cost_matrix(1, cells, direction)
        expected = zero(5, 5)
        expected[0][0] = -2*eh
        expected[0][1] = expected[1][0] = 1
        expected[2][3] = expected[3][2] = 1
        expected[0][4] = expected[4][0] = -lh
        assert matrix == expected
        energy_variation(1, cells, direction)
        mass_map = affine_mass_map(1, cells, direction, 3)
        dual = whole_dual_check(1, cells, direction)
        hard.append(dict(motif=motif, cells=cells, direction=direction,
                         raw_cost_cycle_matrix=matrix, affine_mass_map=mass_map, dual=dual))
        for index, embedding in embeddings.items():
            compressed = multiply(transpose(embedding), multiply(matrix, embedding))
            kernel = nullspace(compressed)
            physical_kernel = [vector(embedding, v) for v in kernel]
            if index == 161:
                assert all(v[2] == v[3] == v[0] for v in physical_kernel)
                obstruction = "u=z=x contradicts x>max(z,u)>0"
            else:
                assert all(v[2] == v[3] == 0 for v in physical_kernel)
                obstruction = "u=z=0 contradicts z,u>0"
            flat.append(dict(index=index, hard_motif=motif, compressed_rank=rank(compressed),
                             physical_kernel=physical_kernel, strict_obstruction=obstruction))
    return dict(status="PASS_EXACT_FOUR_SOFT_CIRCUITS_AND_CONDITIONAL_REDUCTION",
                arithmetic="Python standard library / Fraction; symbolic quadratic coefficient matrices",
                soft_circuits=soft, hard_motifs=hard, flat_obstructions=flat,
                summary=dict(soft_circuits=4, hard_motifs=6, flat_compressions=24,
                             marginal_rank_per_layer=6, masses_per_layer=7,
                             all_allowed_costs_per_layer=14, free_prices_per_layer=2,
                             physical_dimension_before=5, physical_dimension_after=4,
                             conditional_secular_degree_upper_bound=6,
                             no_population_grid=True, no_new_optimum_claimed=True),
                source_sha256={name: sha256((ROOT/name).read_bytes()).hexdigest() for name in SOURCES},
                code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                analytic_proof="experiments/round79_reduction/proof.md",
                scope="Fixed canonical CP profile, eight positive populations, c,h>0, strict hard1000, one authentic hard pair, soft support 113/161/164/165, all declared equalities retained. Conditional degree bound; no new existence, optimality, global bound or priority claim.",
                elapsed_seconds=time.monotonic()-started)


def alarm_handler(signum, frame):
    raise TimeoutError("single exact local verification exceeded 540 seconds")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=HERE/"verification.json")
    args = parser.parse_args()
    output = args.output
    if output.is_dir() or not output.suffix:
        output = output/"verification.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    signal.signal(signal.SIGALRM, alarm_handler)
    signal.alarm(540)
    try:
        document = check()
        output.write_text(json.dumps(encode(document), indent=2, sort_keys=True)+"\n")
    except BaseException as error:
        failure = dict(status="ERROR_PRESERVED", error_type=type(error).__name__,
                       message=str(error), traceback=traceback.format_exc(),
                       code_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
        output.with_name("error.json").write_text(json.dumps(failure, indent=2)+"\n")
        raise
    finally:
        signal.alarm(0)
    print(json.dumps({key: document[key] for key in ("status", "summary", "elapsed_seconds")}, indent=2))


if __name__ == "__main__":
    main()

"""Exact polynomial identities for EE57; no historical checker imports."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import signal
import time

HERE = Path(__file__).resolve().parent
COLS = (
    (0, 0, 1, 1, 1, 1, 0, 0),
    (1, 0, 0, 1, 1, 0, 0, 1),
    (0, 2, 0, 0, 0, 0, 0, 2),
    (0, 2, 0, 0, 0, 0, 1, 1),
    (0, 0, 1, 1, 0, 2, 0, 0),
    (0, 1, 1, 0, 1, 0, 1, 0),
    (1, 1, 0, 0, 0, 0, 2, 0),
)
DIRECTION = (2, -1, 1, -1, -1, -1, 1)
# Coordinate order x,z,u,w,y; h=(0,x,y,y+z;0,u,0,w).
H = ((0, 0, 0, 0, 0), (1, 0, 0, 0, 0),
     (0, 0, 0, 0, 1), (0, 1, 0, 0, 1),
     (0, 0, 0, 0, 0), (0, 0, 1, 0, 0),
     (0, 0, 0, 0, 0), (0, 0, 0, 1, 0))


def rank(matrix):
    a = [list(map(F, row)) for row in matrix]
    r = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        divisor = a[r][j]
        a[r] = [v / divisor for v in a[r]]
        for i in range(r + 1, len(a)):
            factor = a[i][j]
            a[i] = [v - factor * w for v, w in zip(a[i], a[r])]
        r += 1
    return r


def add(*terms):
    out = {}
    for scale, polynomial in terms:
        for monomial, value in polynomial.items():
            out[monomial] = out.get(monomial, 0) + scale * value
    return {m: v for m, v in out.items() if v}


def multiply(a, b):
    out = {}
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            monomial = tuple(sorted((i, j)))
            out[monomial] = out.get(monomial, 0) + x * y
    return {m: v for m, v in out.items() if v}


def cost(column):
    linear = tuple(sum(c * h[j] for c, h in zip(column, H)) for j in range(5))
    return multiply(linear, linear)


def exchange(first, second, unmarked):
    marked = unmarked + 1
    assert first[marked] and second[unmarked]
    a, b = list(first), list(second)
    a[marked] -= 1
    a[unmarked] += 1
    b[unmarked] -= 1
    b[marked] += 1
    return tuple(a), tuple(b)


def verify():
    group = [v for v in product(range(3), repeat=4) if sum(v) == 2]
    omega = {a + b for a, b in product(group, repeat=2)
             if a[2] + a[3] + b[2] + b[3] == 2}
    assert len(omega) == 34 and set(COLS) <= omega
    assert rank(list(zip(*COLS))) == 6 and all(DIRECTION)
    assert all(sum(d * c[i] for d, c in zip(DIRECTION, COLS)) == 0
               for i in range(8))
    moment = [[sum(d * c[i] * c[j] for d, c in zip(DIRECTION, COLS))
               for j in range(8)] for i in range(8)]
    assert rank(moment) == 5
    x, z, u, w, y = [tuple(int(i == j) for i in range(5)) for j in range(5)]
    def linear(*terms):
        return tuple(sum(s * v[i] for s, v in terms) for i in range(5))
    identities = [
        (2, 6, 6, add((-2, multiply(w, linear((1, x), (1, w))))), "-2w(x+w)"),
        (2, 1, 0, add((2, multiply(x, linear((1, y), (1, z), (-1, x), (-1, w))))), "2x(y+z-x-w)"),
        (4, 5, 4, add((2, multiply(u, linear((1, x), (-1, y), (-1, z), (-1, u))))), "2u(x-y-z-u)"),
        (4, 1, 4, add((2, multiply(u, linear((1, w), (-1, y), (-1, u))))), "2u(w-y-u)"),
    ]
    records = []
    for i, j, category, expected, formula in identities:
        a, b = exchange(COLS[i], COLS[j], category)
        assert a in omega and b in omega
        assert all(a[t] + b[t] == COLS[i][t] + COLS[j][t] for t in range(8))
        actual = add((1, cost(a)), (1, cost(b)), (-1, cost(COLS[i])), (-1, cost(COLS[j])))
        assert actual == expected
        records.append(dict(first=i, second=j, unmarked_category=category,
                            new_columns=[a, b], cost_change=formula))
    outside = (1, 1, 0, 0, 0, 0, 1, 1)
    assert records[0]["new_columns"] == [COLS[3], outside] and outside not in COLS
    circuit = add(*[(d, cost(c)) for d, c in zip(DIRECTION, COLS)])
    restricted = {m: v for m, v in circuit.items() if 3 not in m}
    expected = add((2, multiply(y, linear((1, y), (1, z), (-1, x)))),
                   (-2, multiply(u, u)))
    assert restricted == expected

    # Homogeneous range bounds in a=min(x,z)>=0, b=|x-z|>=0.
    # Each row lists A-values and lower/upper bounds on TWO A-values.
    cases_a = [
        ([(0, 0), (1, 1), (0, 0), (1, 0)], (0, 0), (2, 2)),
        ([(0, 0), (1, 0), (0, 0), (1, 1)], (0, 0), (2, 2)),
        ([(0, 0), (1, 1), (0, 1), (1, 1)], (0, 0), (2, 2)),
        ([(0, 0), (1, 0), (0, -1), (1, 0)], (0, -2), (2, 0)),
    ]
    checks_a = checks_b = 0
    conditional_layers = {}
    for mode in (2, 3):
        for marked in (2, 3):
            for other in product(range(4), repeat=3):
                cats = list(other)
                cats.insert(mode, marked)
                layer = sum(cat >= 2 for cat in cats)
                conditional_layers[layer] = conditional_layers.get(layer, 0) + 1
                for values, lower, upper in cases_a:
                    total = tuple(values[cats[0]][i] + values[cats[1]][i] for i in range(2))
                    assert all(total[i] >= lower[i] for i in range(2))
                    assert all(upper[i] >= total[i] for i in range(2))
                    assert tuple(upper[i] - lower[i] for i in range(2)) == (2, 2)
                    checks_a += 1
                # Case B, after division by u>0.
                values_a, values_b = (0, 0, -1, -1), (0, 1, 0, 0)
                total = sum((values_a if t < 2 else values_b)[cat]
                            for t, cat in enumerate(cats) if t != mode)
                other_b = cats[5 - mode]
                indicator = int(other_b >= 2) + int(other_b == 1)
                assert indicator in (0, 1) and total == -(layer - 1) + indicator
                checks_b += 1
    assert conditional_layers == {1: 32, 2: 96, 3: 96, 4: 32}
    return dict(status="PASS_EXACT_IDENTITIES_EE57",omega2_size=len(omega),
                column_rank=6,moment_rank=5,exchanges=records,
                forced_additional_tight_column=outside,
                circuit_at_w_zero="2[y(y+z-x)-u^2]",
                conditional_patterns_by_layer=conditional_layers,
                range_checks_case_A=checks_a,range_checks_case_B=checks_b,
                scope="Polynomial and range identities; universal conclusion also uses analytic CO and stationarity.")


def main():
    signal.alarm(540)
    parser = ArgumentParser()
    parser.add_argument("--output", type=Path, default=HERE / "exchange_verification.json")
    args = parser.parse_args()
    started = time.monotonic()
    out = verify()
    out["elapsed_seconds"] = time.monotonic() - started
    args.output.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out))


if __name__ == "__main__":
    main()

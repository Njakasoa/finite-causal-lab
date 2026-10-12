"""Bounded audit of existing witnesses and exact complemented D6, no search.

Imports only the new round78 exact arithmetic, no historical executable.
An unmatched bounded inventory never proves nonexistence.
"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import json
import signal
import time
import argparse
from verify_bridge import (ROOT, HERE, Element, counts, ALL_CELLS, SOFT, HARD,
                           encode_cells, interval)


def transformed_cp_seed():
    """Actual integer seed for the complemented profile, q=138, plus45."""
    pops = ((3, 3, 1, 9), (3, 3, 1, 9), (2, 4, 2, 8))
    reports = []
    for quotient, increment in ((138, False), (45, True)):
        by_mode = []
        for mode, ns in enumerate(pops):
            vertices = []
            for cat, n in enumerate(ns):
                if increment:
                    low, total = (10 if cat < 2 else 3), 45
                else:
                    low = ((2*quotient-10)//9 if cat < 2 else (quotient-5)//15)+cat % 2
                    total = quotient+int(cat >= 2)
                vertices.extend(((mode, cat, i), low, total-low) for i in range(n))
            by_mode.append(vertices)
        observed = Counter()
        size = 0
        for layer in (1, 2):
            totals = [sum(v[layer] for v in vertices) for vertices in by_mode]
            assert len(set(totals)) == 1
            special = [sum(v[layer] for v in vertices if (v[0][1] >= 2) == (layer == 1))
                       for vertices in by_mode]
            assert sum(special) == totals[0]
            slots = [mode for mode, n in enumerate(special) for _ in range(n)]
            assignment = []
            for mode, vertices in enumerate(by_mode):
                sp = iter([v for v, low, high in vertices if (v[1] >= 2) == (layer == 1)
                           for _ in range(low if layer == 1 else high)])
                norm = iter([v for v, low, high in vertices if (v[1] >= 2) != (layer == 1)
                             for _ in range(low if layer == 1 else high)])
                assignment.append([next(sp) if mode == key else next(norm) for key in slots])
            for i in range(totals[0]):
                edge = [assignment[mode][i] for mode in range(3)]
                assert sum(v[1] >= 2 for v in edge) == layer
                observed.update((layer, v) for v in edge)
                size += 1
        for vertices in by_mode:
            for v, d1, d2 in vertices:
                assert observed[1, v] == d1 and observed[2, v] == d2
                assert min(d1, d2) >= 0
        reports.append(dict(quotient=quotient, is_increment=increment, integer_cells=size))
    residues = [q for q in range(90) if (4*q-30) % 18 == 0 and (2*q-36) % 30 == 0]
    assert residues == [3, 48]
    return dict(residue=3, period=45, tensors=reports)


def complement_check(base):
    theta_lo, theta_hi = map(F, base["isolating_interval"])
    swap = (1, 0, 3, 2, 5, 4, 7, 6)
    potential = [-Element(list(map(F, base["physical_potential"][i]))) for i in swap]
    duals = {layer: [Element(list(map(F, base["dual_prices"][str(layer)][i]))) for i in swap]
             for layer in (1, 2)}
    weights = (6, 6, 2, 18, 2, 4, 2, 8)
    charges = (F(-5, 9), F(4, 9), F(-13, 15), F(2, 15))*2
    margins = {(layer, i): Element(0) for layer in (1, 2) for i in range(8)}
    stationarity = [Element(0) for _ in range(8)]
    supports = {1: set(), 2: set()}
    masses = []
    for row in base["masses"]:
        layer = row["layer"]
        kind, ix = row["cell"]
        if kind == "cube":
            cell = (kind, tuple(1-i for i in ix))
        else:
            cell = (kind, (2-ix[0], 1-ix[1]))
        mass = Element(list(map(F, row["mass"])))
        assert interval(mass.p, theta_lo, theta_hi)[0] > 0
        supports[layer].add(cell)
        cnt = counts(layer, cell)
        total = sum(n*p for n, p in zip(cnt, potential))
        for i, n in enumerate(cnt):
            margins[layer, i] += mass*n
            stationarity[i] += mass*n*(3*potential[i]-total)
        masses.append(dict(layer=layer, cell=encode_cells([cell])[0]))
    for layer, i in margins:
        lower = F(2, 9) if i % 4 < 2 else F(1, 15)
        assert margins[layer, i] == weights[i]*(lower if layer == 1 else 1-lower)
    assert all(stationarity[i] == weights[i]*charges[i] for i in range(8))
    for layer in (1, 2):
        for cell in ALL_CELLS:
            cnt = counts(layer, cell)
            total = sum(n*p for n, p in zip(cnt, potential))
            slack = total*total-sum(n*d for n, d in zip(cnt, duals[layer]))
            if cell in supports[layer]:
                assert not slack
            else:
                assert interval(slack.p, theta_lo, theta_hi)[0] > 0
    source = json.loads((ROOT/"experiments/round51/soft_orders.json").read_text())["supports"]
    canonical_soft = sorted(supports[2])
    soft161 = sorted((kind, tuple(ix)) for kind, ix in source[161]["cells"])
    assert canonical_soft == soft161
    x = potential[1]-potential[0]
    y = potential[2]-potential[0]-potential[6]+potential[4]
    z = potential[3]-potential[2]
    u = potential[5]-potential[4]
    w = potential[7]-potential[6]
    assert y-x+z+u-w == 0
    assert x*y+z*u-x*x != 0  # hard1000 with pair(1,0) is NOT satisfied.
    assert x*(y-x+z+u)-z*u == 0  # the transported hard1110 equation.
    assert {ix for kind, ix in supports[1] if kind == "cube"} == {
        (0, 1, 1), (1, 0, 0), (1, 0, 1), (1, 1, 0)}
    E = sum(n*d*p for n, d, p in zip(weights, charges, potential))
    assert E == Element(list(map(F, base["energy"])))
    return dict(status="PASS_CP_H1_SOFT161_WITH_HARD1110_ONLY",
                profile=[6, 10, 3, 9, -1], energy_degree=6,
                soft_index=161, hard_motif="1110", hard1000_context_satisfied=False,
                fully_exposed_hard=encode_cells(sorted(supports[1])),
                fully_exposed_soft=encode_cells(canonical_soft), cp=transformed_cp_seed(),
                interpretation="The complement realizes the soft support161 under hard1110; it does not solve the remaining161/hard1000 obligation.")


def bounded_existing_witnesses():
    names = (
        "experiments/round29_canonical/certificate.json",
        "experiments/round30_central/certificate.json",
        "experiments/round31_contrasts/certificate.json",
        "experiments/round32_interior/certificate.json",
        "experiments/round33_order/certificate.json",
        "experiments/round38/central_counterexample.json",
        "experiments/round38/strict_central_counterexample.json")
    entries = []
    for name in names:
        data = json.loads((ROOT/name).read_text())
        for index, case in enumerate(data.get("cases", [data])):
            p = list(map(F, case["potential"]))
            for mirror in (False, True):
                q = [p[i] for i in (2, 3, 0, 1, 6, 7, 4, 5)] if mirror else p
                x, y, z, u, w = (q[1]-q[0], q[2]-q[0]-q[6]+q[4],
                                  q[3]-q[2], q[5]-q[4], q[7]-q[6])
                strict = min(x, z, u, w) > 0 and x > max(z, u)
                hard_circuits = [(eh, lh) for eh, lh in product((0, 1), repeat=2)
                                 if x*y+z*u-eh*x*x-lh*x*w == 0]
                possible = []
                if strict:
                    if y == 0 and (0, 1) in hard_circuits:
                        possible.append(113)
                    if y-x+z+u-w == 0 and (1, 0) in hard_circuits:
                        possible.append(161)
                    if y == w and (1, 0) in hard_circuits:
                        possible.extend((164, 165))
                assert not possible
                entries.append(dict(source=name, source_case=index, type_mirror=mirror,
                                    contrasts=list(map(str, (x, y, z, u, w))),
                                    hard_strict=strict, hard1000_pairs=hard_circuits,
                                    possible_remaining_indices=possible))
    assert len(entries) == 18
    return dict(status="BOUNDED_NECESSARY_CONDITION_AUDIT_ONLY",
                existing_records=9, oriented_records=18, entries=entries,
                source_sha256={name: sha256((ROOT/name).read_bytes()).hexdigest() for name in names},
                limitation="Only nine named historical witnesses are checked. No general absence or exhaustive repository census is inferred.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=HERE/"verification.json",
                        help="Principal exact certificate to audit; defaults to the canonical local JSON.")
    parser.add_argument("--output", type=Path, default=HERE/"history_verification.json",
                        help="JSON output file or output directory; defaults to the canonical local JSON.")
    args = parser.parse_args()
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError("540 seconds")))
    signal.alarm(540)
    started = time.monotonic()
    base = json.loads(args.input.read_text())
    result = dict(status="PASS_EXACT_COMPLEMENT_AND_BOUNDED_HISTORY",
                  complemented_D6=complement_check(base),
                  historical_inventory=bounded_existing_witnesses(),
                  excluded_out_of_horizon=["NS58:T5", "O59:T5"],
                  elapsed_seconds=time.monotonic()-started)
    output = args.output
    if output.is_dir() or (not output.exists() and not output.suffix):
        output = output/"history_verification.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({"status": result["status"], "complement": result["complemented_D6"]["status"],
                      "historical_records": result["historical_inventory"]["existing_records"],
                      "elapsed_seconds": result["elapsed_seconds"]}, indent=2))

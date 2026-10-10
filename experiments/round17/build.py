"""Exact binary odd-horizon orbit constructions; bounded, standard library only."""

import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
import json
from math import comb
from pathlib import Path
import platform
import signal
import time

HORIZONS = (3, 5, 7, 9)


def layer(degrees, mass):
    rows = [0] * mass
    cursor = 0
    for t, degree in enumerate(degrees):
        for i in range(cursor, cursor + degree):
            rows[i % mass] |= 1 << t
        cursor += degree
    return Counter(rows)


def model(T, residue):
    k = (T - 1) // 2
    theta = F(k * (residue - k), T) % 1
    s = int(T * theta)
    v, tau = T * theta * (1 - theta), (k * theta) % 1
    ell = T - 4 * tau * (1 - tau) / v if v else F(T)
    c = F(T, T * T - 1)
    constant = c * c * v / (2 * ell)
    e = [F(int(t < s)) - theta for t in range(T)]
    mu = k * theta
    j = mu.numerator // mu.denominator
    weights = [(j, 1 - tau)] + ([(j + 1, tau)] if tau else [])
    B = Counter()
    full = (1 << T) - 1
    for count, weight in weights:
        ways = comb(s, count) * comb(T - s, k - count)
        for left in combinations(range(s), count):
            for right in combinations(range(s, T), k - count):
                mask = sum(1 << t for t in left + right)
                B[mask] += weight / ways
                B[full ^ mask] += weight / ways
    q0 = 4 * T + residue
    a = q0 - k
    lower_degrees = [int(F(k * a, T) + x) for x in e]
    A = layer(lower_degrees, a)
    A.update(layer([q0 + 1 - d for d in lower_degrees], q0 + k + 1))
    H = Counter()
    for offset in range(T):
        mask = sum(1 << ((offset + t) % T) for t in range(k))
        H[mask] += 1
        H[full ^ mask] += 1
    return dict(T=T, residue=residue, q0=q0, theta=str(theta),
                delta_high=list(map(str, e)), ell=str(ell), constant=str(constant),
                orbit_weights=[[count, str(w)] for count, w in weights],
                dominant=[[mask, str(w)] for mask, w in sorted(B.items())],
                seed=[[mask, w] for mask, w in sorted(A.items())],
                increment=[[mask, w] for mask, w in sorted(H.items())])


def run(output):
    started = time.perf_counter()
    output.mkdir(parents=True, exist_ok=False)
    models, failures = [], []
    for T in HORIZONS:
        for residue in range(T):
            try:
                models.append(model(T, residue))
            except Exception as error:
                failures.append(dict(T=T, residue=residue, error=repr(error)))
    doc = dict(schema=1, models=models)
    for name, data in (("certificate.json", doc), ("failures.json", failures)):
        (output / name).write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    manifest = dict(schema=1, status="FAIL" if failures else "PASS",
                    horizons=list(HORIZONS), models=len(models), failures=len(failures),
                    dominant_cells=sum(len(m['dominant']) for m in models),
                    seed_cells=sum(len(m['seed']) for m in models),
                    processes=1, time_limit_seconds=590, python=platform.python_version(),
                    source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                    archives={name: sha256((output/name).read_bytes()).hexdigest()
                              for name in ('certificate.json', 'failures.json')},
                    elapsed_seconds=time.perf_counter() - started)
    (output / 'manifest.json').write_text(json.dumps(manifest, indent=2, sort_keys=True) + '\n')
    print(json.dumps(manifest, sort_keys=True))
    if failures:
        raise SystemExit(1)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError('590 seconds')))
    signal.alarm(590)
    run(args.output_dir)

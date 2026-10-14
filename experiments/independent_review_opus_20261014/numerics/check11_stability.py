"""Check 11: stability bound TV <= alpha + T beta (and the multiplicative variant
1-(1-eta) prod_t (1-eps_t)) on random small machines, exact Fractions; plus the
fourth worked example (alpha=1/1000, beta=1/5000, bound 1/625)."""
import itertools
import random
from fractions import Fraction

from causal import ideal_law, machine_law, tv


def rand_row(rng, k, den=12, zero=0.3):
    w = [0 if rng.random() < zero else rng.randint(1, den) for _ in range(k)]
    if sum(w) == 0:
        w[rng.randrange(k)] = 1
    s = sum(w)
    return [Fraction(a, s) for a in w]


def mix(r1, r2, u):
    return [(1 - u) * a + u * b for a, b in zip(r1, r2)]


def row_tv(r1, r2):
    return sum(abs(a - b) for a, b in zip(r1, r2)) / 2


def rand_machine_pair(rng, n, m, nA, nO, T):
    pairs = [(o, s) for o in range(nO) for s in range(m)]
    E1, E2 = [], []
    for i in range(n):
        r = rand_row(rng, m)
        E1.append(r)
        u = Fraction(rng.randint(0, 6), 20)
        E2.append(mix(r, rand_row(rng, m), u))
    Q1 = [[[None] * nA for _ in range(m)] for _ in range(T)]
    Q2 = [[[None] * nA for _ in range(m)] for _ in range(T)]
    raw1 = {}
    raw2 = {}
    for t in range(T):
        for s in range(m):
            for a in range(nA):
                r = rand_row(rng, len(pairs))
                u = Fraction(rng.randint(0, 5), 25)
                r2 = mix(r, rand_row(rng, len(pairs)), u)
                raw1[(t, s, a)], raw2[(t, s, a)] = r, r2
                Q1[t][s][a] = {pairs[k]: r[k] for k in range(len(pairs)) if r[k]}
                Q2[t][s][a] = {pairs[k]: r2[k] for k in range(len(pairs)) if r2[k]}
    alpha = max(row_tv(E1[i], E2[i]) for i in range(n))
    eps = [max(row_tv(raw1[(t, s, a)], raw2[(t, s, a)]) for s in range(m) for a in range(nA))
           for t in range(T)]
    return E1, Q1, E2, Q2, alpha, eps


def rand_policy(rng, nA, det):
    table = {}

    def pi(t, h):
        if (t, h) not in table:
            if det:
                table[(t, h)] = {rng.randrange(nA): Fraction(1)}
            else:
                r = rand_row(rng, nA, zero=0.2)
                table[(t, h)] = {a: r[a] for a in range(nA)}
        return table[(t, h)]
    return pi


def main():
    rng = random.Random(11)
    lines = []
    worst_add, worst_mul, viol_add, viol_mul, cnt = Fraction(0), Fraction(0), 0, 0, 0
    for trial in range(400):
        n, m, nA, nO, T = rng.choice([2, 3]), rng.choice([1, 2, 3]), rng.choice([1, 2]), rng.choice([2, 3]), rng.choice([2, 3])
        E1, Q1, E2, Q2, alpha, eps = rand_machine_pair(rng, n, m, nA, nO, T)
        beta = max(eps)
        add = alpha + T * beta
        prod = Fraction(1)
        for e in eps:
            prod *= 1 - e
        mul = 1 - (1 - alpha) * prod
        for rep in range(4):
            rho = rand_row(rng, n, zero=0.3)
            pi = rand_policy(rng, nA, det=(rep % 2 == 0))
            P1 = machine_law(rho, E1, Q1, pi, T, n, m)
            P2 = machine_law(rho, E2, Q2, pi, T, n, m)
            d = tv(P1, P2)
            cnt += 1
            if d > add:
                viol_add += 1
            if d > mul:
                viol_mul += 1
            if add > 0:
                worst_add = max(worst_add, d / add)
            if mul > 0:
                worst_mul = max(worst_mul, d / mul)
    lines.append(f"random machine pairs x policies: {cnt} tests; violations of alpha+T beta: {viol_add}; "
                 f"violations of multiplicative bound: {viol_mul}")
    lines.append(f"max TV/(alpha+T beta) = {float(worst_add):.6f}; max TV/(1-(1-eta)prod(1-eps_t)) = {float(worst_mul):.6f}")

    # tightness probe: single state, point-mass label, deterministic neutral policy
    # machine 1 emits o=0 w.p. 1 ; machine 2 emits o=0 w.p. 1-b each round -> TV = 1-(1-b)^T
    b = Fraction(1, 10)
    T = 3
    E1 = [[Fraction(1)]]
    Q1 = [[[{(0, 0): Fraction(1)}]] for _ in range(T)]
    Q2 = [[[{(0, 0): 1 - b, (1, 0): b}]] for _ in range(T)]
    pi = lambda t, h: {0: Fraction(1)}
    d = tv(machine_law([Fraction(1)], E1, Q1, pi, T, 1, 1), machine_law([Fraction(1)], E1, Q2, pi, T, 1, 1))
    lines.append(f"tightness probe (beta=1/10,T=3): TV={d} = 1-(9/10)^3 = {1 - (1 - b) ** 3}; "
                 f"multiplicative bound tight, additive bound {T * b}")

    # ---------------- fourth example
    lines.append("\nFourth worked example (3 labels, 2 states, 3 actions, T=3):")
    n, m, nA, T = 3, 2, 3, 3
    base0 = [Fraction(1, 2), Fraction(1, 4), Fraction(3, 4)]
    base1 = [Fraction(1, 3), Fraction(2, 3), Fraction(1, 2)]
    dlt = Fraction(1, 5000)
    pairs = [(o, s) for o in range(3) for s in range(2)]
    Q, Qt = [], []
    rows_ok = True
    beta = Fraction(0)
    for t in range(T):
        Qs, Qts = [], []
        for s in range(m):
            ra, rta = [], []
            for a in range(nA):
                p0 = base0[a] if s == 0 else base1[a]
                pt0 = p0 + dlt if s == 0 else p0
                row = {(0, 0): p0, (1, 1): 1 - p0}
                rowt = {(0, 0): pt0, (1, 1): 1 - pt0}
                full = [row.get(pp, Fraction(0)) for pp in pairs]
                fullt = [rowt.get(pp, Fraction(0)) for pp in pairs]
                rows_ok &= all(x >= 0 for x in full + fullt) and sum(full) == 1 and sum(fullt) == 1
                rows_ok &= sum(1 for x, y in zip(full, fullt) if x == 0 and y == 0) == 4
                beta = max(beta, row_tv(full, fullt))
                ra.append(row)
                rta.append(rowt)
            Qs.append(ra)
            Qts.append(rta)
        Q.append(Qs)
        Qt.append(Qts)
    E = [[Fraction(1, 2), Fraction(1, 2)] for _ in range(n)]
    Et = [[Fraction(501, 1000), Fraction(499, 1000)] for _ in range(n)]
    alpha = max(row_tv(E[i], Et[i]) for i in range(n))
    bound = alpha + T * beta
    lines.append(f"  rows nonnegative, normalised, 4 zero pairs preserved: {rows_ok}")
    lines.append(f"  first perturbed row of state 0 action 0: ({base0[0] + dlt}, {1 - base0[0] - dlt}) "
                 f"[claimed (2501/5000, 2499/5000)]")
    lines.append(f"  alpha = {alpha}, beta = {beta}, alpha + 3 beta = {bound} (claimed 1/625: {bound == Fraction(1, 625)})")
    # exhaustive over deterministic policies (observations used: 0,1)
    hist1 = [((a, o),) for a in range(3) for o in range(2)]
    worst = Fraction(0)
    wp = None
    for a1 in range(3):
        for a2 in itertools.product(range(3), repeat=2):          # by o1
            for a3 in itertools.product(range(3), repeat=4):      # by (o1,o2)
                def pi(t, h, a1=a1, a2=a2, a3=a3):
                    if t == 0:
                        return {a1: Fraction(1)}
                    if t == 1:
                        return {a2[h[0][1]]: Fraction(1)}
                    return {a3[2 * h[0][1] + h[1][1]]: Fraction(1)}
                rho = [Fraction(1), Fraction(0), Fraction(0)]
                d = tv(machine_law(rho, E, Q, pi, T, n, m), machine_law(rho, Et, Qt, pi, T, n, m))
                if d > worst:
                    worst, wp = d, (a1, a2, a3)
    lines.append(f"  exhaustive over all 2187 deterministic policies (labels irrelevant: encoder rows equal):"
                 f" max TV = {worst} = {float(worst):.3e}; bound 1/625 = {1/625:.3e}; holds: {worst <= bound}")
    out = "\n".join(lines)
    print(out)
    open("out_check11.txt", "w").write(out + "\n")


if __name__ == "__main__":
    main()

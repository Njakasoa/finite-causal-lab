"""Check 12: the four exact applications (Section 'Four exact applications').
(a) three-label two-state machine: exact transcript laws vs ideal, TV <= 3/4, =3/4
    for point mass + deterministic policy; per-label success 1/4.
(b) M(9,2,3) = lambda_4 witness tensor; (c) M(11,2,3) > lambda_5 (data from check 1);
(d) n=12 sizing arithmetic (exact where possible, path formula evaluated in floats).
"""
import itertools
import math
import random
from fractions import Fraction

from causal import ideal_law, machine_law, tv
from common import criterion, gh_data, lambda_float, norm_bounds


def three_label_machine():
    words = {0: (1, 1, 0), 1: (1, 0, 1), 2: (0, 1, 1)}
    f = lambda t, j: words[j][t]
    T, n, m = 3, 3, 2
    E = [[Fraction(1) if s == f(0, i) else Fraction(0) for s in range(m)] for i in range(n)]
    Q = []
    blocks = {}
    for t in range(T):
        Qt = []
        for s in range(m):
            B = [j for j in range(n) if f(t, j) == s]
            blocks[(t, s)] = B
            rows = []
            for a in range(3):
                row = {}
                for j in B:
                    y = (j + a) % 3
                    s2 = f(t + 1, j) if t < T - 1 else 0
                    row[(y, s2)] = row.get((y, s2), Fraction(0)) + Fraction(1, len(B))
                rows.append(row)
            Qt.append(rows)
        Q.append(Qt)
    return E, Q, blocks


def main():
    rng = random.Random(12)
    lines = []
    E, Q, blocks = three_label_machine()
    R = lambda i, a: (i + a) % 3
    T, n, m = 3, 3, 2
    lines.append("(a) blocks B_{t,s}: " + str(blocks))
    norm_ok = all(sum(Q[t][s][a].values()) == 1 for t in range(T) for s in range(m) for a in range(3))
    lines.append(f"    rows exactly normalised: {norm_ok}; block sizes in {{1,2}}: "
                 f"{all(1 <= len(B) <= 2 for B in blocks.values())}")
    # point mass + all action sequences relevant to the correct path (27) per label
    pm = []
    for i in range(n):
        vals = set()
        for acts in itertools.product(range(3), repeat=3):
            # deterministic policy: play acts[t] whatever happened (a valid deterministic policy)
            pi = lambda t, h, acts=acts: {acts[t]: Fraction(1)}
            rho = [Fraction(int(j == i)) for j in range(n)]
            vals.add(tv(machine_law(rho, E, Q, pi, T, n, m), ideal_law(rho, R, pi, T, n)))
        pm.append(vals)
    lines.append(f"    point mass x open-loop deterministic policies (27 per label): TV values {pm}")
    # adaptive deterministic random policies, point masses
    vals = set()
    for _ in range(300):
        tab = {}
        def pi(t, h):
            if (t, h) not in tab:
                tab[(t, h)] = rng.randrange(3)
            return {tab[(t, h)]: Fraction(1)}
        i = rng.randrange(3)
        rho = [Fraction(int(j == i)) for j in range(n)]
        vals.add(tv(machine_law(rho, E, Q, pi, T, n, m), ideal_law(rho, R, pi, T, n)))
    lines.append(f"    point mass x 300 random ADAPTIVE deterministic policies: TV values {vals}")
    # mixed preparations, random behavioural policies
    worst = Fraction(0)
    for _ in range(400):
        w = [rng.randint(0, 9) for _ in range(n)]
        if sum(w) == 0:
            w[0] = 1
        rho = [Fraction(a, sum(w)) for a in w]
        tab = {}
        det = rng.random() < 0.5
        def pi(t, h):
            if (t, h) not in tab:
                if det:
                    tab[(t, h)] = {rng.randrange(3): Fraction(1)}
                else:
                    ww = [rng.randint(0, 5) for _ in range(3)]
                    if sum(ww) == 0:
                        ww[0] = 1
                    tab[(t, h)] = {a: Fraction(ww[a], sum(ww)) for a in range(3)}
            return tab[(t, h)]
        worst = max(worst, tv(machine_law(rho, E, Q, pi, T, n, m), ideal_law(rho, R, pi, T, n)))
    lines.append(f"    400 random preparations x random policies: max TV = {worst} (<= 3/4: {worst <= Fraction(3, 4)})")
    # schedule tensor + relaxation
    cells = [((1, 1, 0), 1.0), ((1, 0, 1), 1.0), ((0, 1, 1), 1.0)]
    lo, hi, _ = norm_bounds(cells, 2, 3, starts=10)
    lam, z = lambda_float(3, 2, 3)
    lines.append(f"    gh_data(3,2,3) (q,r,k,a,b,ell) = {gh_data(3, 2, 3)}; criterion: {criterion(3, 2, 3)}")
    lines.append(f"    ||A_witness|| in [{lo:.15f}, {hi:.15f}], lambda = {lam:.15f}, 4^(1/3) = {4 ** (1 / 3):.15f}, z^3 = {z ** 3:.12f}")

    # (b) M(9,2,3) witness
    cells = [((1, 0, 0), 1.0), ((0, 1, 0), 1.0), ((0, 0, 1), 1.0),
             ((1, 1, 0), 2.0), ((1, 0, 1), 2.0), ((0, 1, 1), 2.0)]
    marg = [[sum(w for c, w in cells if c[t] == j) for j in range(2)] for t in range(3)]
    lo, hi, _ = norm_bounds(cells, 2, 3, starts=10)
    lam4, _ = lambda_float(9, 2, 3)
    lines.append(f"(b) gh_data(9,2,3) = {gh_data(9, 2, 3)} (claimed q=4,k=1,a=3,b=6); criterion {criterion(9, 2, 3)}")
    lines.append(f"    witness mass {sum(w for _, w in cells)}, marginals {marg}; ||A|| in [{lo:.15f}, {hi:.15f}]; lambda_4 = {lam4:.15f}")
    # (c)
    lam5, _ = lambda_float(11, 2, 3)
    lines.append(f"(c) gh_data(11,2,3) = {gh_data(11, 2, 3)} (claimed q=5,k=1,a=4,b=7); criterion {criterion(11, 2, 3)}; "
                 f"lambda_5 = {lam5:.15f} (M(11,2,3) bracket: see check 1)")
    # (d) sizing
    sig = lambda L: 1 / (4 * math.cos(math.pi / (L + 2)) ** 2)
    for mm in (9, 10):
        D = 3 * (12 - mm)
        L = -(-12 // (12 - D))
        lines.append(f"(d) m={mm}: D={D} (<12: {D < 12}), L={L}, sigma_L={sig(L):.15f}")
    K = max(a for a in range(1, 50) if sig(a) >= 0.5 - 1e-15)
    mmin = -(-(2 * 12 + -(-12 // K)) // 3)
    lines.append(f"    sigma_3={sig(3):.6f} <1/2; K={K}; m_min = {mmin}; static success ceil(12/10)^-3 = {Fraction(1, math.ceil(12 / 10) ** 3)}")
    out = "\n".join(lines)
    print(out)
    open("out_check12.txt", "w").write(out + "\n")


if __name__ == "__main__":
    main()

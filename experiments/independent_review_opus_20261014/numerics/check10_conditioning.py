"""Check 10: TV(P(.|F),Q(.|F)) <= delta / max{P(F),Q(F)} where delta = TV(P,Q).
Exact rational random tests + float adversarial hill-climbing on the ratio LHS/RHS."""
import random
from fractions import Fraction


def tv(P, Q):
    return sum(abs(p - q) for p, q in zip(P, Q)) / 2


def rand_dist(rng, k, zero_prob=0.2):
    w = [0 if rng.random() < zero_prob else rng.randint(1, 30) for _ in range(k)]
    if sum(w) == 0:
        w[rng.randrange(k)] = 1
    s = sum(w)
    return [Fraction(a, s) for a in w]


def ratio(P, Q, F):
    PF = sum(P[i] for i in F)
    QF = sum(Q[i] for i in F)
    if PF == 0 or QF == 0:
        return None
    d = tv(P, Q)
    lhs = tv([P[i] / PF for i in F], [Q[i] / QF for i in F])
    rhs = d / max(PF, QF)
    return lhs, rhs


def main():
    rng = random.Random(10)
    worst = Fraction(0)
    nviol = 0
    ntest = 0
    tight = 0
    for _ in range(200000):
        k = rng.randint(2, 6)
        P, Q = rand_dist(rng, k), rand_dist(rng, k)
        F = [i for i in range(k) if rng.random() < 0.5]
        if not F:
            continue
        res = ratio(P, Q, F)
        if res is None:
            continue
        lhs, rhs = res
        ntest += 1
        if lhs > rhs:
            nviol += 1
        if rhs > 0:
            worst = max(worst, lhs / rhs)
            if lhs == rhs and lhs > 0:
                tight += 1
    lines = [f"exact random tests: {ntest}, violations: {nviol}, max LHS/RHS = {worst} "
             f"(={float(worst):.6f}), exact equality cases (LHS=RHS>0): {tight}"]
    # adversarial float hill climbing on ratio
    best = 0.0
    for rep in range(300):
        k = rng.randint(2, 5)
        F = list(range(rng.randint(1, k - 1))) if k > 1 else [0]
        x = [rng.random() for _ in range(2 * k)]

        def val(x):
            P = [abs(a) + 1e-12 for a in x[:k]]
            Q = [abs(a) + 1e-12 for a in x[k:]]
            sP, sQ = sum(P), sum(Q)
            P = [a / sP for a in P]
            Q = [a / sQ for a in Q]
            PF, QF = sum(P[i] for i in F), sum(Q[i] for i in F)
            d = sum(abs(a - b) for a, b in zip(P, Q)) / 2
            if d < 1e-9:
                return 0.0
            lhs = sum(abs(P[i] / PF - Q[i] / QF) for i in F) / 2
            return lhs / (d / max(PF, QF))

        v = val(x)
        step = 0.3
        for it in range(3000):
            y = [a + rng.gauss(0, step) for a in x]
            w = val(y)
            if w >= v:
                x, v = y, w
            else:
                step *= 0.999
        best = max(best, v)
    lines.append(f"adversarial float search, max ratio found = {best:.9f} (bound holds iff <= 1)")
    # equality example
    P = [Fraction(1, 2), Fraction(1, 2)]
    Q = [Fraction(1), Fraction(0)]
    lines.append(f"tight example P=(1/2,1/2), Q=(1,0), F=whole space: ratio {ratio(P, Q, [0, 1])}")
    out = "\n".join(lines)
    print(out)
    open("out_check10.txt", "w").write(out + "\n")


if __name__ == "__main__":
    main()

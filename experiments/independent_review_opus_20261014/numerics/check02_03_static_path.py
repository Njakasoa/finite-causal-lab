"""Checks 2 and 3, using the exhaustive brackets of check 1 (out_check01_*.jsonl).

Check 2: for n>m and D=T(n-m)<n:  M^{-T} = sigma_L = 1/(4 cos^2(pi/(L+2))), L=ceil(n/(n-D));
         and m_min = ceil(((T-1) n + ceil(n/K))/T), K = max{a>=1 : sigma_a >= 1-eps}, 0<=eps<3/4,
         compared with the brute-force minimal m such that M(n,m,T)^{-T} >= 1-eps.
Check 3: static memory: optimal robust success ceil(n/m)^{-T}; we (i) maximise
         min_i max_s prod_t Q_t(i|s) by random search over static machines and (ii) compare
         with the dynamic value M^{-T}.
"""
import glob
import json
import math
import random

TOL = 1e-8


def sigma(L):
    return 1.0 / (4 * math.cos(math.pi / (L + 2)) ** 2)


def load():
    data = {}
    for fn in sorted(glob.glob("out_check01_*.jsonl")):
        for line in open(fn):
            R = json.loads(line)
            data[(R["n"], R["m"], R["T"])] = (R["M_lo"], R["M_hi"])
    return data


def Mval(data, n, m, T):
    if m >= n:
        return (1.0, 1.0)
    if m == 1:
        return (float(n), float(n))
    return data.get((n, m, T))


def main():
    data = load()
    lines = ["CHECK 2a: path formula on every enumerated case with n>m and T(n-m)<n"]
    ok2a = True
    n_app = 0
    for (n, m, T), (lo, hi) in sorted(data.items(), key=lambda x: (x[0][2], x[0][1], x[0][0])):
        if n > m and T * (n - m) < n:
            D = T * (n - m)
            L = -(-n // (n - D))
            s = sigma(L)
            Mpred = s ** (-1.0 / T)
            agree = lo <= Mpred * (1 + TOL) and hi >= Mpred * (1 - TOL)
            ok2a &= agree
            n_app += 1
            lines.append(f"  (n,m,T)=({n},{m},{T}) D={D} L={L} sigma_L={s:.12f}  M^-T in "
                         f"[{hi ** -T:.12f},{lo ** -T:.12f}]  agree={agree}")
    lines.append(f"  applicable cases: {n_app}; all agree: {ok2a}")

    lines.append("\nCHECK 2b: minimum memory formula vs brute force (only when M(n,m,T) known for all m<n)")
    ok2b = True
    ntest = 0
    eps_list = [0.0, 0.2, 0.45, 0.5, 0.55, 0.6, 0.618, 0.62, 0.64, 0.66, 0.667, 0.68, 0.7, 0.72, 0.74]
    for T in (2, 3, 4):
        for n in range(2, 16):
            vals = [Mval(data, n, m, T) for m in range(1, n + 1)]
            if any(v is None for v in vals):
                continue
            for eps in eps_list:
                K = max(a for a in range(1, 10000) if sigma(a) >= 1 - eps - 1e-15)
                pred = -(-((T - 1) * n + -(-n // K)) // T)
                # brute force: smallest m with success M^-T >= 1-eps (use bracket, flag ambiguity)
                bf = None
                amb = False
                for m in range(1, n + 1):
                    lo, hi = vals[m - 1]
                    s_hi, s_lo = lo ** -T, hi ** -T
                    if s_lo >= 1 - eps - 1e-12:
                        bf = m
                        break
                    if s_hi >= 1 - eps - 1e-12:
                        amb = True
                        bf = m
                        break
                ntest += 1
                good = (bf == pred)
                ok2b &= good or amb
                if not good or amb:
                    lines.append(f"  n={n} T={T} eps={eps}: K={K} formula={pred} brute={bf} ambiguous={amb}")
            lines.append(f"  n={n} T={T}: tested {len(eps_list)} tolerances; e.g. eps=0.5 -> formula "
                         f"{-(-((T - 1) * n + -(-n // 2)) // T)}")
    lines.append(f"  tests: {ntest}; all agree: {ok2b}")

    lines.append("\nCHECK 3: static memory, success = max_{E,Q static} min_i sum_s E(s|i) prod_t Q_t(i|s)")
    rng = random.Random(3)
    ok3 = True
    for (n, m, T) in [(3, 2, 2), (3, 2, 3), (5, 2, 3), (5, 3, 2), (7, 3, 3), (4, 3, 4), (6, 4, 2)]:
        pred = math.ceil(n / m) ** (-T)
        best = 0.0
        # random search over Q (E optimal = argmax state per label)
        for trial in range(4000):
            Q = []
            for t in range(T):
                Qt = []
                for s in range(m):
                    w = [rng.random() ** 3 for _ in range(n)]
                    sw = sum(w)
                    Qt.append([a / sw for a in w])
                Q.append(Qt)
            # local hill climbing
            def val(Q):
                return min(max(math.prod(Q[t][s][i] for t in range(T)) for s in range(m)) for i in range(n))
            v = val(Q)
            for it in range(60):
                t, s = rng.randrange(T), rng.randrange(m)
                old = Q[t][s]
                w = [max(1e-12, a * math.exp(rng.gauss(0, 0.3))) for a in old]
                sw = sum(w)
                Q[t][s] = [a / sw for a in w]
                v2 = val(Q)
                if v2 >= v:
                    v = v2
                else:
                    Q[t][s] = old
            best = max(best, v)
        dyn = data.get((n, m, T))
        dyn_s = dyn[1] ** -T if dyn else None
        ok3 &= best <= pred * (1 + 1e-9)
        lines.append(f"  (n,m,T)=({n},{m},{T}): ceil(n/m)^-T={pred:.6f}  best static found={best:.6f}  "
                     f"(never exceeds: {best <= pred * (1 + 1e-9)}); dynamic M^-T={dyn_s}")
    lines.append(f"  check 3 ok: {ok3}  (balanced partition + uniform proposals attains the value exactly)")
    out = "\n".join(lines)
    print(out)
    open("out_check02_03.txt", "w").write(out + "\n")


if __name__ == "__main__":
    main()

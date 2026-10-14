"""Exact transcript laws for the causal interface of Section 2 (from scratch).

Machine: encoder E[i][s0], kernels Q[t][s][a] = dict {(o, s'): prob}.
Policy: function pi(t, history) -> dict {a: prob}; history = tuple of (a, o).
Machine law (eq. law-machine) and ideal law (eq. law-ideal) are computed by
forward recursion over histories with Fractions, summing out hidden label/state.
"""
from fractions import Fraction


def machine_law(rho, E, Q, pi, T, n, m):
    # forward: map history -> vector over states of joint weight (label summed out)
    front = {(): [sum(rho[i] * E[i][s] for i in range(n)) for s in range(m)]}
    for t in range(T):
        new = {}
        for h, vec in front.items():
            pa = pi(t, h)
            for a, wa in pa.items():
                if wa == 0:
                    continue
                for s in range(m):
                    if vec[s] == 0:
                        continue
                    for (o, s2), w in Q[t][s][a].items():
                        if w == 0:
                            continue
                        h2 = h + ((a, o),)
                        if h2 not in new:
                            new[h2] = [Fraction(0)] * m
                        new[h2][s2] += vec[s] * wa * w
        front = new
    return {h: sum(v) for h, v in front.items() if sum(v) != 0}


def ideal_law(rho, R, pi, T, n):
    front = {(): [rho[i] for i in range(n)]}
    for t in range(T):
        new = {}
        for h, vec in front.items():
            pa = pi(t, h)
            for a, wa in pa.items():
                if wa == 0:
                    continue
                for i in range(n):
                    if vec[i] == 0:
                        continue
                    h2 = h + ((a, R(i, a)),)
                    if h2 not in new:
                        new[h2] = [Fraction(0)] * n
                    new[h2][i] += vec[i] * wa
        front = new
    return {h: sum(v) for h, v in front.items() if sum(v) != 0}


def tv(P, Q):
    keys = set(P) | set(Q)
    return sum(abs(P.get(h, 0) - Q.get(h, 0)) for h in keys) / 2

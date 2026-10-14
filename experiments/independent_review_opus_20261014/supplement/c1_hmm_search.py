"""Floating-point search (DISCOVERY only, not a proof) for contract C1:
fixed preparation p on n labels, m-state HMM with time-dependent joint kernels
K_t(o_t, s_t | s_{t-1}), free initial law.  Diagonal mass mu(i..i) =
mu0^T E_1^i ... E_T^i 1.  Objectives:
  tv     : minimize 1 - sum_i min(mu(i^T), p_i)   (overlap identity)
  static : same, but state never updated (mixture of m products)
  cap    : maximize min_i mu(i^T)  (capacity: C_dyn = 1/that, K=n labels)
(1+1)-ES with step adaptation, several restarts.  Usage: n m T obj [restarts iters]
"""
import sys, math, random

def softmax(v):
    mx = max(v); e = [math.exp(a - mx) for a in v]; s = sum(e); return [a / s for a in e]

def unpack(theta, n, m, T, static):
    pos = 0
    mu0 = softmax(theta[pos:pos + m]); pos += m
    Es = []
    for t in range(T):
        E = [[[0.0] * m for _ in range(m)] for _ in range(n)]  # E[i][s][s']
        for s in range(m):
            if static or t == T - 1:
                row = softmax(theta[pos:pos + n]); pos += n
                for i in range(n):
                    if static and t < T - 1: E[i][s][s] = row[i]
                    else:
                        for s2 in range(m): E[i][s][s2] = row[i] / m if t == T - 1 else 0
                        if t == T - 1: E[i][s] = [row[i]] + [0.0] * (m - 1)  # final state irrelevant
            else:
                row = softmax(theta[pos:pos + n * m]); pos += n * m
                for i in range(n):
                    for s2 in range(m): E[i][s][s2] = row[i * m + s2]
        Es.append(E)
    return mu0, Es

def nparams(n, m, T, static):
    if static: return m + T * m * n
    return m + (T - 1) * m * n * m + m * n

def diag(theta, n, m, T, static):
    mu0, Es = unpack(theta, n, m, T, static)
    out = []
    for i in range(n):
        v = mu0[:]
        for t in range(T):
            E = Es[t][i]
            v = [sum(v[s] * E[s][s2] for s in range(m)) for s2 in range(m)]
        out.append(sum(v))
    return out

def score(theta, n, m, T, obj, p):
    d = diag(theta, n, m, T, obj == 'static')
    if obj == 'cap': return min(d)
    return sum(min(a, b) for a, b in zip(d, p))  # overlap; error = 1 - overlap

def search(n, m, T, obj, restarts=12, iters=12000, seed=0):
    rnd = random.Random(seed); p = [1.0 / n] * n
    P = nparams(n, m, T, obj == 'static'); best = -1; bt = None
    for r in range(restarts):
        th = [rnd.gauss(0, 2) for _ in range(P)]; f = score(th, n, m, T, obj, p); sig = 1.0
        for it in range(iters):
            cand = [a + sig * rnd.gauss(0, 1) if rnd.random() < 0.3 else a for a in th]
            fc = score(cand, n, m, T, obj, p)
            if fc >= f: th, f = cand, fc; sig *= 1.5
            else: sig *= 0.97
            if sig < 1e-9: sig = 1e-3
        if f > best: best, bt = f, th
    return best, bt

if __name__ == '__main__':
    n, m, T = map(int, sys.argv[1:4]); obj = sys.argv[4]
    R = int(sys.argv[5]) if len(sys.argv) > 5 else 12; I = int(sys.argv[6]) if len(sys.argv) > 6 else 12000
    best, th = search(n, m, T, obj, R, I)
    if obj == 'cap':
        print(f"n=K={n} m={m} T=N+1={T} cap: max min diag ~ {best:.10f}  C_dyn~{1/best:.8f}")
    else:
        print(f"n={n} m={m} T={T} {obj}: min TV ~ {1-best:.10f}")

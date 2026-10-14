"""Numerical optimisation of diagonal masses of hidden Markov emitters (C1 model).

Dynamic class: free initial law mu0 on m states, time-dependent joint kernels
K_t(o, s' | s) for t = 1..T-1 and emission K_T(o | s) at the last round
(the final next state is irrelevant to the emitted law).
Fixed latent class: sum_j w_j prod_t p_{j,t}(o_t).

The emitted diagonal masses are mu_i = mu(i,...,i), i in [n].
Objectives:
  'overlap': maximise sum_i min(mu_i, p_i)  (so TV = 1 - value, eq. c1-overlap)
  'maxmin' : maximise min_i mu_i           (capacity: C = 1/value)
Smoothed by an annealed soft-min, Adam on softmax logits, analytic gradients,
multi-start. Results are lower bounds on the true optimum of the objective
(feasible points), i.e. floating EVIDENCE, not proofs.
"""
import math
import random


def softmax(v):
    mx = max(v)
    e = [math.exp(a - mx) for a in v]
    s = sum(e)
    return [a / s for a in e]


def softmax_back(P, G):
    dot = sum(p * g for p, g in zip(P, G))
    return [p * (g - dot) for p, g in zip(P, G)]


class Dynamic:
    def __init__(self, n, m, T):
        self.n, self.m, self.T = n, m, T
        # parameter blocks: mu0 (m), K_t rows (T-1)*m rows of size n*m, K_T rows m of size n
        self.sizes = [m] + [n * m] * ((T - 1) * m) + [n] * m

    def unpack(self, rows):
        n, m, T = self.n, self.m, self.T
        mu0 = rows[0]
        K = []
        idx = 1
        for t in range(T - 1):
            Kt = []
            for s in range(m):
                Kt.append(rows[idx])
                idx += 1
            K.append(Kt)
        KT = rows[idx:idx + m]
        return mu0, K, KT

    def diag_and_grad(self, rows, dF):
        """returns mu list; if dF (list of dF/dmu_i) given, also gradient wrt rows."""
        n, m, T = self.n, self.m, self.T
        mu0, K, KT = self.unpack(rows)
        mus = []
        grads = [[0.0] * len(r) for r in rows] if dF is not None else None
        for i in range(n):
            # M_t[s][s2] = K_t(i, s2 | s) stored at index i*m + s2
            alphas = [mu0[:]]
            for t in range(T - 1):
                a = alphas[-1]
                alphas.append([sum(a[s] * K[t][s][i * m + s2] for s in range(m)) for s2 in range(m)])
            aT = alphas[-1]
            mu_i = sum(aT[s] * KT[s][i] for s in range(m))
            mus.append(mu_i)
            if dF is None:
                continue
            w = dF[i]
            if w == 0.0:
                continue
            beta = [KT[s][i] for s in range(m)]
            base = 1 + (T - 1) * m
            for s in range(m):
                grads[base + s][i] += w * aT[s]
            for t in range(T - 2, -1, -1):
                a = alphas[t]
                for s in range(m):
                    g = grads[1 + t * m + s]
                    for s2 in range(m):
                        g[i * m + s2] += w * a[s] * beta[s2]
                beta = [sum(K[t][s][i * m + s2] * beta[s2] for s2 in range(m)) for s in range(m)]
            for s in range(m):
                grads[0][s] += w * beta[s]
        return mus, grads


class Fixed:
    def __init__(self, n, m, T):
        self.n, self.m, self.T = n, m, T
        self.sizes = [m] + [n] * (m * T)

    def diag_and_grad(self, rows, dF):
        n, m, T = self.n, self.m, self.T
        w = rows[0]
        mus = []
        grads = [[0.0] * len(r) for r in rows] if dF is not None else None
        for i in range(n):
            tot = 0.0
            for j in range(m):
                prod = 1.0
                for t in range(T):
                    prod *= rows[1 + j * T + t][i]
                tot += w[j] * prod
                if dF is not None and dF[i] != 0.0:
                    grads[0][j] += dF[i] * prod
                    for t in range(T):
                        others = w[j]
                        for u in range(T):
                            if u != t:
                                others *= rows[1 + j * T + u][i]
                        grads[1 + j * T + t][i] += dF[i] * others
            mus.append(tot)
        return mus, grads


def objective(mus, kind, p, tau):
    """returns (smoothed value, dF/dmu, hard value)."""
    n = len(mus)
    if kind == "overlap":
        val = 0.0
        d = []
        for a, b in zip(mus, p):
            mn = min(a, b)
            ea, eb = math.exp(-(a - mn) / tau), math.exp(-(b - mn) / tau)
            val += mn - tau * math.log(ea + eb)
            d.append(ea / (ea + eb))
        hard = sum(min(a, b) for a, b in zip(mus, p))
        return val, d, hard
    else:
        mn = min(mus)
        es = [math.exp(-(a - mn) / tau) for a in mus]
        s = sum(es)
        val = mn - tau * math.log(s)
        return val, [e / s for e in es], mn


def optimise(model, kind, p=None, restarts=20, iters=3000, seed=0, lr=0.05,
             tau0=0.05, tau1=2e-5, init_scale=2.0, verbose=False, polish=3000):
    rng = random.Random(seed)
    best = (-1.0, None)
    for rs in range(restarts):
        theta = [[rng.gauss(0, init_scale) for _ in range(sz)] for sz in model.sizes]
        mom = [[0.0] * sz for sz in model.sizes]
        vel = [[0.0] * sz for sz in model.sizes]
        b1, b2, eps = 0.9, 0.999, 1e-12
        run_best = (-1.0, None)
        for it in range(1, iters + 1):
            frac = it / iters
            tau = tau0 * (tau1 / tau0) ** frac
            rows = [softmax(th) for th in theta]
            mus, _ = model.diag_and_grad(rows, None)
            val, dF, hard = objective(mus, kind, p, tau)
            if hard > run_best[0]:
                run_best = (hard, [r[:] for r in rows])
            _, grads = model.diag_and_grad(rows, dF)
            step = lr * (1 - 0.9 * frac)
            for k in range(len(theta)):
                g = softmax_back(rows[k], grads[k])
                for l in range(len(g)):
                    mom[k][l] = b1 * mom[k][l] + (1 - b1) * g[l]
                    vel[k][l] = b2 * vel[k][l] + (1 - b2) * g[l] * g[l]
                    mh = mom[k][l] / (1 - b1 ** it)
                    vh = vel[k][l] / (1 - b2 ** it)
                    theta[k][l] += step * mh / (math.sqrt(vh) + eps)
        # polishing: hill climbing on the HARD objective in logit space
        if polish:
            th = [[math.log(max(x, 1e-300)) for x in r] for r in run_best[1]]
            cur = run_best[0]
            step = 0.05
            for it in range(polish):
                k = rng.randrange(len(th))
                old = th[k]
                th[k] = [x + rng.gauss(0, step) for x in old]
                rows = [softmax(t_) for t_ in th]
                mus, _ = model.diag_and_grad(rows, None)
                hard = objective(mus, kind, p, 1.0)[2]
                if hard >= cur:
                    cur = hard
                    run_best = (hard, rows)
                else:
                    th[k] = old
                    step = max(1e-6, step * 0.9995)
        if verbose:
            print("  restart", rs, run_best[0], flush=True)
        if run_best[0] > best[0]:
            best = run_best
    return best

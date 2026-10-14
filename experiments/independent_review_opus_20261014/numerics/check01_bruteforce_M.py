"""Check 1 (and data for checks 2, 5, 12): exhaustive pruned computation of
M(n,m,T) with a certified-in-floating-point bracket [M_lo, M_hi], compared with
  * divisible case: M = q,
  * relaxation:     M >= lambda_q,
  * integer attainment criterion: M = lambda_q  iff  Tr | ka and T(m-r) | (T-k)a.
Usage: python3 check01_bruteforce_M.py <group> ; writes out_check01_<group>.jsonl
"""
import json
import math
import sys
import time

from common import criterion, gh_data, lambda_float, min_norm

GROUPS = {
    "A": [(2, 2, n) for n in range(2, 15)] + [(2, 3, n) for n in range(2, 14)]
         + [(3, 2, n) for n in range(2, 11)] + [(4, 2, n) for n in range(2, 10)],
    "B": [(2, 4, n) for n in range(2, 10)] + [(3, 3, n) for n in range(2, 8)],
    "C": [(2, 5, n) for n in range(2, 8)] + [(4, 3, n) for n in range(2, 7)]
         + [(5, 2, n) for n in range(2, 10)],
    "D": [(2, 4, n) for n in range(10, 12)] + [(3, 3, 8)] + [(3, 4, n) for n in range(2, 6)]
         + [(2, 3, n) for n in range(14, 18)],
    # path-formula regime (check 2): small deficit n-m
    "E": [(6, 2, 7), (6, 2, 8), (7, 2, 8), (5, 3, 6), (6, 3, 7), (4, 4, 5)],
    "F": [(5, 3, 6)],
}

TOL = 1e-8


def classify(R):
    n, m, T = R["n"], R["m"], R["T"]
    q, r = divmod(n, m)
    out = {}
    if q == 0:
        out["regime"] = "n<m"
        out["note"] = "M=1 expected (one label per diagonal cell); not a claim"
        out["ok_M_eq_1"] = abs(R["M_lo"] - 1) < 1e-9
        return out
    if r == 0:
        out["regime"] = "divisible"
        out["claim_M_eq_q"] = R["M_lo"] <= q * (1 + TOL) and R["M_hi"] >= q * (1 - TOL)
        return out
    lam, z = lambda_float(n, m, T)
    crit = criterion(n, m, T)
    out["regime"] = "0<r<m"
    out["lambda"] = lam
    out["z"] = z
    out["gh"] = gh_data(n, m, T)
    out["criterion"] = crit
    out["M_ge_lambda"] = R["M_hi"] >= lam * (1 - TOL)
    if R["M_lo"] <= lam * (1 + TOL):
        num = "equal"
    elif R["M_lo"] > lam * (1 + 1e-7):
        num = "strict"
    else:
        num = "ambiguous"
    out["numeric_vs_lambda"] = num
    out["gap_lo"] = R["M_lo"] - lam
    out["criterion_agrees"] = (num == "equal") == crit and num != "ambiguous"
    return out


def main():
    g = sys.argv[1]
    fn = f"out_check01_{g}.jsonl"
    with open(fn, "w") as f:
        for (m, T, n) in GROUPS[g]:
            t0 = time.time()
            R = min_norm(n, m, T, maxsub=(None if m <= 3 else 2))
            R.update(classify(R))
            R["seconds"] = round(time.time() - t0, 2)
            R.pop("best_seq", None)
            f.write(json.dumps(R) + "\n")
            f.flush()
            print(m, T, n, R["M_lo"], R["M_hi"], R.get("regime"), R.get("numeric_vs_lambda"),
                  R.get("criterion"), R.get("claim_M_eq_q"), R["seconds"], flush=True)


if __name__ == "__main__":
    main()

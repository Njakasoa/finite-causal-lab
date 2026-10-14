"""Check 5: two states. M(3,2,4)^-4 vs (9-sqrt17)/32 ; n=2q at T=3,4: success q^-T.
Uses the brackets of check 1 (out_check01_*.jsonl)."""
import glob, json, math
data = {}
for fn in glob.glob("out_check01_*.jsonl"):
    for l in open(fn):
        R = json.loads(l)
        data[(R["n"], R["m"], R["T"])] = R
lines = []
R = data[(3, 2, 4)]
claim = (9 - math.sqrt(17)) / 32
lines.append(f"n=3,m=2,T=4: success in [{R['M_hi'] ** -4:.12f}, {R['M_lo'] ** -4:.12f}]  claim (9-sqrt17)/32 = {claim:.12f}  "
             f"inside: {R['M_hi'] ** -4 - 1e-9 <= claim <= R['M_lo'] ** -4 + 1e-9}; optimal tensor {R['best_cells']}")
ok = True
for T in (3, 4):
    for n in range(2, 18, 2):
        if (n, 2, T) in data:
            R = data[(n, 2, T)]
            q = n // 2
            good = abs(R["M_lo"] - q) < 1e-7 and abs(R["M_hi"] - q) < 1e-7
            ok &= good
            lines.append(f"  T={T} n={n}: M bracket [{R['M_lo']:.12f},{R['M_hi']:.12f}] vs q={q}: {good}")
lines.append(f"n=2q values q^-T confirmed on all enumerated cases: {ok}")
# odd n at T=3: report structure of optimal tensors (zero corners claim)
for n in (3, 5, 7, 9, 11, 13, 15, 17):
    if (n, 2, 3) in data:
        R = data[(n, 2, 3)]
        corners = [c for c in R["best_cells"] if tuple(c[0]) in ((0, 0, 0), (1, 1, 1))]
        lines.append(f"  T=3 n={n}: M in [{R['M_lo']:.10f},{R['M_hi']:.10f}], best tensor {R['best_cells']}, corner cells {corners}")
out = "\n".join(lines)
print(out)
open("out_check05.txt", "w").write(out + "\n")

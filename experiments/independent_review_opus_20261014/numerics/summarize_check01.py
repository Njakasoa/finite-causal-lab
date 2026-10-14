"""Aggregate check 1 results into out_check01_summary.txt."""
import glob, json
rows = []
for fn in sorted(glob.glob("out_check01_*.jsonl")):
    for l in open(fn):
        rows.append(json.loads(l))
rows.sort(key=lambda R: (R["m"], R["T"], R["n"]))
L = ["m T n | regime | M bracket | lambda | criterion | numeric verdict | gap_lo | width | s"]
stats = {"div": 0, "div_ok": 0, "rel": 0, "crit_agree": 0, "ge": 0, "eq": 0, "strict": 0, "amb": 0, "nlm": 0}
for R in rows:
    reg = R.get("regime")
    if reg == "divisible":
        stats["div"] += 1; stats["div_ok"] += R["claim_M_eq_q"]
        L.append(f"{R['m']} {R['T']} {R['n']} | divisible | [{R['M_lo']:.12f},{R['M_hi']:.12f}] | q={R['n']//R['m']} | - | M=q:{R['claim_M_eq_q']} | | {R['M_hi']-R['M_lo']:.1e} | {R['seconds']}")
    elif reg == "0<r<m":
        stats["rel"] += 1; stats["crit_agree"] += R["criterion_agrees"]; stats["ge"] += R["M_ge_lambda"]
        v = R["numeric_vs_lambda"]; stats["eq" if v == "equal" else "strict" if v == "strict" else "amb"] += 1
        L.append(f"{R['m']} {R['T']} {R['n']} | 0<r<m | [{R['M_lo']:.12f},{R['M_hi']:.12f}] | {R['lambda']:.12f} | {R['criterion']} | {v} | {R['gap_lo']:.3e} | {R['M_hi']-R['M_lo']:.1e} | {R['seconds']}")
    else:
        stats["nlm"] += 1
        L.append(f"{R['m']} {R['T']} {R['n']} | n<m | [{R['M_lo']:.12f},{R['M_hi']:.12f}] | | | | | | {R['seconds']}")
L.append(f"\nTOTAL cases: {len(rows)}; stats: {stats}")
out = "\n".join(L)
print(out)
open("out_check01_summary.txt", "w").write(out + "\n")

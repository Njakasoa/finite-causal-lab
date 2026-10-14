#!/usr/bin/env python3
"""Cross-check reports/claims.json, registry_before.json, catalogue_english.json, main claim map and supplement text."""
import json, hashlib, re, sys, collections
from pathlib import Path
REPO = Path(sys.argv[1]); S = REPO / "experiments/lab_scientific_review_20261014"
R = json.load(open(REPO / "reports/claims.json")); RB = json.load(open(S / "registry_before.json"))
C = json.load(open(S / "catalogue_english.json")); M = json.load(open(S / "main_claim_map_english.json"))
sup = (REPO / "manuscripts/lab_review/supplement_v0_1.tex").read_text(encoding="utf-8")
main = (REPO / "manuscripts/lab_review/main_v0_1.tex").read_text(encoding="utf-8")
out = {}
rids = [c["id"] for c in R["claims"]]; cids = [e["id"] for e in C["entries"]]
out["registry_claims"] = len(rids); out["registry_unique"] = len(set(rids))
out["catalogue_entries"] = len(cids); out["catalogue_unique"] = len(set(cids))
out["same_ids_same_order"] = rids == cids
out["ids_only_registry"] = sorted(set(rids) - set(cids)); out["ids_only_catalogue"] = sorted(set(cids) - set(rids))
# registry_before vs now: claims identical?
out["claims_unchanged_since_registry_before"] = RB["claims"] == R["claims"]
out["registry_top_level_changes"] = {k: (len(RB.get(k, [])) if isinstance(RB.get(k), list) else RB.get(k), len(R[k]) if isinstance(R[k], list) else R[k]) for k in R if RB.get(k) != R[k]}
# prefix preserved for append-only lists
out["append_only_prefix_preserved"] = {k: R[k][:len(RB[k])] == RB[k] for k in R if isinstance(R[k], list) and isinstance(RB.get(k), list)}
# pointers, evidence, statement hash
bad_ptr, bad_ev, bad_hash, hash_mode = [], [], [], collections.Counter()
for i, e in enumerate(C["entries"]):
    ptr = e.get("registry_pointer"); idx = int(ptr.split("/")[-1])
    rc = R["claims"][idx]
    if rc["id"] != e["id"]: bad_ptr.append(e["id"])
    if rc.get("evidence") != e.get("evidence"): bad_ev.append(e["id"])
    st = rc["statement"]
    cands = {"utf8": hashlib.sha256(st.encode()).hexdigest(),
             "json": hashlib.sha256(json.dumps(st, ensure_ascii=False).encode()).hexdigest()}
    m = [k for k, v in cands.items() if v == e.get("source_statement_sha256")]
    if m: hash_mode[m[0]] += 1
    else: bad_hash.append(e["id"])
out["bad_registry_pointer"] = bad_ptr; out["evidence_differs"] = bad_ev
out["statement_hash_mode"] = hash_mode; out["statement_hash_unmatched"] = bad_hash[:20]; out["statement_hash_unmatched_n"] = len(bad_hash)
# families
fam = C["families"]; famids = [x for f in fam for x in f["claim_ids"]]
out["families"] = {f["code"]: f["count"] for f in fam}
out["family_count"] = len(fam); out["family_sum"] = sum(f["count"] for f in fam)
out["family_counts_consistent"] = all(f["count"] == len(f["claim_ids"]) for f in fam)
out["family_partition_exact"] = sorted(famids) == sorted(cids) and len(famids) == len(set(famids))
out["entry_family_consistent"] = all(e["id"] in next(f["claim_ids"] for f in fam if f["code"] == e["family"]) for e in C["entries"])
# status mapping heuristics: French registry tokens vs English status
tokens = collections.Counter(s for c in R["claims"] for s in c["status"])
out["registry_status_tokens"] = tokens.most_common()
def flags_fr(st):
    s = " ".join(st).lower()
    return {"lean": "lean" in s or "formalis" in s, "open": any(w in s for w in ["ouvert", "conjecture", "non établi", "non démontré"]),
            "refuted": any(w in s for w in ["réfut", "contre-exemple", "faux", "rétract", "infirm"]),
            "analytic": "analytiquement" in s or "démontré" in s, "numeric": "numérique" in s or "découverte" in s}
def flags_en(s):
    s = s.lower()
    return {"lean": "lean" in s or "formaliz" in s or "compiled" in s, "open": any(w in s for w in ["open", "conjecture", "not established", "unproved", "not proved"]),
            "refuted": any(w in s for w in ["refut", "counterexample", "false", "retract", "disproved", "withdrawn"]),
            "analytic": "analytic" in s or "proof" in s or "proved" in s, "numeric": "numerical" in s or "discovery" in s}
mism = collections.defaultdict(list)
for rc, e in zip(R["claims"], C["entries"]):
    a, b = flags_fr(rc["status"]), flags_en(e["status_en"])
    for k in a:
        if a[k] != b[k]: mism[k].append((rc["id"], rc["status"], e["status_en"][:200]))
out["status_flag_mismatch_counts"] = {k: len(v) for k, v in mism.items()}
out["status_flag_mismatch_examples"] = {k: v[:4] for k, v in mism.items()}
# supplement coverage of ids
sup_ids = set(re.findall(r"FCL-\d{3}", sup)); main_ids = set(re.findall(r"FCL-\d{3}", main))
out["supplement_ids_cited"] = len(sup_ids); out["supplement_missing_ids"] = sorted(set(cids) - sup_ids)
out["supplement_unknown_ids"] = sorted(sup_ids - set(cids)); out["main_ids_cited"] = sorted(main_ids)
out["main_unknown_ids"] = sorted(main_ids - set(cids))
# main claim map
out["main_claim_map_keys"] = list(M.keys())[:30]
json.dump(out, sys.stdout, ensure_ascii=False, indent=1, default=str)

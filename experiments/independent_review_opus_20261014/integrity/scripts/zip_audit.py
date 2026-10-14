#!/usr/bin/env python3
"""Compare the extracted bundle against its manifest and against the live repository (read-only)."""
import hashlib, json, sys, collections
from pathlib import Path
EX = Path(sys.argv[1]); REPO = Path(sys.argv[2])
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
man = json.loads((EX / "bundle_manifest.json").read_text())
files = man["files_sha256"]
present = {str(p.relative_to(EX)) for p in EX.rglob("*") if p.is_file()}
res = collections.Counter(); bad = []; repo_diff = []; repo_missing = []
for rel, h in files.items():
    p = EX / rel
    if not p.is_file():
        bad.append(("MISSING_IN_ZIP", rel)); continue
    cur = sha(p)
    if cur != h: bad.append(("MANIFEST_MISMATCH", rel))
    else: res["manifest_ok"] += 1
    rp = REPO / rel
    if not rp.is_file(): repo_missing.append(rel)
    elif sha(rp) != cur: repo_diff.append(rel)
extra = sorted(present - set(files))
print(json.dumps({"manifest_keys": list(man.keys()), "manifest_entries": len(files), "present_files": len(present),
  "counts": res, "bad": bad, "extra_not_in_manifest": extra,
  "differs_from_repo": repo_diff, "missing_from_repo": repo_missing}, indent=1, default=str))

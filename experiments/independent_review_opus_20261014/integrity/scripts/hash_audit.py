#!/usr/bin/env python3
"""Recompute deliverable hashes and cross-check every sha256 recorded in session JSON files."""
import hashlib, json, os, re, sys
from pathlib import Path

REPO = Path(sys.argv[1])
SESSION = REPO / "experiments/lab_scientific_review_20261014"
DELIV = REPO / "manuscripts/lab_review"
HEX = re.compile(r"\b[0-9a-f]{64}\b")

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

current = {p.name: sha(p) for p in sorted(DELIV.iterdir()) if p.is_file()}
by_hash = {v: k for k, v in current.items()}

def walk(obj, path, parent):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(k, str) and HEX.fullmatch(k):
                yield path + [k], k, obj
            yield from walk(v, path + [k], obj)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk(v, path + [i], obj)
    elif isinstance(obj, str):
        for m in HEX.findall(obj):
            yield path, m, parent

names = list(current)
results = []
files = sorted(SESSION.rglob("*.json"))
for f in files:
    if "__pycache__" in f.parts:
        continue
    try:
        data = json.loads(f.read_text(encoding="utf-8"))
    except Exception as e:
        results.append({"file": str(f.relative_to(REPO)), "error": repr(e)})
        continue
    for path, h, parent in walk(data, [], None):
        ctx = json.dumps(parent, ensure_ascii=False)[:4000] if parent is not None else ""
        pstr = "/".join(map(str, path))
        mentioned = [n for n in names if n in pstr or (n in ctx)]
        if h in by_hash:
            status = "MATCH"
            target = by_hash[h]
        elif mentioned:
            # Only flag if the key path itself names a deliverable, or the hash key looks like a sha field adjacent to a path
            target = ",".join(mentioned)
            status = "OTHER_HASH_NEAR_DELIVERABLE"
        else:
            continue
        results.append({"file": str(f.relative_to(REPO)), "mtime": os.path.getmtime(f),
                        "json_path": pstr, "hash": h, "status": status, "target": target})

out = {"current": current,
       "mtimes": {p.name: os.path.getmtime(p) for p in DELIV.iterdir()},
       "records": results}
print(json.dumps(out, indent=1))

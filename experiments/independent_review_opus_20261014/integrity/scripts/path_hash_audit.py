#!/usr/bin/env python3
"""For each JSON under the session dir, find (path -> sha256) associations and compare to current files."""
import hashlib, json, os, re, sys
from pathlib import Path

REPO = Path(sys.argv[1])
roots = [Path(a) for a in sys.argv[2:]]
HEX = re.compile(r"^[0-9a-f]{64}$")
cache = {}
def sha(p):
    if p not in cache:
        cache[p] = hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None
    return cache[p]

def resolve(s):
    if not isinstance(s, str) or len(s) > 400 or "\n" in s:
        return None
    for base in (REPO, REPO / "experiments/lab_scientific_review_20261014"):
        p = (base / s) if not s.startswith("/") else Path(s)
        try:
            if p.is_file():
                return p
        except OSError:
            pass
    return None

out = []
def check(f, jpath, pathstr, h):
    p = resolve(pathstr)
    if p is None:
        out.append(dict(file=f, jpath=jpath, path=pathstr, recorded=h, status="PATH_MISSING_OR_NOT_RESOLVABLE"))
        return
    cur = sha(p)
    out.append(dict(file=f, jpath=jpath, path=str(p.relative_to(REPO)) if str(p).startswith(str(REPO)) else str(p),
                    recorded=h, current=cur, status="MATCH" if cur == h else "MISMATCH",
                    target_mtime=os.path.getmtime(p)))

def walk(obj, jp, f):
    if isinstance(obj, dict):
        # key=path, value=hash
        for k, v in obj.items():
            if isinstance(v, str) and HEX.match(v) and ("/" in k or "." in k) and not k.endswith("sha256"):
                check(f, jp + "/" + k, k, v)
        # sibling path + sha fields
        pathkeys = [k for k in obj if k in ("path", "file", "source", "target", "pdf", "tex", "relative_path", "name") and isinstance(obj[k], str)]
        shakeys = [k for k in obj if isinstance(obj[k], str) and HEX.match(obj[k]) and ("sha" in k.lower() or "hash" in k.lower())]
        if len(pathkeys) >= 1 and len(shakeys) == 1:
            check(f, jp + "{" + pathkeys[0] + "," + shakeys[0] + "}", obj[pathkeys[0]], obj[shakeys[0]])
        # foo / foo_sha256 pairs
        for k, v in obj.items():
            if k.endswith("_sha256") and isinstance(v, str) and HEX.match(v):
                base = k[:-7]
                if isinstance(obj.get(base), str):
                    check(f, jp + "{" + base + "," + k + "}", obj[base], v)
        for k, v in obj.items():
            walk(v, jp + "/" + str(k), f)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            walk(v, jp + f"[{i}]", f)

for root in roots:
    files = [root] if root.is_file() else sorted(root.rglob("*.json"))
    for fp in files:
        if "__pycache__" in fp.parts:
            continue
        try:
            data = json.loads(fp.read_text(encoding="utf-8"))
        except Exception as e:
            out.append(dict(file=str(fp), status="JSON_ERROR", error=repr(e)))
            continue
        walk(data, "", str(fp.relative_to(REPO)))
json.dump(out, sys.stdout, indent=1)

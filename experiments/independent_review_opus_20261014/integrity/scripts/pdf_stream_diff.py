#!/usr/bin/env python3
"""Inflate every stream of two PDFs and report which decompressed streams differ (and how)."""
import re, sys, zlib
def streams(path):
    d = open(path, "rb").read(); out = []
    for m in re.finditer(rb"stream\r?\n", d):
        s = m.end(); e = d.find(b"endstream", s)
        try: out.append(zlib.decompress(d[s:e]))
        except Exception: out.append(d[s:e])
    tail = d[d.rfind(b"trailer") if b"trailer" in d else -400:]
    return out, d
a, da = streams(sys.argv[1]); b, db = streams(sys.argv[2])
print("streams", len(a), len(b))
for i, (x, y) in enumerate(zip(a, b)):
    if x != y:
        j = next(k for k in range(min(len(x), len(y))) if x[k] != y[k]) if min(len(x),len(y)) and any(x[k]!=y[k] for k in range(min(len(x),len(y)))) else min(len(x),len(y))
        print("stream", i, "len", len(x), len(y), "first diff", j)
        print("  A:", x[max(0,j-80):j+80]); print("  B:", y[max(0,j-80):j+80])
ida = re.findall(rb"/ID\s*\[[^\]]*\]", da); idb = re.findall(rb"/ID\s*\[[^\]]*\]", db)
print("IDs", ida[:1], idb[:1])

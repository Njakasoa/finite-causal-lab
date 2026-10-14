#!/usr/bin/env python3
"""Extract PDF metadata and text with the installed pypdf (read-only); report '??' and fonts/images."""
import sys, json
from pypdf import PdfReader
src, out = sys.argv[1], sys.argv[2]
r = PdfReader(src)
meta = {k: str(v) for k, v in (r.metadata or {}).items()}
pages = [p.extract_text() or "" for p in r.pages]
open(out, "w", encoding="utf-8").write("\n\f\n".join(pages))
q = [(i + 1, t[max(0, t.find("??") - 60): t.find("??") + 20]) for i, t in enumerate(pages) if "??" in t]
xobj = 0
for p in r.pages:
    res = p.get("/Resources") or {}
    xo = res.get("/XObject") if hasattr(res, "get") else None
    if xo: xobj += len(xo)
print(json.dumps({"file": src, "pages": len(r.pages), "metadata": meta, "pages_with_??": q[:20],
                  "xobjects": xobj, "chars": sum(map(len, pages)),
                  "mediabox_first": [float(x) for x in r.pages[0].mediabox]}, ensure_ascii=False, indent=1))

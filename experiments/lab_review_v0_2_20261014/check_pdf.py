"""Text-level checks of the v0.2 PDFs (pypdf, read-only)."""
import sys, json, hashlib, unicodedata
from pypdf import PdfReader
out = {}
checks = {
 "main": ["O_t", "Kubjas", "Friedland", "Budroni", "FCL-053", "exact rational check", "for any T", "measurable singletons", "Z. Wang", "simple graphs"],
 "supplement": ["Version 0.2", "physical_global_pb", "Budroni", "Friedland", "Reviewer notes", "FCL-165", "Absent categories", "Gr", "3008137596435651958", "symmetric block representation"],
}
for k in ("main", "supplement"):
    pdf = f"build/{k}/{k}_v0_2.pdf"
    rd = PdfReader(pdf)
    text = unicodedata.normalize("NFKC", "\n".join(pg.extract_text() or "" for pg in rd.pages))
    flat = " ".join(text.split())
    out[k] = {"pages": len(rd.pages), "sha256": hashlib.sha256(open(pdf, "rb").read()).hexdigest(),
              "qq": text.count("??"), "metadata": {str(a): str(b) for a, b in (rd.metadata or {}).items()},
              "missing": [c for c in checks[k] if c.replace(" ", "") not in flat.replace(" ", "")]}
    open(f"build/{k}/{k}_v0_2.txt", "w").write(text)
print(json.dumps(out, indent=1))

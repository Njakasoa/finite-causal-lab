#!/usr/bin/env python3
"""Stdlib-only PDF probe: count /Type/Page objects (inflating streams) and dump Info dictionary strings."""
import re, sys, zlib
for path in sys.argv[1:]:
    data = open(path, "rb").read()
    chunks = [data]
    for m in re.finditer(rb"stream\r?\n", data):
        start = m.end(); end = data.find(b"endstream", start)
        try: chunks.append(zlib.decompress(data[start:end]))
        except Exception: pass
    blob = b"\n".join(chunks)
    pages = len(re.findall(rb"/Type\s*/Page(?![s\w])", blob))
    counts = re.findall(rb"/Type\s*/Pages\b[^>]*?/Count\s+(\d+)|/Count\s+(\d+)[^>]*?/Type\s*/Pages\b", blob)
    info = {k.decode(): v[:120] for k, v in re.findall(rb"/(Author|Creator|Producer|Title|Subject|Keywords|CreationDate|ModDate)\s*(\([^)]*\)|<[0-9A-Fa-f]+>)", blob)}
    xmp = b"x:xmpmeta" in blob
    print(path, "page_objects", pages, "Pages/Count", counts[:3], "info", info, "xmp", xmp, "header", data[:8])

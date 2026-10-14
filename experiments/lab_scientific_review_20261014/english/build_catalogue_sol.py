#!/usr/bin/env python3
"""Build source-pinned English editorial catalogues for FCL-081..262."""
from __future__ import annotations
import hashlib,json
from pathlib import Path
import catalogue_translation_sol as tr

HERE=Path(__file__).resolve().parent
LAB=HERE.parent
inventory=json.loads(tr.SOURCE.read_text(encoding="utf-8"))
assert hashlib.sha256(tr.SOURCE.read_bytes()).hexdigest()==tr.SOURCE_SHA
assert inventory["source_registry_sha256"]=="ef26b550e1212695c62cd77cb421354a50e2257c7fd98e146ec7d18399190320"
def build(lo:int,hi:int)->Path:
    expected=set(range(lo,hi+1))
    assert expected<=set(tr.ROWS),sorted(expected-set(tr.ROWS))
    rows=[]
    for number in range(lo,hi+1):
        original=tr.claims[number-1]
        assert original["id"]==f"FCL-{number:03d}"
        statement,hypotheses,status=tr.ROWS[number]
        assert statement and hypotheses and status
        rows.append({
            "id":original["id"],
            "statement_en":statement,
            "hypotheses_en":hypotheses,
            "status_en":status
        })
    payload={
        "kind":"editorial_english_catalogue",
        "language":"en",
        "range":f"FCL-{lo:03d}..FCL-{hi:03d}",
        "source_inventory":"experiments/lab_scientific_review_20261014/scope/inventory_sol.json",
        "source_inventory_sha256":tr.SOURCE_SHA,
        "source_registry":inventory["source_registry"],
        "source_registry_sha256":inventory["source_registry_sha256"],
        "reading_rule":"This is an editorial English translation of bounded local claims, not a new scientific assertion. A = analytic proof; X = exact finite check; L = compiled Lean in the stated scope; Lp = partial compilation; CE = counterexample. The original French record retains detailed evidence and historical validation logs.",
        "claims":rows
    }
    out=HERE/f"catalogue_english_{lo:03d}_{hi:03d}.json"
    out.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    return out
for lo,hi in [(81,160),(161,262)]:
    if set(range(lo,hi+1))<=set(tr.ROWS):
        out=build(lo,hi)
        print(out,hashlib.sha256(out.read_bytes()).hexdigest())

#!/usr/bin/env python3
"""Generate the exact G042 audit from an independently reviewed inventory."""
from pathlib import Path
import hashlib
import importlib.util
import json
import re
import sys

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
FORMAL = REPO / "formal/degree_six"
AUDIT_MODULE = "GeneralCausalRobustnessAudit"
OLD_GENERATOR = REPO / "experiments/lean_general_causal_horizon_20261014/generate_audit.py"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def declarations(modules):
    # The nested-comment parser is already frozen in G041. Check its actual
    # pin against that certificate, not against a copied approximate parser.
    prior = json.loads((REPO / "experiments/lean_global_20261012/validation_041/verification.json").read_text())
    assert sha(OLD_GENERATOR) == prior["source_sha256"][str(OLD_GENERATOR.relative_to(REPO))]
    spec = importlib.util.spec_from_file_location("g041_comment_parser", OLD_GENERATOR)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    result, counts = [], {}
    for module in modules:
        source = helper.strip_comments((FORMAL / "DegreeSix" / (module + ".lean")).read_text())
        assert "set_option autoImplicit false" in source
        assert not re.search(r"\b(sorry|admit|axiom|native_decide|unsafe)\b", source)
        stack, local = [], []
        for line in source.splitlines():
            start = re.fullmatch(r"\s*(namespace|section)\s+(\S+)\s*", line)
            end = re.fullmatch(r"\s*end\s+(\S+)\s*", line)
            item = re.match(r"^\s*(?:@\[[^\n]*?\]\s*)*(?:theorem|lemma)\s+([\w][\w']*)", line)
            if start:
                stack.append((start[1], start[2]))
            elif end:
                assert stack and stack[-1][1] == end[1], (module,line,stack)
                stack.pop()
            elif item:
                assert stack, (module,line)
                local.append(".".join([name for kind,name in stack if kind == "namespace"]+[item[1]]))
        assert not stack, (module,stack)
        counts[module] = len(local)
        result.extend(local)
    assert result and len(result) == len(set(result))
    return result, counts


def source_text():
    inventory = json.loads((HERE / "reviewed_inventory.json").read_text())
    assert inventory["status"] == "ROOT_ACCEPTED_COMPILED_G042_INVENTORY"
    modules = inventory["proof_modules"]
    assert modules and len(modules) == len(set(modules))
    names, counts = declarations(modules)
    assert names == inventory["declarations"] and counts == inventory["counts"]
    assert len(names) == inventory["public_declarations"]
    positions = {module:i for i,module in enumerate(modules)}
    for module in modules:
        path = FORMAL / "DegreeSix" / (module + ".lean")
        assert sha(path) == inventory["sources_sha256"][str(path.relative_to(REPO))]
        for dependency in re.findall(r"^import DegreeSix\.(\w+)",path.read_text(),re.M):
            assert dependency not in positions or positions[dependency] < positions[module]
    return ("\n".join("import DegreeSix."+module for module in modules)+
            "\n\nset_option autoImplicit false\n\n"+
            "\n".join("#check @"+name+"\n#print axioms "+name for name in names)+"\n")


def main():
    assert sys.argv[1:] in ([],["--check"])
    expected = source_text()
    path = FORMAL / "DegreeSix" / (AUDIT_MODULE+".lean")
    if sys.argv[1:]:
        assert path.read_text() == expected
    else:
        assert not path.exists(), "The audit source is immutable after generation"
        path.write_text(expected)
    print("PASS_G042_REVIEWED_AUDIT_SOURCE")


if __name__ == "__main__":
    main()

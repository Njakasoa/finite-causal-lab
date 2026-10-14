#!/usr/bin/env python3
"""Prepare the G040 audit; generation/check remain owner-gated.

The owner accepted the eleven proof modules and 69 public theorems below.
Generation still requires the owner's separate execution authorization.
This file currently creates no LeanAudit and performs no compilation.
"""
from pathlib import Path
import json
import re
import sys

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
ROOT = REPO / "formal/degree_six"

# Final inventory accepted by the owner on 14 October 2026.
ANNOUNCED_PROOFS = (
    "GeneralQuadraticEnergy",
    "GeneralQuadraticPseudoInverse",
    "GeneralTensorIGKernelGeometry",
    "GeneralTensorIGKernelEnergy",
    "GeneralTensorIGPseudoInverseEnergy",
    "GeneralTensorIGEnergyPositivity",
    "GeneralTensorGHClassPositivity",
    "GeneralTensorGHClassZeroRecovery",
    "GeneralTensorInversePowerLimits",
    "GeneralTensorGHClassConsequences",
    "GeneralTensorGHClassAsymptotics",
)
CONDITIONAL_REVIEWED_PROOFS = ()
FINAL_PROOF_MODULES = (
    "GeneralQuadraticEnergy",
    "GeneralQuadraticPseudoInverse",
    "GeneralTensorIGKernelGeometry",
    "GeneralTensorIGKernelEnergy",
    "GeneralTensorIGPseudoInverseEnergy",
    "GeneralTensorIGEnergyPositivity",
    "GeneralTensorGHClassPositivity",
    "GeneralTensorGHClassZeroRecovery",
    "GeneralTensorInversePowerLimits",
    "GeneralTensorGHClassConsequences",
    "GeneralTensorGHClassAsymptotics",
)
FINAL_PUBLIC_DECLARATION_COUNT = 69
FINAL_INVENTORY_CONFIRMED = True
GENERATION_AUTHORIZED = True

# Provisional until the owner confirms the full research scope.
AUDIT = "GeneralClassPositivityKernelAudit"


def require_final_inventory():
    if not FINAL_INVENTORY_CONFIRMED:
        raise RuntimeError(
            "G040 inventory is provisional; wait for the final reviewed "
            "proof/declaration inventory before generating or checking."
        )
    if FINAL_PUBLIC_DECLARATION_COUNT is None:
        raise RuntimeError("final G040 public theorem count is unset")
    assert type(FINAL_PUBLIC_DECLARATION_COUNT) is int
    assert FINAL_PUBLIC_DECLARATION_COUNT > 0
    modules = tuple(FINAL_PROOF_MODULES)
    allowed = set(ANNOUNCED_PROOFS) | set(CONDITIONAL_REVIEWED_PROOFS)
    assert modules and len(modules) == len(set(modules))
    assert set(modules) <= allowed, sorted(set(modules) - allowed)
    return modules


def strip_comments(source):
    """G039 parser: strip line/nested block comments, preserving strings."""
    out = []
    i = 0
    depth = 0
    in_string = False
    escaped = False
    while i < len(source):
        pair = source[i:i + 2]
        char = source[i]
        if in_string:
            if depth == 0:
                out.append(char)
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False
            i += 1
            continue
        if depth:
            if pair == "/-":
                depth += 1
                i += 2
            elif pair == "-/":
                depth -= 1
                i += 2
            else:
                if char == "\n":
                    out.append("\n")
                i += 1
            continue
        if pair == "/-":
            depth = 1
            i += 2
        elif pair == "--":
            while i < len(source) and source[i] != "\n":
                i += 1
        elif char == '"':
            in_string = True
            out.append(char)
            i += 1
        else:
            out.append(char)
            i += 1
    assert depth == 0, "unterminated Lean block comment"
    return "".join(out)


def ordered_modules():
    modules = require_final_inventory()
    positions = {module: index for index, module in enumerate(modules)}
    missing = [module for module in modules
               if not (ROOT / "DegreeSix" / (module + ".lean")).exists()]
    assert not missing, ("final G040 proof sources are missing", missing)
    members = set(modules)
    baseline = json.loads((SESSION / "baseline.json").read_text())
    assert not {"DegreeSix." + name for name in members} & set(
        baseline["previous_builds"]
    ), "a preserved G039 module must not be counted as new"
    for module in modules:
        source = (ROOT / "DegreeSix" / (module + ".lean")).read_text()
        imports = set(re.findall(r"^import DegreeSix\.(\w+)", source, re.M)) & members
        late = [dep for dep in imports if positions[dep] >= positions[module]]
        assert not late, (module, "non-topological proof order", sorted(late))
    return list(modules)


def names():
    modules = ordered_modules()
    result = []
    # Identical public theorem/lemma parser to G039: Unicode names and
    # inline/preceding attributes are accepted; private declarations excluded.
    declaration = re.compile(
        r"^\s*(?:@\[[^\n]*?\]\s*)*(?:theorem|lemma)\s+([\w][\w']*)"
    )
    for module in modules:
        stack = []
        source = strip_comments(
            (ROOT / "DegreeSix" / (module + ".lean")).read_text()
        )
        for line in source.splitlines():
            namespace = re.fullmatch(r"\s*namespace\s+(\S+)\s*", line)
            if namespace:
                stack.append(namespace[1])
                continue
            ending = re.fullmatch(r"\s*end\s+(\S+)\s*", line)
            if ending:
                assert stack and stack[-1] == ending[1], (module, line, stack)
                stack.pop()
                continue
            found = declaration.match(line)
            if found:
                assert stack, (module, line)
                result.append(".".join(stack + [found[1]]))
        assert not stack, (module, stack)
    assert len(result) == len(set(result)), "duplicate public theorem name"
    assert len(result) == FINAL_PUBLIC_DECLARATION_COUNT, (
        len(result), FINAL_PUBLIC_DECLARATION_COUNT
    )
    return result


def source_text():
    modules = ordered_modules()
    declarations = names()
    source = "\n".join("import DegreeSix." + module for module in modules)
    source += "\n\nset_option autoImplicit false\n\n"
    source += "\n".join(
        "#check @" + name + "\n#print axioms " + name
        for name in declarations
    ) + "\n"
    return source


def main():
    assert sys.argv[1:] in ([], ["--check"])
    require_final_inventory()
    if not GENERATION_AUTHORIZED:
        raise RuntimeError("G040 audit generation/check remains owner-gated.")
    expected = source_text()
    path = ROOT / "DegreeSix" / (AUDIT + ".lean")
    if sys.argv[1:] == ["--check"]:
        assert path.read_text() == expected
    else:
        path.write_text(expected)
    print(f"PASS: {len(ordered_modules())} proof modules, "
          f"{len(names())} public theorem signatures/axioms")


if __name__ == "__main__":
    main()

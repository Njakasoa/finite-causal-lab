#!/usr/bin/env python3
"""Generate the G039 theorem audit after the owner authorizes the workflow.

The final proof inventory and declaration count are recorded below. Audit
generation remains explicitly gated until the owner signals the next step.
"""
from pathlib import Path
import re
import sys

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
ROOT = REPO / "formal/degree_six"

ANNOUNCED_PROOFS = (
    "GeneralRationalAffineDensity",
    "GeneralTensorIGRationalDensity",
    "GeneralTensorIGRationalEnergy",
    "GeneralTensorAMGMDefect",
    "GeneralTensorGHAmplitudeLocalization",
    "GeneralTensorMaximizerAmplitudeRepresentation",
    "GeneralTensorMaximizerAmplitudeBounds",
    "GeneralTensorMaximizerIGUpper",
    "GeneralTensorGHNormLimsup",
    "GeneralTensorIGPositiveApproximation",
)

CONDITIONAL_REVIEWED_PROOFS = (
    "GeneralTensorGHClassUpper",
    "GeneralTensorGHClassLimit",
)
FINAL_PROOF_MODULES = ANNOUNCED_PROOFS + CONDITIONAL_REVIEWED_PROOFS
FINAL_PUBLIC_DECLARATION_COUNT = 80
FINAL_INVENTORY_CONFIRMED = True
GENERATION_AUTHORIZED = True

AUDIT = "GeneralRationalDensityClassLimitAudit"


def require_final_inventory():
    if not FINAL_INVENTORY_CONFIRMED:
        raise RuntimeError(
            "G039 inventory is provisional; wait for the final reviewed "
            "proof/declaration inventory before generating or checking."
        )
    if FINAL_PROOF_MODULES is None or FINAL_PUBLIC_DECLARATION_COUNT is None:
        raise RuntimeError("final G039 modules and declaration count are unset")
    modules = tuple(FINAL_PROOF_MODULES)
    allowed = set(ANNOUNCED_PROOFS) | set(CONDITIONAL_REVIEWED_PROOFS)
    assert modules and len(modules) == len(set(modules))
    assert modules == ANNOUNCED_PROOFS + CONDITIONAL_REVIEWED_PROOFS
    assert set(modules) <= allowed, sorted(set(modules) - allowed)
    assert FINAL_PUBLIC_DECLARATION_COUNT == 80
    return modules


def strip_comments(source):
    """Remove Lean line/nested block comments without touching string text."""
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
    missing = [
        module for module in modules
        if not (ROOT / "DegreeSix" / (module + ".lean")).exists()
    ]
    assert not missing, ("final G039 proof sources are missing", missing)
    members = set(modules)
    for module in modules:
        source = (ROOT / "DegreeSix" / (module + ".lean")).read_text()
        imports = set(re.findall(r"^import DegreeSix\.(\w+)", source, re.M)) & members
        late = [dep for dep in imports if positions[dep] >= positions[module]]
        assert not late, (module, "non-topological proof order", sorted(late))
    return list(modules)


def names():
    modules = ordered_modules()
    result = []
    # Keep the Unicode-identifier and declaration-attribute parser identical
    # to G038. It recognizes inline or preceding-line attributes and excludes
    # private theorem/lemma declarations.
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
        raise RuntimeError(
            "G039 audit generation/check remains gated pending the owner's signal."
        )
    expected = source_text()
    path = ROOT / "DegreeSix" / (AUDIT + ".lean")
    if sys.argv[1:] == ["--check"]:
        assert path.read_text() == expected
    else:
        path.write_text(expected)
    print(
        f"PASS: {len(ordered_modules())} proof modules, "
        f"{len(names())} public theorem signatures/axioms"
    )


if __name__ == "__main__":
    main()

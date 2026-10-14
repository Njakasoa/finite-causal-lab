#!/usr/bin/env python3
"""Generate the public theorem audit for G038 singular regularization."""
from pathlib import Path
import re
import sys

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
ROOT = REPO / "formal/degree_six"

# Reviewed topological order. Keep this list explicit and update it only after
# the final source/import inventory is confirmed.
EXPECTED_PROOFS = (
    "GeneralTensorIGFeasibleMix",
    "GeneralTensorIGEnergyDomination",
    "GeneralTensorExceptionalKernelCounterexample",
    "GeneralTensorIGSingularRegularization",
    "GeneralTensorExceptionalCanonicalKernel",
    "GeneralTensorIGOrientationData",
    "GeneralTensorIGOrientationTransport",
    "GeneralTensorIGCanonicalOrientation",
    "GeneralTensorIGOrientedIncrement",
    "GeneralTensorIGOrientedRecovery",
)
AUDIT = "GeneralSingularRegularizationAudit"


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
    positions = {module: index for index, module in enumerate(EXPECTED_PROOFS)}
    assert len(positions) == len(EXPECTED_PROOFS), "duplicate proof module"
    missing = [
        module for module in EXPECTED_PROOFS
        if not (ROOT / "DegreeSix" / (module + ".lean")).exists()
    ]
    assert not missing, ("required G038 proof sources are missing", missing)
    assert len(EXPECTED_PROOFS) == 10
    members = set(EXPECTED_PROOFS)
    for module in EXPECTED_PROOFS:
        source = (ROOT / "DegreeSix" / (module + ".lean")).read_text()
        imports = set(re.findall(r"^import DegreeSix\.(\w+)", source, re.M)) & members
        late = [dep for dep in imports if positions[dep] >= positions[module]]
        assert not late, (module, "non-topological proof order", sorted(late))
    return list(EXPECTED_PROOFS)


MODULES = ordered_modules()
PROOFS = MODULES


def names():
    result = []
    # Attributes such as @[simp] may be inline with the declaration or occupy
    # their own preceding line. Matching the theorem line independently
    # catches both forms; Unicode Lean identifiers are included, while
    # private theorem/lemma declarations stay excluded.
    declaration = re.compile(
        r"^\s*(?:@\[[^\n]*?\]\s*)*(?:theorem|lemma)\s+([\w][\w']*)"
    )
    for module in MODULES:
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
    return result


def source_text():
    declarations = names()
    source = "\n".join("import DegreeSix." + module for module in MODULES)
    source += "\n\nset_option autoImplicit false\n\n"
    source += "\n".join(
        "#check @" + name + "\n#print axioms " + name
        for name in declarations
    ) + "\n"
    return source


def main():
    declarations = names()
    source = source_text()
    path = ROOT / "DegreeSix" / (AUDIT + ".lean")
    if sys.argv[1:] == ["--check"]:
        assert path.read_text() == source
    else:
        assert not sys.argv[1:]
        path.write_text(source)
    print(
        f"PASS: {len(MODULES)} proof modules, "
        f"{len(declarations)} public theorem signatures/axioms"
    )


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""G041 Lean audit generator; generation is owner-gated and disabled."""
from pathlib import Path
import json
import re
import sys

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
ROOT = REPO / "formal/degree_six"

# Owner-accepted final inventory. Generation remains separately gated below.
PROVISIONAL_PROOF_MODULES = (
    "GeneralCausalCalendarData",
    "GeneralCausalDomination",
    "GeneralCausalModel",
    "GeneralTensorD6Identification",
    "GeneralCausalCalendarTensor",
    "GeneralCausalConstantBound",
    "GeneralCausalOperationalContract",
    "GeneralCausalCalendarRealization",
    "GeneralCausalCalendarSpectralBound",
    "GeneralCausalExecution",
    "GeneralCausalNormalForm",
    "GeneralCausalCalendarSpectralAttainment",
    "GeneralCausalControlledCalendar",
    "GeneralCausalD6Bridge",
    "GeneralCausalSpectralLowerBound",
    "GeneralCausalCalendarSpectralOptimality",
    "GeneralCausalOperationalLowerBound",
    "GeneralCausalOperationalMinimax",
    "GeneralCausalOptimalSuccess",
    "GeneralCausalModularContract",
    "GeneralCausalClassLimits",
    "GeneralCausalAsymptoticBounds",
    "GeneralCausalPreparationMinimax",
)
PENDING_COMPONENTS = (
    "independent Sol audit of the G041 scripts",
    "owner authorization to generate and compile the Lean audit",
    "owner authorization to freeze the reviewed scope and replay validation_041",
)

ANNOUNCED_PROOFS = PROVISIONAL_PROOF_MODULES
CONDITIONAL_REVIEWED_PROOFS = ()
FINAL_PROOF_MODULES = PROVISIONAL_PROOF_MODULES
FINAL_PUBLIC_DECLARATION_COUNT = 166
AUDIT_MODULE = "GeneralCausalHorizonAudit"
FINAL_INVENTORY_CONFIRMED = True
GENERATION_AUTHORIZED = True


def require_final_inventory():
    if not FINAL_INVENTORY_CONFIRMED:
        raise RuntimeError(
            "G041 source/declaration inventory is provisional; wait for the "
            "owner's final review and accepted proof scope."
        )
    if not GENERATION_AUTHORIZED:
        raise RuntimeError("G041 audit generation/check remains owner-gated.")
    if FINAL_PROOF_MODULES is None or FINAL_PUBLIC_DECLARATION_COUNT is None:
        raise RuntimeError("Fill the final G041 modules and declaration count first.")
    if AUDIT_MODULE is None:
        raise RuntimeError("Set the owner-approved G041 audit module name first.")
    assert type(FINAL_PUBLIC_DECLARATION_COUNT) is int
    assert FINAL_PUBLIC_DECLARATION_COUNT > 0
    modules = tuple(FINAL_PROOF_MODULES)
    allowed = set(ANNOUNCED_PROOFS) | set(CONDITIONAL_REVIEWED_PROOFS)
    assert modules and len(modules) == len(set(modules))
    assert set(modules) <= allowed, sorted(set(modules) - allowed)
    assert AUDIT_MODULE not in modules
    return modules


def strip_comments(source):
    """Strip line and nested block comments while preserving Lean strings."""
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
    # Inventory review and audit generation are separate gates. Scope
    # preparation may inspect an accepted inventory while generation remains
    # disabled; main() still requires GENERATION_AUTHORIZED before writing.
    if not FINAL_INVENTORY_CONFIRMED:
        raise RuntimeError("G041 proof inventory is not owner-accepted yet.")
    if FINAL_PROOF_MODULES is None or FINAL_PUBLIC_DECLARATION_COUNT is None:
        raise RuntimeError("Fill the final G041 modules and declaration count first.")
    modules = tuple(FINAL_PROOF_MODULES)
    assert type(FINAL_PUBLIC_DECLARATION_COUNT) is int
    assert FINAL_PUBLIC_DECLARATION_COUNT > 0
    allowed = set(ANNOUNCED_PROOFS) | set(CONDITIONAL_REVIEWED_PROOFS)
    assert modules and len(modules) == len(set(modules))
    assert set(modules) <= allowed, sorted(set(modules) - allowed)
    assert AUDIT_MODULE not in modules
    positions = {module: index for index, module in enumerate(modules)}
    missing = [module for module in modules
               if not (ROOT / "DegreeSix" / (module + ".lean")).is_file()]
    assert not missing, ("final G041 proof sources are missing", missing)
    baseline = json.loads((SESSION / "baseline.json").read_text())
    prior = set(baseline["previous_builds"])
    overlap = {"DegreeSix." + module for module in modules} & prior
    assert not overlap, ("G040 modules cannot be counted as G041", sorted(overlap))
    members = set(modules)
    for module in modules:
        source = (ROOT / "DegreeSix" / (module + ".lean")).read_text()
        imports = set(re.findall(r"^import DegreeSix\.(\w+)", source, re.M)) & members
        late = [dependency for dependency in imports
                if positions[dependency] >= positions[module]]
        assert not late, (module, "non-topological proof order", sorted(late))
    return list(modules)


def names():
    result = []
    declaration = re.compile(
        r"^\s*(?:@\[[^\n]*?\]\s*)*(?:theorem|lemma)\s+([\w][\w']*)"
    )
    for module in ordered_modules():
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
    expected = source_text()
    path = ROOT / "DegreeSix" / (AUDIT_MODULE + ".lean")
    if sys.argv[1:] == ["--check"]:
        assert path.read_text() == expected
    else:
        path.write_text(expected)
    print(f"PASS_G041_AUDIT_SOURCE: {len(ordered_modules())} proof modules, "
          f"{len(names())} declarations")


if __name__ == "__main__":
    main()

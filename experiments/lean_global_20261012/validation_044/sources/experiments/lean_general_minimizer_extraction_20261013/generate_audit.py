#!/usr/bin/env python3
"""Generate the public-signature audit for G037 minimizer extraction."""
from pathlib import Path
import re
import sys

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
ROOT = REPO / "formal/degree_six"

# Explicit topological order. Keep the order reviewed; do not silently sort.
EXPECTED_PROOFS = (
    "GeneralTensorMinimizerExtractionData",
    "GeneralTensorIGVariationalCompactness",
    "GeneralTensorGHMinimizerCompactness",
    "GeneralTensorGHMinimizerOrientation",
    "GeneralTensorGHMinimizerExtraction",
    "GeneralTensorBoundedClusterLower",
    "GeneralTensorGHMinimizerIGCluster",
    "GeneralTensorGHMinimizerUniformExtraction",
    "GeneralTensorGHMinimizerUniformIGCluster",
    "GeneralTensorGHClassVariationalData",
    "GeneralTensorGHClassSeedCluster",
    "GeneralTensorGHClassEnergyAttainment",
    "GeneralTensorGHClassLiminf",
    "GeneralTensorGHClassVariationalLower",
)
PROOFS = tuple(
    module for module in EXPECTED_PROOFS
    if (ROOT / "DegreeSix" / (module + ".lean")).exists()
)
AUDIT = "GeneralMinimizerExtractionAudit"


def ordered_modules():
    positions = {module: index for index, module in enumerate(PROOFS)}
    assert len(positions) == len(PROOFS), "duplicate proof module"
    missing = [
        module for module in EXPECTED_PROOFS
        if not (ROOT / "DegreeSix" / (module + ".lean")).exists()
    ]
    assert not missing, ("required G037 proof sources are missing", missing)
    assert PROOFS == EXPECTED_PROOFS and len(PROOFS) == 14
    members = set(PROOFS)
    for module in PROOFS:
        source = ROOT / "DegreeSix" / (module + ".lean")
        imports = set(re.findall(
            r"^import DegreeSix\.(\w+)", source.read_text(), re.M
        )) & members
        late = [dep for dep in imports if positions[dep] >= positions[module]]
        assert not late, (module, "non-topological proof order", sorted(late))
    return list(PROOFS)


MODULES = ordered_modules()


def names():
    result = []
    for module in MODULES:
        stack = []
        source = (ROOT / "DegreeSix" / (module + ".lean")).read_text()
        source = re.sub(r"/-.*?-/|--[^\n]*", "", source, flags=re.S)
        for line in source.splitlines():
            namespace = re.fullmatch(r"namespace (\S+)", line)
            if namespace:
                stack.append(namespace[1])
            elif line.startswith("end "):
                assert stack and stack[-1] == line[4:], (module, line, stack)
                stack.pop()
            declaration = re.match(r"(?:theorem|lemma) (\w+)", line)
            if declaration:
                assert stack, (module, line)
                result.append(".".join(stack + [declaration[1]]))
        assert not stack, module
    assert len(result) == len(set(result)) and len(result) == 38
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

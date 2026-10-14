#!/usr/bin/env python3
"""Generate the proof-signature audit for the singular IG liminf extension."""
from pathlib import Path
import re
import sys

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
ROOT = REPO / 'formal/degree_six'
EXPECTED_PROOFS = (
    'GeneralTensorAmplitudeTestData',
    'GeneralTensorAmplitudeCentering',
    'GeneralTensorFiniteProductExpansion',
    'GeneralTensorAmplitudeRawLimit',
    'GeneralTensorAmplitudeNormalization',
    'GeneralTensorAmplitudeNormalizedLimit',
    'GeneralTensorAmplitudeEnergy',
    'GeneralTensorIGEnergyCoordinates',
    'GeneralTensorSingularIGLiminf',
    'GeneralTensorGHLimitTensorData',
    'GeneralTensorGHAmplitudeBridge',
    'GeneralTensorGHLimitLayerData',
    'GeneralTensorGHSingularIGLiminf',
)
PROOFS = tuple(
    m for m in EXPECTED_PROOFS
    if (ROOT / 'DegreeSix' / (m + '.lean')).exists())
AUDIT = 'GeneralSingularIGLiminfAudit'




def ordered_modules():
    """Check the explicit review order rather than silently sorting it."""
    positions = {m: i for i, m in enumerate(PROOFS)}
    assert len(positions) == len(PROOFS), 'duplicate proof module'
    missing = [m for m in EXPECTED_PROOFS
               if not (ROOT / 'DegreeSix' / (m + '.lean')).exists()]
    assert not missing, ('required G036 proof sources are not ready', missing)
    assert PROOFS == EXPECTED_PROOFS and len(PROOFS) == 13
    members = set(PROOFS)
    for module in PROOFS:
        source = ROOT / 'DegreeSix' / (module + '.lean')
        imports = set(re.findall(r'^import DegreeSix\.(\w+)',
                                 source.read_text(), re.M)) & members
        late = [dep for dep in imports if positions[dep] >= positions[module]]
        assert not late, (module, 'non-topological proof order', sorted(late))
    return list(PROOFS)


MODULES = ordered_modules()


def names():
    result = []
    for module in MODULES:
        stack = []
        source = (ROOT / 'DegreeSix' / (module + '.lean')).read_text()
        source = re.sub(r'/-.*?-/|--[^\n]*', '', source, flags=re.S)
        for line in source.splitlines():
            ns = re.fullmatch(r'namespace (\S+)', line)
            if ns:
                stack.append(ns[1])
            elif line.startswith('end '):
                assert stack and stack[-1] == line[4:], (module, line, stack)
                stack.pop()
            decl = re.match(r'(?:theorem|lemma) (\w+)', line)
            if decl:
                assert stack, (module, line)
                result.append('.'.join(stack + [decl[1]]))
        assert not stack, module
    assert len(result) == len(set(result)) and result
    return result


def source_text():
    declarations = names()
    source = '\n'.join('import DegreeSix.' + m for m in MODULES)
    source += '\n\nset_option autoImplicit false\n\n'
    source += '\n'.join('#check @' + n + '\n#print axioms ' + n for n in declarations) + '\n'
    return source


def main():
    declarations = names()
    source = source_text()
    path = ROOT / 'DegreeSix' / (AUDIT + '.lean')
    if sys.argv[1:] == ['--check']:
        assert path.read_text() == source
    else:
        assert not sys.argv[1:]
        path.write_text(source)
    print(f'PASS: {len(MODULES)} proof modules, {len(declarations)} public theorem signatures/axioms')


if __name__ == '__main__':
    main()

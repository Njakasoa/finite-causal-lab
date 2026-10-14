#!/usr/bin/env python3
"""Audit a fixed extension; future unrelated sources do not change this lot."""
from pathlib import Path
import re
import sys

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
ROOT = REPO / 'formal/degree_six'
PROOFS = (
    'GeneralTensorGHStabilization', 'GeneralTensorEventualConstruction',
    'GeneralTensorNearStationarity', 'GeneralTensorGlobalCurvature',
    'GeneralTensorGHRootEstimates', 'GeneralTensorQuantitativeChord',
    'GeneralTensorEventualCentrality', 'GeneralTensorWrongMarginGap',
    'GeneralTensorEventualBalance', 'GeneralTensorLayerConstantReference',
    'GeneralTensorEventualNearMinimizers', 'GeneralTensorLayerPoincare',
    'GeneralTensorGHResidualNormBound', 'GeneralTensorGHMatrixException',
    'GeneralTensorConstantActivity', 'GeneralTensorWeightedLayerPoincare',
    'GeneralTensorEventualUpper', 'GeneralTensorEventualMinimizers',
)
AUDIT = 'GeneralEventualGHAudit'



def ordered_modules():
    pending = set(PROOFS)
    result = []
    while pending:
        ready = [m for m in sorted(pending) if not
                 (set(re.findall(r'^import DegreeSix\.(\w+)',
                  (ROOT / 'DegreeSix' / (m + '.lean')).read_text(), re.M)) & pending)]
        assert ready, 'cyclic imports'
        result.extend(ready)
        pending.difference_update(ready)
    return result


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


def main():
    declarations = names()
    source = '\n'.join('import DegreeSix.' + m for m in MODULES)
    source += '\n\nset_option autoImplicit false\n\n'
    source += '\n'.join('#check @' + n + '\n#print axioms ' + n for n in declarations) + '\n'
    path = ROOT / 'DegreeSix' / (AUDIT + '.lean')
    if sys.argv[1:] == ['--check']:
        assert path.read_text() == source
    else:
        assert not sys.argv[1:]
        path.write_text(source)
    print(f'PASS: {len(MODULES)} proof modules, {len(declarations)} public theorem signatures/axioms')


if __name__ == '__main__':
    main()

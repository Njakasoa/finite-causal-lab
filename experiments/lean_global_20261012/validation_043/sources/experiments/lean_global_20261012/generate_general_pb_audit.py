#!/usr/bin/env python3
"""Audit every theorem in the frozen general PB extension and arithmetic corollaries."""
from pathlib import Path
import re
import sys

SESSION = Path(__file__).resolve().parent
ROOT = SESSION.parents[1] / 'formal/degree_six'
PROOFS = [
    'ArithmeticFieldObstruction', 'ArithmeticLimitConsequences',
    'GeneralBlockQuotient', 'GeneralCanonicalCounts', 'GeneralCanonicalNorm',
    'GeneralIGLayerSlopes', 'GeneralLabeledBlockBalancing', 'GeneralLabeledCentering',
    'GeneralLabeledMixing', 'GeneralLabeledReplication', 'GeneralPopulationCertificateOrder',
    'GeneralPopulationConvex', 'GeneralPopulationDilation', 'GeneralPopulationEnergy',
    'GeneralPopulationEnergyEquivalence', 'GeneralPopulationExchange',
    'GeneralPopulationFirstPhase', 'GeneralPopulationInvariants', 'GeneralPopulationLabeled',
    'GeneralPopulationMinimum', 'GeneralPopulationMoves', 'GeneralPopulationPartialInfimum',
    'GeneralPopulationProduct', 'GeneralPopulationProductVariance',
    'GeneralPopulationRealization', 'GeneralPopulationUniformEnergy',
    'GeneralPopulationUniformFeasible']


def ordered_modules():
    pending = set(PROOFS)
    result = []
    while pending:
        ready = []
        for name in sorted(pending):
            imports = re.findall(r'^import DegreeSix\.(\w+)',
                                 (ROOT / 'DegreeSix' / (name+'.lean')).read_text(), re.M)
            if not (set(imports) & pending):
                ready.append(name)
        assert ready, 'Cyclic imports in general PB extension'
        result.extend(ready)
        pending.difference_update(ready)
    return result


MODULES = ordered_modules()


def names():
    out = []
    for module in MODULES:
        namespace = None
        for line in (ROOT / 'DegreeSix' / (module+'.lean')).read_text().splitlines():
            m = re.fullmatch(r'namespace (\S+)', line)
            if m:
                assert namespace is None
                namespace = m[1]
            elif line.startswith('end '):
                assert namespace == line[4:]
                namespace = None
            m = re.match(r'theorem (\w+)', line)
            if m:
                assert namespace
                out.append(namespace+'.'+m[1])
        assert namespace is None
    assert len(MODULES) == len(set(MODULES)) == 27
    assert len(out) == len(set(out)) == 271
    return out


def main():
    declarations = names()
    text = '\n'.join('import DegreeSix.'+m for m in MODULES)
    text += '\n\nset_option autoImplicit false\n\n'
    text += '\n'.join(f'#check @{n}\n#print axioms {n}' for n in declarations)+'\n'
    target = ROOT / 'DegreeSix/GeneralPBExtensionAudit.lean'
    if sys.argv[1:] == ['--check']:
        assert target.read_text() == text
    else:
        assert not sys.argv[1:]
        target.write_text(text)
    print(f'PASS: {len(declarations)} general PB/arithmetic theorem signatures and axiom audits')


if __name__ == '__main__':
    main()

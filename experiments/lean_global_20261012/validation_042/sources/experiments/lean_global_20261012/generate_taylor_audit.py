#!/usr/bin/env python3
"""Generate an exhaustive audit of the new admissible-segment Taylor theorems."""
from pathlib import Path
import re
import sys

SESSION=Path(__file__).resolve().parent
ROOT=SESSION.parents[1]/'formal/degree_six'
MODULES=['ScalarSegmentTaylor','TensorProbabilitySmooth','TensorProbabilitySegments',
         'TensorProbabilityPath','TensorProbabilityTaylor','ReferenceMaximizerSegments',
         'ReferenceTrialSegments','ProbabilityTaylorDecay','ProbabilityTrialLimit','ProbabilityTrialEnergy']

def names():
    out=[]
    for module in MODULES:
        namespace=None
        for line in (ROOT/'DegreeSix'/f'{module}.lean').read_text().splitlines():
            m=re.fullmatch(r'namespace (\S+)',line)
            if m:
                assert namespace is None
                namespace=m[1]
            elif line.startswith('end '):
                assert namespace==line[4:]
                namespace=None
            m=re.match(r'theorem (\w+)',line)
            if m:
                assert namespace
                out.append(namespace+'.'+m[1])
        assert namespace is None
    assert len(out)==len(set(out))==46
    return out

def main():
    declarations=names()
    text='import DegreeSix.ProbabilityTrialEnergy\n\nset_option autoImplicit false\n\n'
    text+='\n'.join(f'#check {n}\n#print axioms {n}' for n in declarations)+'\n'
    target=ROOT/'DegreeSix/ProbabilityTaylorAudit.lean'
    if sys.argv[1:]==['--check']:
        assert target.read_text()==text
    else:
        assert not sys.argv[1:]
        target.write_text(text)
    print(f'PASS: {len(declarations)} admissible-segment Taylor theorem checks and axiom audits')

if __name__=='__main__':
    main()

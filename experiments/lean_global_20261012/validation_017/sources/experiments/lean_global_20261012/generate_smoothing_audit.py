#!/usr/bin/env python3
"""Audit explicit finite smoothing histories, adjoints and cubic defects."""
from pathlib import Path
import re
import sys
SESSION=Path(__file__).resolve().parent
ROOT=SESSION.parents[1]/'formal/degree_six'
MODULES=['TransferWindowEnergy','TensorSmoothingHistory','TensorSmoothingRealization',
 'FiniteSmoothingWords','NearIntegerSmoothing','CubicMixing','TensorSmoothingAdjoint',
 'TensorSmoothingMatrices','WeightedCubicDefect','StochasticCubicDefect','SmoothingScalarTest']
names=[]
for module in MODULES:
    source=(ROOT/'DegreeSix'/(module+'.lean')).read_text()
    namespace=re.search(r'^namespace (\S+)',source,re.M).group(1)
    names += [namespace+'.'+name for name in re.findall(r'^(?:theorem|instance) (\w+)',source,re.M)]
assert len(names)==len(set(names))==65
source='import DegreeSix.StochasticCubicDefect\nimport DegreeSix.SmoothingScalarTest\n\nset_option autoImplicit false\n\n'
source+='\n'.join('#check @'+name for name in names)+'\n\n'
source+='\n'.join('#print axioms '+name for name in names)+'\n'
target=ROOT/'DegreeSix/FiniteSmoothingAudit.lean'
if '--check' in sys.argv:
    assert target.read_text()==source
else:
    target.write_text(source)
print('Finite smoothing declarations audited:',len(names),'(64 theorems, one finite-type instance)')

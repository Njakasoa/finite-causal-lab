#!/usr/bin/env python3
"""Audit every theorem of the universal integer floor-and-repair construction."""
from pathlib import Path
import re
import sys
SESSION = Path(__file__).resolve().parent
ROOT = SESSION.parents[1] / 'formal/degree_six'
MODULES = ['MixedBinarySchedule', 'VariableIntegerSchedule', 'UniformRoundingArithmetic',
           'UniformFloorTensor', 'UniformResidualRepair', 'UniformReferenceRemainder',
           'UniformRoundedTensor']
names=[]
for module in MODULES:
    source=(ROOT/'DegreeSix'/(module+'.lean')).read_text()
    namespace=re.search(r'^namespace (\S+)',source,re.M).group(1)
    names += [namespace+'.'+name for name in re.findall(r'^theorem (\w+)',source,re.M)]
assert len(names)==len(set(names))==46
source='import DegreeSix.UniformRoundedTensor\n\nset_option autoImplicit false\n\n'
source+='\n'.join('#check @'+name for name in names)+'\n\n'
source+='\n'.join('#print axioms '+name for name in names)+'\n'
target=ROOT/'DegreeSix/UniformRoundingAudit.lean'
if '--check' in sys.argv:
    assert target.read_text()==source
else:
    target.write_text(source)
print('Universal integer rounding declarations audited:',len(names))

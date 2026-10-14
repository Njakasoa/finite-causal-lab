#!/usr/bin/env python3
"""Audit controlled transport, original operational minimax and inverse-cube limits."""
from pathlib import Path
import re
import sys
SESSION=Path(__file__).resolve().parent
ROOT=SESSION.parents[1]/'formal/degree_six'
MODULES=['CausalControlledHistory', 'CausalControlledCalendar', 'CausalD6ControlledCalendar', 'CausalD6OperationalMinimax', 'CausalD6OptimalMachine', 'CausalD6PreparationMinimax', 'CausalD6OperationalLimits']
names=[]
for module in MODULES:
    text=(ROOT/'DegreeSix'/(module+'.lean')).read_text()
    namespace=re.search(r'^namespace (\S+)',text,re.M).group(1)
    names += [namespace+'.'+n for n in re.findall(r'^theorem (\w+)',text,re.M)]
assert len(names)==len(set(names))==38
source='import DegreeSix.CausalD6OperationalLimits\n\nset_option autoImplicit false\n\n'
source+='\n'.join('#check @'+n for n in names)+'\n\n'
source+='\n'.join('#print axioms '+n for n in names)+'\n'
target=ROOT/'DegreeSix/CausalTransportAudit.lean'
if '--check' in sys.argv:
    assert target.read_text()==source
else:
    target.write_text(source)
print('Controlled transport and original operational minimax audited:',len(names))

#!/usr/bin/env python3
"""Audit constant-action causal normal form and exact calendar tensor realization."""
from pathlib import Path
import re
import sys

SESSION = Path(__file__).resolve().parent
ROOT = SESSION.parents[1] / 'formal/degree_six'
MODULES = ['CausalConstantExecution', 'CausalEmissionBounds', 'CausalCalendarMachine', 'CausalBlockPruning', 'CausalNormalForm', 'CausalD6NormalForm', 'CausalCalendarTensor', 'CausalCalendarRealization']
names = []
for module in MODULES:
    source = (ROOT / 'DegreeSix' / (module + '.lean')).read_text()
    namespace = re.search(r'^namespace (\S+)', source, re.M).group(1)
    names += [namespace + '.' + n for n in re.findall(r'^theorem (\w+)', source, re.M)]
assert len(names) == len(set(names)) == 32
source = 'import DegreeSix.CausalCalendarRealization\n\nset_option autoImplicit false\n\n'
source += '\n'.join('#check @' + n for n in names) + '\n\n'
source += '\n'.join('#print axioms ' + n for n in names) + '\n'
target = ROOT / 'DegreeSix/CausalNormalFormAudit.lean'
if '--check' in sys.argv:
    assert target.read_text() == source
else:
    target.write_text(source)
print('Causal normal form and calendar realization audited:', len(names))

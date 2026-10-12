#!/usr/bin/env python3
"""Enumerate every new theorem, so no certificate theorem escapes the axiom audit."""
from pathlib import Path
import re,sys
ROOT=Path(__file__).resolve().parents[2]/'formal/degree_six'
names=[]
for p in sorted((ROOT/'DegreeSix').glob('Coupling*.lean')):
 if p.name=='CouplingAudit.lean':continue
 names += re.findall(r'^theorem (\w+)',p.read_text(),re.M)
assert len(names)==len(set(names))
checks=['Feasible','centered','energy','candidate_feasible','candidate_stationary','fixed_profile_optimal','fixed_profile_minimum','physical_optimal_certificate']
text='import DegreeSix.CouplingMain\n\nset_option autoImplicit false\n\n'
text+='\n'.join('#check @DegreeSix.Coupling.'+name for name in checks)+'\n\n'
text+='\n'.join('#print axioms DegreeSix.Coupling.'+name for name in names)+'\n'
p=ROOT/'DegreeSix/CouplingAudit.lean'
if '--check' in sys.argv:assert p.read_text()==text
else:p.write_text(text)
print('New theorem audit:',len(names))

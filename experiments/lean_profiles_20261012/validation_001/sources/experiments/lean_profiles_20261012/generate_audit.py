#!/usr/bin/env python3
"""Audit all new theorems and the finite comparison relation's constructors."""
from pathlib import Path
import re
import sys

SESSION = Path(__file__).resolve().parent
ROOT = SESSION.parents[1] / 'formal/degree_six'
MODULES = ['ProfileComparison', 'ProfileSymmetry', 'ProfileBalancing', 'PopulationComparison',
           'IntegerPlan', 'IntegerData', 'IntegerProfiles', 'AsymptoticBridge',
           'ProfileRegularization', 'ScalarAsymptotics', 'ProfilesMain']
names = []
for module in MODULES:
    source = (ROOT / 'DegreeSix' / (module+'.lean')).read_text()
    namespace = re.search(r'^namespace (\S+)', source, re.M).group(1)
    names.extend(namespace+'.'+name for name in re.findall(r'^theorem (\w+)', source, re.M))
names += ['DegreeSix.Coupling.ProfileMoves.refl', 'DegreeSix.Coupling.ProfileMoves.step']
assert len(names) == len(set(names))
text = 'import DegreeSix.ProfilesMain\n\nset_option autoImplicit false\n\n'
text += '\n'.join('#check @'+name for name in [
    'DegreeSix.Coupling.profile_realization_certificate',
    'DegreeSix.Coupling.canonical_eventually_realizable',
    'DegreeSix.Coupling.compared_cluster_lower_bound',
    'DegreeSix.Coupling.scalarSlope_limit',
    'DegreeSix.Populations.certificate_mix'])+'\n\n'
text += '\n'.join('#print axioms '+name for name in names)+'\n'
target = ROOT / 'DegreeSix/ProfilesAudit.lean'
if '--check' in sys.argv:
    assert target.read_text() == text
else:
    target.write_text(text)
print('New audited declarations:', len(names))

#!/usr/bin/env python3
"""Audit individual degree balance and the finite first-layer profile family."""
from pathlib import Path
import re,sys
SESSION=Path(__file__).resolve().parent
ROOT=SESSION.parents[1]/'formal/degree_six'
MODULES=['WeightedPerturbationAlgebra', 'TensorModePerturbation', 'NearModeResidualBound', 'CentralTypeResidual', 'ScalarDegreeIntervals', 'NearIndividualBalance', 'CanonicalGroupAlignment', 'CanonicalCentralLayers', 'FirstLayerStability', 'FiniteFirstLayerProfiles']
names=[]
for module in MODULES:
 source=(ROOT/'DegreeSix'/(module+'.lean')).read_text()
 namespace=re.search(r'^namespace (\S+)',source,re.M).group(1)
 names += [namespace+'.'+name for name in re.findall(r'^theorem (\w+)',source,re.M)]
assert len(names)==len(set(names))==59
source='import DegreeSix.FiniteFirstLayerProfiles\n\nset_option autoImplicit false\n\n'
source+='\n'.join('#check @'+name for name in names)+'\n\n'
source+='\n'.join('#print axioms '+name for name in names)+'\n'
target=ROOT/'DegreeSix/IndividualBalanceAudit.lean'
if '--check' in sys.argv:
 assert target.read_text()==source
else:
 target.write_text(source)
print('Individual balance and finite first-layer profiles audited:',len(names))

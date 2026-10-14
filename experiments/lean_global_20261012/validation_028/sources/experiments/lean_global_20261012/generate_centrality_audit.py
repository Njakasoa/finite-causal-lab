#!/usr/bin/env python3
"""Audit independent profile normalization, no mixing and derived centrality."""
from pathlib import Path
import re,sys
SESSION=Path(__file__).resolve().parent
ROOT=SESSION.parents[1]/'formal/degree_six'
MODULES=['TensorProfileNormalization','ScalarLevelGap','CubicNormGapExclusion','StochasticLevelLoss',
 'NoCrossLevelMixing','NearNoCrossSmoothing','SmoothingMarginMatrix','StochasticLevelPartition',
 'SeparatedGroupMargins','NearSeparatedGroups','LayerChordDefect','NoncentralNormGap','NearIntegerCentrality']
names=[]
for module in MODULES:
    source=(ROOT/'DegreeSix'/(module+'.lean')).read_text()
    namespace=re.search(r'^namespace (\S+)',source,re.M).group(1)
    names += [namespace+'.'+name for name in re.findall(r'^theorem (\w+)',source,re.M)]
assert len(names)==len(set(names))==62
source='import DegreeSix.NearIntegerCentrality\n\nset_option autoImplicit false\n\n'
source+='\n'.join('#check @'+name for name in names)+'\n\n'
source+='\n'.join('#print axioms '+name for name in names)+'\n'
target=ROOT/'DegreeSix/DerivedCentralityAudit.lean'
if '--check' in sys.argv:
    assert target.read_text()==source
else:
    target.write_text(source)
print('No cross-level mixing and derived centrality declarations audited:',len(names))

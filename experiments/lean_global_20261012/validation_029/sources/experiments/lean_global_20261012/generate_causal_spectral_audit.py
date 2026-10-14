#!/usr/bin/env python3
"""Audit calendar spectral optimality, singular attainment and causal lower bound."""
from pathlib import Path
import re
import sys
SESSION=Path(__file__).resolve().parent
ROOT=SESSION.parents[1]/'formal/degree_six'
MODULES=['CausalCalendarSpectralBound', 'TensorAdditiveVariation', 'TensorCellBasis', 'TensorPositiveStationarity', 'CausalIncidenceCompletion', 'CausalPositiveSpectralCalendar', 'CausalEmissionCompactness', 'TensorPositiveRegularization', 'CausalCalendarSpectralAttainment', 'CausalCalendarSpectralOptimality', 'CausalD6SpectralLowerBound']
names=[]
for module in MODULES:
    text=(ROOT/'DegreeSix'/(module+'.lean')).read_text()
    namespace=re.search(r'^namespace (\S+)',text,re.M).group(1)
    names += [namespace+'.'+n for n in re.findall(r'^theorem (\w+)',text,re.M)]
assert len(names)==len(set(names))==57
source='import DegreeSix.CausalD6SpectralLowerBound\n\nset_option autoImplicit false\n\n'
source+='\n'.join('#check @'+n for n in names)+'\n\n'
source+='\n'.join('#print axioms '+n for n in names)+'\n'
target=ROOT/'DegreeSix/CausalSpectralAudit.lean'
if '--check' in sys.argv:
    assert target.read_text()==source
else:
    target.write_text(source)
print('Calendar spectral optimality and causal lower bound audited:',len(names))

"""Envelope equation for the frozen reverse projection; no new phase ansatz."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'experiments/round46'))
from reverse_projection import reverse
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import plus, scaled, times, diff, variable


def model():
    source = full_model(1, 'low', 'A<B', 'p10')
    data = reverse(source)
    nx, nz, determinant, residual = data['NX'], data['NZ'], data['D'], data['R']
    numerator = plus(times(data['d'][0], nx), times(data['d'][1], nz))
    critical = plus(times(diff(numerator), determinant), scaled(times(numerator, diff(determinant)), -1))
    envelope = scaled(plus(times(nz, residual[1]), scaled(times(nx, residual[3]), -1)), 2)
    assert critical == envelope, 'reverse envelope identity'
    assert max(k[4] for k in numerator) <= 4
    assert max(k[4] for k in determinant) <= 4
    assert max(k[4] for k in critical) <= 6, 'quartic leading cancellation'
    return dict(source=source, **data, N=numerator, critical=critical,
                order=plus(times(variable(4), nx), scaled(nz, -1)))

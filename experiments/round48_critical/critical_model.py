"""High-plus reverse critical model from the frozen pair differences40."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'experiments/round46'))
from reverse_projection import reverse
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import plus, scaled, times, diff, variable, constant


def model():
    source = full_model(1, 'high', 'A<B', 'p10')
    data = reverse(source)
    numerator = plus(times(data['d'][0], data['NX']), times(data['d'][1], data['NZ']))
    critical = plus(times(diff(numerator), data['D']), scaled(times(numerator, diff(data['D'])), -1))
    envelope = scaled(plus(times(data['NZ'], data['R'][1]), scaled(times(data['NX'], data['R'][3]), -1)), 2)
    assert critical == envelope, 'high-plus reverse envelope'
    assert max(key[4] for key in critical) <= 6, 'quartic leading cancellation'
    al, rho, p, q = [variable(i) for i in range(4)]
    v0 = plus(scaled(al, 6), scaled(rho, 3), scaled(p, -2), q, constant(-3))
    h = scaled(plus(data['R'][4], times(v0, source['hardfactor'], data['NX'])), -1)
    return dict(source=source, **data, N=numerator, critical=critical, H=h,
                order=plus(times(variable(4), data['NX']), scaled(data['NZ'], -1)))

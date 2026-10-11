"""Low-minus p01 reverse critical equation from frozen pair differences40."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'experiments/round46'))
from reverse_projection import reverse
sys.path.insert(0, str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import plus,times,scaled,diff,variable,constant


def model():
    source=full_model(-1,'low','A<B','p01')
    data=reverse(source)
    numerator=plus(times(data['d'][0],data['NX']),times(data['d'][1],data['NZ']))
    critical=plus(times(diff(numerator),data['D']),scaled(times(numerator,diff(data['D'])),-1))
    envelope=scaled(plus(times(data['NZ'],data['R'][1]),scaled(times(data['NX'],data['R'][3]),-1)),2)
    assert critical==envelope
    assert max(k[4] for k in numerator)<=4 and max(k[4] for k in data['D'])<=4
    assert max(k[4] for k in critical)<=6
    al,rho,p,q,nu=[variable(i) for i in range(5)]
    v0=plus(scaled(al,6),scaled(rho,3),scaled(p,2),scaled(q,-1),constant(-3))
    H=scaled(plus(data['R'][4],times(v0,source['hardfactor'],data['NX'])),-1)
    return dict(source=source,**data,N=numerator,critical=critical,H=H,
                order=plus(times(nu,data['NX']),scaled(data['NZ'],-1)))

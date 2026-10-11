"""Independent coefficient checks of marginal obstructions and diagonal lemmas."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,time
from experiments.round62_pure_cube.universal_polynomial import variable
from experiments.round68_review.full_stationarity import closed_layers
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def get_layers(index,sign):
    # a,t are unused in margin bases, so temporarily serve as free theta,phi.
    alpha,rho,p,q,theta,phi=map(variable,range(6))
    layers=closed_layers(index,sign,1,0,1)
    return [{cell:base+direction*free for cell,base,direction in zip(cells,bases,directions)}
            for (cells,bases,directions,margin),free in zip(layers,(theta,phi))]


def main():
    signal.alarm(540);started=time.monotonic()
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'verification_marginal_identities.json');args=ap.parse_args()
    alpha,rho,p,q,theta,phi=map(variable,range(6))
    checked=[]
    for index in(114,115):
        for sign in(-1,1):
            hard,soft=get_layers(index,sign)
            pair=hard['line',(1,0)]+hard['cube',(0,0,1)]
            assert not(pair-(4-4*alpha-4*rho-2*sign*q)).terms
            checked.append(f'{index},{sign}: hard10+hard001')
            upper=hard['line',(2,0)]+hard['cube',(0,1,1)]
            assert not(upper-(6*alpha+3*rho-2*sign*p+sign*q-3)).terms
            if index==114:
                soft_upper=soft['line',(1,1)]+soft['line',(2,0)]
                assert not(soft_upper-(alpha+4*rho-sign*p-3)).terms
                total=(upper+soft_upper).substitute([alpha,rho,p,p,theta,phi])
                assert not(total-(7*alpha+7*rho-6-2*sign*p)).terms
                checked.append(f'114,{sign}: diagonal 7K>=6L+2s exact identity')
                cube=soft['cube',(1,0,0)]
                assert not(cube-2*(1-alpha-rho-sign*q)).terms
                if sign==-1:
                    restricted=soft_upper.substitute([alpha,1-alpha,p,p,theta,phi])
                    assert not(restricted-(1-3*alpha+p)).terms
                    checked.append('114,-1: K=L implies 3a0<=L+1')
            else:
                cube=soft['cube',(0,1,1)]
                assert not(cube-2*(-1+alpha+rho+sign*q)).terms
                if sign==-1:
                    contradiction=pair+2*cube
                    assert not(contradiction+2*q).terms
                    checked.append('115,-1: nonnegative sum equals -2q, contradiction q>0')
    dependency=ROOT/'experiments/round68_review/full_stationarity.py'
    out={'status':'PASS_EXACT_MARGINAL_IDENTITIES',
         'checked_identities':checked,'identity_count':len(checked),
         'scope':'Coefficients checked; unbounded modular implications are analytically reviewed, not a finite enumeration or compiled formalization.',
         'dependency_sha256':{str(dependency.relative_to(ROOT)):sha256(dependency.read_bytes()).hexdigest()},
         'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out))
if __name__=='__main__':main()

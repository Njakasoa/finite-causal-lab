"""Direct primary PB.3 subgradient, without the historical Rnum formula.

This companion check constructs eight categorical lower-square dual prices
from the six orbital prices, then forms G=2*delta*h-3*h^2+sum(u*mu).
Its algebra is compared to the already separately checked Rnum expression.
It does not re-run the full mass/gradient reconstruction.
"""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,time
from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from .check_swap_decomposition import assignments,column,duals,equal,quadratic_pb,output_file

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def dot(left,right):
    return sum((a*b for a,b in zip(left,right)),Poly(0))


def categorical_prices(layer,prices):
    z=Poly(0)
    if layer==1:
        return ((z,prices[2],z,prices[3]),
                (prices[0],prices[0]+prices[5],prices[1],prices[1]+prices[4]))
    return ((z,prices[2],z,prices[5]),
            (prices[1],prices[1]+prices[4],prices[0],prices[0]+prices[3]))


def check(row,sign):
    alpha,rho,p,q,a,b=map(variable,range(6));S=p+q;L0=3*q*S
    als,rhs=alpha-sign*p,rho+sign*q
    fL,fH=alpha-F(sign,3)*p,rho+F(sign,3)*q
    delta=(-fL,1-fL,-fH,1-fH);e=(1,-1,-1,1)
    eh,lh,order=row['context'];J,K=row['fiber'];eps,mark=row['pair']
    t=(2*lh-1)*(J-eh+a*b-eps*a-mark*b);eta=eh+lh*t-a*b
    V=(Poly(1),eta,a,b,t)
    other=2*eh if eh==lh else (1 if order<0 else 2*lh)
    hard=tuple([('cube',ix) for ix in ((1,0,0),(0,1,0),(0,0,1),(0,1,1))]+[('line',ix) for ix in ((eh,lh),(eh+1,lh),(other,1-lh))])
    soft=tuple((kind,tuple(ix)) for kind,ix in row['cells'])
    Ad=q*alpha+p*eta+p*rho*a;Sd=q*als*b+p*rhs*t
    T=S*(2*eta+2*rho*a+rhs*t)-2*Ad-Sd
    HA=(-3*q*Ad+p*T,L0-3*q*Ad+p*T,L0*eta-3*q*Ad-q*T,L0*(eta+a)-3*q*Ad-q*T)
    HS=(-3*q*Sd+p*T,L0*b-3*q*Sd+p*T,-3*q*Sd-q*T,L0*t-3*q*Sd-q*T)
    hr,hp,gh=duals(1,hard,V,HA,HS,L0)
    sr,sp,gs=duals(2,soft,V,HA,HS,L0)
    # These are 3pq times the four physical slopes; every weight is a polynomial.
    uh=(2*p*(2*q-p),q*(2*q-p))
    us=(p*(2*p-q),2*q*(2*p-q))
    equal(uh[0]+us[0],3*p*q);equal(uh[1]+us[1],3*p*q)
    mh,ms=categorical_prices(1,hp),categorical_prices(2,sp)
    for layer,prices,mu in ((1,hp,mh),(2,sp,ms)):
        for kind in ('cube','line'):
            all_cells=((i,j,k) for i in (0,1) for j in (0,1) for k in (0,1)) if kind=='cube' else ((n,L) for n in (0,1,2) for L in (0,1))
            for cell in all_cells:
                for cats,weight in assignments(layer,kind,cell):
                    equal(mu[0][cats[0]]+mu[0][cats[1]]+mu[1][cats[2]],dot(column(layer,kind,cell),prices))
    quadratic=[]
    for group,pot in enumerate((HA,HS)):
        quadratic.append(tuple(-9*p*q*pot[c]**2+uh[c//2]*mh[group][c]+us[c//2]*ms[group][c] for c in range(4)))
    direct=dot(e,tuple(s-h for h,s in zip(*quadratic)))
    equal(direct,quadratic_pb(HA,HS,hp,sp,p,q))
    linear=dot(e,tuple(delta[c]*(HS[c]-HA[c]) for c in range(4)))
    equal(linear,L0*((1-fL)*(1-b)-eta+(1-fH)*(t-a)))
    # The affine change produced by the swap is exactly -s times D_S-D_A.
    NA=(q*(1-alpha),q*alpha,p*(1-rho),p*rho)
    NS=(q*(1-als),q*als,p*(1-rhs),p*rhs)
    for c in range(4):equal(NS[c]-NA[c],sign*p*q*e[c])
    equal(dot(e,delta));equal(dot(NA,delta));equal(dot(NS,delta))
    return {'index':row['index'],'sign':sign,'direct_eight_category_subgradient_matches_Rnum':True,
            'all_28_orbital_price_representations':True,'fixed_charge_swap_sign':True,
            'linear_part_matches_P':True}


def main():
    signal.alarm(540);started=time.monotonic()
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'primary_subgradient_verification.json');args=ap.parse_args()
    source=json.loads((ROOT/'experiments/round74/remaining_cards.json').read_text())['cards'];cards={row['index']:row for row in source}
    pending=json.loads((ROOT/'experiments/round74/remaining_after.json').read_text())['remaining']
    records=[check(cards[row['index']],sign) for row in pending for sign in row['open_signs']]
    assert len(records)==47
    # Keep this report name distinct when a directory is requested.
    dest=(args.output/'primary_subgradient_verification.json') if args.output.is_dir() or args.output.suffix=='' else args.output
    dest.parent.mkdir(parents=True,exist_ok=True)
    result={'status':'PASS_DIRECT_PRIMARY_PB_SUBGRADIENT','signed_contexts':47,
            'orbital_price_representations':47*28,'records':records,'new_exclusions':[],
            'elapsed_seconds':time.monotonic()-started,
            'sha256':{str(path.relative_to(ROOT)):sha256(path.read_bytes()).hexdigest() for path in (Path(__file__).resolve(),HERE/'check_swap_decomposition.py',ROOT/'experiments/round74/remaining_cards.json',ROOT/'experiments/round74/remaining_after.json')}}
    dest.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':result['status'],'signed_contexts':47,'elapsed_seconds':result['elapsed_seconds'],'output':str(dest)}),flush=True)


if __name__=='__main__':main()

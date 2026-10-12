"""Exact PB necessity and its swap decomposition in the physical gauge.

Only Python standard-library arithmetic and the historical sparse polynomial
container are used.  No historical constructor, PB checker or energy model is
imported.  All margins, anchors, duals and category moments are rebuilt here.
The identities do not exclude any additional mixed-card context.
"""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import argparse
import json
import signal
import time

from experiments.round62_pure_cube.universal_polynomial import Poly, variable

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCES = (
    'proofs/population_balancing_global.md',
    'proofs/global_contrast_order.md',
    'proofs/mixed_full_stationarity_reconstruction.md',
    'experiments/round74/pb_gauge_notes.md',
    'experiments/round74/check_pb_gauges.py',
    'experiments/round74/remaining_cards.json',
    'experiments/round74/remaining_after.json',
    'experiments/round62_pure_cube/universal_polynomial.py',
)


def dot(left, right):
    return sum((a*b for a,b in zip(left,right)), Poly(0))


def equal(left, right=0):
    difference = left-Poly.cast(right)
    if difference.terms:
        raise AssertionError('Nonzero polynomial: '+repr(list(difference.terms.items())[:3]))


def solve(matrix, target):
    """Independent overdetermined rational elimination; check every equation."""
    width = len(matrix[0])
    table = [[F(v) for v in row]+[rhs] for row,rhs in zip(matrix,target)]
    for column in range(width):
        pivot = next(i for i in range(column,len(table)) if table[i][column])
        table[column],table[pivot] = table[pivot],table[column]
        scale = 1/table[column][column]
        table[column] = [scale*v for v in table[column]]
        for i in range(len(table)):
            if i == column:
                continue
            coefficient = table[i][column]
            table[i] = [v-coefficient*w for v,w in zip(table[i],table[column])]
    out = tuple(table[i][-1] for i in range(width))
    for row,rhs in zip(matrix,target):
        equal(dot(row,out),rhs)
    return out


def column(layer, kind, cell):
    if kind == 'cube':
        i,j,k = cell
        return (1,0,i,j,0,k) if layer == 1 else (1,0,j,k,0,i)
    n,mark = cell
    return (0,1,n,0,mark,0) if layer == 1 else (0,1,0,0,mark,n)


def raw_row(layer, kind, cell):
    if kind == 'cube':
        i,j,k = cell
        return (i,1,j,k,0) if layer == 1 else (j,1,i,0,k)
    n,mark = cell
    return (n,0,0,0,mark) if layer == 1 else (0,2,n,mark,0)


def anchored_masses(layer, cells, target, anchor):
    """Remove the anchor, invert the remaining 6x6 matrix, then restore it."""
    position = cells.index(anchor)
    others = [i for i in range(7) if i != position]
    columns = [column(layer,kind,cell) for kind,cell in cells]
    matrix = [[columns[i][j] for i in others] for j in range(6)]
    solved = solve(matrix,target)
    kernel = solve(matrix,[-F(value) for value in columns[position]])
    base,direction = [Poly(0)]*7,[F(0)]*7
    direction[position] = F(1)
    for i,value,slope in zip(others,solved,kernel):
        base[i],direction[i] = value,F(slope.terms.get((0,)*6,0))
    for j in range(6):
        equal(dot([value[j] for value in columns],base),target[j])
        assert sum(value[j]*slope for value,slope in zip(columns,direction)) == 0
    assert not base[position].terms and direction[position] == 1
    return tuple(base),tuple(direction)


def assignments(layer, kind, cell):
    """Return labelled (A1,A2,S) category triples and exact orbit fractions.

    Categories 0,1 are low; 2,3 high.  The two A modes are symmetrised.
    """
    first,second = (0,2) if layer == 1 else (2,0)
    if kind == 'cube':
        i,j,k = cell
        return (((first+i,second+j,first+k),F(1,2)),
                ((second+j,first+i,first+k),F(1,2)))
    n,mark = cell
    pairs = ((0,0),) if n == 0 else (((1,1),) if n == 2 else ((0,1),(1,0)))
    return tuple(((first+i,first+j,second+mark),F(1,len(pairs))) for i,j in pairs)


def orbit(layer, cats):
    first = 0 if layer == 1 else 1
    types = tuple(cat//2 for cat in cats)
    if types[2] == first:
        i = next(cat%2 for cat in cats[:2] if cat//2 == first)
        j = next(cat%2 for cat in cats[:2] if cat//2 != first)
        return 'cube',(i,j,cats[2]%2)
    assert types[0] == types[1] == first
    return 'line',(cats[0]%2+cats[1]%2,cats[2]%2)


def category_moments(layer, cells, masses, HA, HS):
    out = [[Poly(0) for _ in range(4)] for _ in range(2)]
    squared_sum = Poly(0)
    for (kind,cell),mass in zip(cells,masses):
        for cats,weight in assignments(layer,kind,cell):
            summed = HA[cats[0]]+HA[cats[1]]+HS[cats[2]]
            squared_sum += weight*mass*summed*summed
            for cat in cats[:2]:
                out[0][cat] += weight*mass*summed*F(1,2)
            out[1][cats[2]] += weight*mass*summed
    return tuple(tuple(row) for row in out),squared_sum


def duals(layer, cells, V, HA, HS, scale):
    coefficient = ((V[1],Poly(0),Poly(1),V[2],V[4],V[3]) if layer == 1
                   else (V[1],2*V[1],Poly(1),V[4],V[3],V[2]))
    matrix = [column(layer,kind,cell) for kind,cell in cells]
    raw = solve(matrix,[dot(row,coefficient)**2 for row in matrix])
    zero_cube = assignments(layer,'cube',(0,0,0))[0][0]
    summed = HA[zero_cube[0]]+HA[zero_cube[1]]+HS[zero_cube[2]]
    gamma = summed-scale*V[1]
    physical = tuple(scale*scale*value+2*scale*gamma*linear+
                     (gamma*gamma if i<2 else 0)
                     for i,(value,linear) in enumerate(zip(raw,coefficient)))
    for kind in ('cube','line'):
        cells_all = ((i,j,k) for i in (0,1) for j in (0,1) for k in (0,1)) if kind == 'cube' else ((n,m) for n in (0,1,2) for m in (0,1))
        for cell in cells_all:
            col = column(layer,kind,cell)
            for cats,weight in assignments(layer,kind,cell):
                physical_sum = HA[cats[0]]+HA[cats[1]]+HS[cats[2]]
                equal(physical_sum,scale*dot(col,coefficient)+gamma)
    for row in matrix:
        equal(dot(row,physical),(scale*dot(row,coefficient)+gamma)**2)
    return raw,physical,gamma


def swap_terms(layer, cells, HA, HS, prices):
    delta = tuple(s-a for a,s in zip(HA,HS))
    terms,coercive_terms,endpoint_terms = [],[],[]
    for kind,cell in cells:
        plain,strong,endpoints = Poly(0),Poly(0),Poly(0)
        for cats,weight in assignments(layer,kind,cell):
            permuted = (cats[2],cats[1],cats[0])
            pkind,pcell = orbit(layer,permuted)
            summed = HA[permuted[0]]+HA[permuted[1]]+HS[permuted[2]]
            slack = summed*summed-dot(column(layer,pkind,pcell),prices)
            d1,d3 = delta[cats[0]],delta[cats[2]]
            energy = 3*(d1*d1+d3*d3)-(d3-d1)**2
            equal(energy,d1*d1+d3*d3+(d1+d3)**2)
            plain += weight*(energy+slack)
            strong += weight*((d1+d3)**2+slack)
            endpoints += weight*(d1*d1+d3*d3)
        terms.append(plain)
        coercive_terms.append(strong)
        endpoint_terms.append(endpoints)
    return tuple(terms),tuple(coercive_terms),tuple(endpoint_terms)


def quadratic_pb(HA, HS, hard_prices, soft_prices, p, q):
    Q = lambda h: h[0]**2-h[1]**2-h[2]**2+h[3]**2
    return (-9*p*q*(Q(HS)-Q(HA))
            +p*(2*(2*q-p)*(hard_prices[2]-hard_prices[5])
                +(2*p-q)*(soft_prices[2]-soft_prices[4]))
            +q*((2*q-p)*(hard_prices[4]-hard_prices[3])
                +2*(2*p-q)*(soft_prices[3]-soft_prices[5])))


def digest(poly):
    data = [[list(key),str(value)] for key,value in sorted(poly.terms.items())]
    return sha256(json.dumps(data,separators=(',',':')).encode()).hexdigest()


def check_context(row, sign):
    alpha,rho,p,q,a,b = map(variable,range(6))
    S = p+q
    L0 = 3*q*S
    alpha_s,rho_s = alpha-sign*p,rho+sign*q
    fL,fH = alpha-F(sign,3)*p,rho+F(sign,3)*q
    charges = (-fL,1-fL,-fH,1-fH)
    e = (1,-1,-1,1)
    equal(dot(e,charges))
    NA = (q*(1-alpha),q*alpha,p*(1-rho),p*rho)
    NS = (q*(1-alpha_s),q*alpha_s,p*(1-rho_s),p*rho_s)
    for actual,difference in zip((s-n for n,s in zip(NA,NS)),e):
        equal(actual,sign*p*q*difference)
    equal(dot(NA,charges));equal(dot(NS,charges))
    equal(2*(NA[2]*charges[2]+NA[3]*charges[3])+NS[2]*charges[2]+NS[3]*charges[3])
    eh,lh,order = row['context']
    J,K = row['fiber']
    epsilon,mark = row['pair']
    assert K == 1-lh
    t = (2*lh-1)*(J-eh+a*b-epsilon*a-mark*b)
    eta = eh+lh*t-a*b
    V = (Poly(1),eta,a,b,t)
    equal(eta+epsilon*a+mark*b,J+K*t)
    other = 2*eh if eh == lh else (1 if order<0 else 2*lh)
    hard = tuple([('cube',ix) for ix in ((1,0,0),(0,1,0),(0,0,1),(0,1,1))]
                 +[('line',ix) for ix in ((eh,lh),(eh+1,lh),(other,1-lh))])
    soft = tuple((kind,tuple(cell)) for kind,cell in row['cells'])
    hb,hd = anchored_masses(1,hard,(Poly(2),Poly(1),4*alpha,2*rho,rho_s,2*alpha_s),('cube',(0,1,1)))
    sb,sd = anchored_masses(2,soft,(Poly(2),Poly(1),2*alpha,2*rho_s,alpha_s,4*rho),('line',(epsilon+1,mark)))
    Ad = q*alpha+p*eta+p*rho*a
    Sd = q*alpha_s*b+p*rho_s*t
    Tg = S*(2*eta+2*rho*a+rho_s*t)-2*Ad-Sd
    HA = (-3*q*Ad+p*Tg,L0-3*q*Ad+p*Tg,
          L0*eta-3*q*Ad-q*Tg,L0*(eta+a)-3*q*Ad-q*Tg)
    HS = (-3*q*Sd+p*Tg,L0*b-3*q*Sd+p*Tg,
          -3*q*Sd-q*Tg,L0*t-3*q*Sd-q*Tg)
    equal(dot(NA,HA));equal(dot(NS,HS))
    equal(2*(NA[2]*HA[2]+NA[3]*HA[3])+NS[2]*HS[2]+NS[3]*HS[3])
    hraw,hphysical,gh = duals(1,hard,V,HA,HS,L0)
    sraw,sphysical,gs = duals(2,soft,V,HA,HS,L0)
    PH = dot(e,tuple(charges[i]*(HS[i]-HA[i]) for i in range(4)))
    P = (1-fL)*(1-b)-eta+(1-fH)*(t-a)
    equal(PH,L0*P)
    Rnum = quadratic_pb(HA,HS,hphysical,sphysical,p,q)
    rawHA,rawHS = (Poly(0),Poly(1),eta,eta+a),(Poly(0),b,Poly(0),t)
    Rraw = quadratic_pb(rawHA,rawHS,hraw,sraw,p,q)
    correction = 54*p*q**3*S*(Ad-Sd)*(1-a-2*t+2*b)+12*q*S**3*Tg*(-p*(1-b)+q*(t-a))
    equal(Rnum-L0*L0*Rraw,correction)
    # Raw-coordinate moment construction of the normalized physical Hessian.
    U = q*alpha+p*eta+p*rho*a-q*alpha_s*b-p*rho_s*t
    W = -2*alpha+2*eta+2*rho*a-alpha_s*b+rho_s*t
    vector = [54*S*q*alpha,54*S*p*(eta+rho*a),54*S*p*rho*(eta+a),
              27*S*q*alpha_s*b,27*S*p*rho_s*t]
    vector = [value-18*U*du-2*S*S*W*dw for value,du,dw in
              zip(vector,(q*alpha,p,p*rho,-q*alpha_s,-p*rho_s),(-2*alpha,Poly(2),2*rho,-alpha_s,rho_s))]
    for layer,cells,base,slope in ((1,hard,hb,2*q-p),(2,soft,sb,2*p-q)):
        for (kind,cell),mass in zip(cells,base):
            coeff = raw_row(layer,kind,cell)
            raw = dot(coeff,V)
            for i in range(5):
                vector[i] -= 3*S*slope*mass*raw*coeff[i]
    C = (6*q*alpha*(1-alpha)+2*sign*p*q*alpha,-2*sign*p*q,
         6*p*rho*(1-rho)-2*sign*p*q*rho,
         q*alpha_s*(3*(1-alpha)+sign*p),p*rho_s*(3*(1-rho)-sign*q))
    A,B = dot(V,vector),dot(V,C)
    equal(L0*B,3*(2*dot(NA,tuple(charges[i]*HA[i] for i in range(4)))
                          +dot(NS,tuple(charges[i]*HS[i] for i in range(4)))))
    hmoment,hsum = category_moments(1,hard,hb,HA,HS)
    smoment,ssum = category_moments(2,soft,sb,HA,HS)
    direct_energy = 9*(2*dot(NA,tuple(v*v for v in HA))+dot(NS,tuple(v*v for v in HS)))-(2*q-p)*hsum-(2*p-q)*ssum
    equal(L0*L0*A,3*S*direct_energy)
    Ga,Gb = (2*B.derivative(axis)*A-B*A.derivative(axis) for axis in (4,5))
    residual = tuple(A*charge-B*value for charge,value in zip(C,vector))
    Nh = (2*lh-1)*(residual[4]+K*residual[1])
    Ns = -(2*lh-1)*(residual[4]+lh*residual[1])
    H,Js = 3*S*(2*q-p),3*S*(2*p-q)
    hnums = tuple(H*B*mass+direction*Nh for mass,direction in zip(hb,hd))
    snums = tuple(a*Js*B*mass+direction*Ns for mass,direction in zip(sb,sd))
    # Direct labelled-category residuals, with every mass denominator cleared.
    hm,_ = category_moments(1,hard,tuple(a*v for v in hnums),HA,HS)
    sm,_ = category_moments(2,soft,snums,HA,HS)
    Rc = tuple(tuple(3*a*L0*A*N[i]*charges[i]-27*a*S*B*N[i]*pot[i]
                     +hm[group][i]+sm[group][i] for i in range(4))
               for group,(N,pot) in enumerate(((NA,HA),(NS,HS))))
    expected = ((a*L0*(a*Ga+b*Gb)*F(1,4),-a*L0*(a*Ga+b*Gb)*F(1,4),
                 -a*L0*Ga*F(1,4),a*L0*Ga*F(1,4)),
                (-a*L0*Gb*F(1,2),a*L0*Gb*F(1,2),Poly(0),Poly(0)))
    for actual,wanted in zip(sum(Rc,()),sum(expected,())):
        equal(actual,wanted)
    hterms,hstrong,hendpoints = swap_terms(1,hard,HA,HS,hphysical)
    sterms,sstrong,sendpoints = swap_terms(2,soft,HA,HS,sphysical)
    rhs = a*dot(hnums,hterms)+dot(snums,sterms)
    rhs_strong = a*dot(hnums,hstrong)+dot(snums,sstrong)
    delta = tuple(s-h for h,s in zip(HA,HS))
    coercive = dot(tuple(n+s for n,s in zip(NA,NS)),tuple(v*v for v in delta))
    equal(a*dot(hnums,hendpoints)+dot(snums,sendpoints),9*a*S*B*coercive)
    Npb = sign*(2*p*q*L0*PH*A+S*B*Rnum)
    defect = a*L0*L0*F(1,2)*((a*b-t)*Ga+(b*b+b-2)*Gb)
    equal(3*a*Npb,rhs+defect)
    equal(3*a*(Npb-3*S*B*coercive),rhs_strong+defect)
    equal(delta[1]-delta[0],L0*(b-1))
    return {'index':row['index'],'sign':sign,'context':row['context'],
            'fixed_charge_permutation':True,'physical_gauge_and_shifted_duals':True,
            'linear_P_and_quadratic_correction':True,
            'direct_category_energy_matches_raw_reconstruction':True,
            'eight_category_residual_identities':True,
            'swap_identity_with_explicit_angular_defect':True,
            'coercive_swap_identity_with_explicit_angular_defect':True,
            'full_stationarity_makes_PB_automatic':True,
            'PB_strict_under_positive_populations_and_b_less_than_1':True,
            'strictness_is_not_a_new_context_exclusion':True,
            'sha256_polynomials':{'A':digest(A),'B':digest(B),'Ga':digest(Ga),'Gb':digest(Gb),
                                  'physical_Rnum_scaled_by_L0_squared':digest(Rnum),
                                  'PB_numerator_scaled_by_L0_squared':digest(Npb),
                                  'coercive_term_scaled_by_L0_squared':digest(coercive)}}


def output_file(requested):
    if requested.is_dir() or requested.suffix == '':
        requested.mkdir(parents=True,exist_ok=True)
        return requested/'pb_swap_verification.json'
    requested.parent.mkdir(parents=True,exist_ok=True)
    return requested


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=HERE/'pb_swap_verification.json')
    parser.add_argument('--index',type=int,help='Optional diagnostic restriction; not the full certificate.')
    args = parser.parse_args()
    signal.alarm(540)
    started = time.monotonic()
    source = json.loads((ROOT/'experiments/round74/remaining_cards.json').read_text())
    rows = {row['index']:row for row in source['cards']}
    remaining = json.loads((ROOT/'experiments/round74/remaining_after.json').read_text())['remaining']
    checked = []
    for row in remaining:
        if args.index is not None and row['index'] != args.index:
            continue
        for sign in row['open_signs']:
            checked.append(check_context(rows[row['index']],sign))
    if args.index is None:
        assert len(checked) == 47 and len({r['index'] for r in checked}) == 28
    result = {'status':'PASS_EXACT_PB_SWAP_DECOMPOSITION_NO_NEW_EXCLUSION',
              'signed_contexts':len(checked),'labels':len({r['index'] for r in checked}),
              'full_47_context_check':args.index is None,
              'records':checked,'new_exclusions':[],
              'scope':'Uniform exact polynomial identities in six independent variables; stationarity is never assumed during identity verification. The analytical nonnegative decomposition uses full stationarity, nonnegative reconstructed masses and every dual inequality. No new uniform support exclusion, CP existence or formal compilation is claimed.',
              'elapsed_seconds':time.monotonic()-started,
              'sha256':{relative:sha256((ROOT/relative).read_bytes()).hexdigest() for relative in SOURCES}}
    result['sha256']['experiments/round75_pb/check_swap_decomposition.py'] = sha256(Path(__file__).read_bytes()).hexdigest()
    destination = output_file(args.output)
    destination.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':result['status'],'signed_contexts':len(checked),
                      'elapsed_seconds':result['elapsed_seconds'],'output':str(destination)}),flush=True)


if __name__ == '__main__':
    main()

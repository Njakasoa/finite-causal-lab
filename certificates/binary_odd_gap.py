"""Independent incidence/Laplacian checker for finite BO witnesses."""

from fractions import Fraction as F
import json
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def integer(value):
    require(type(value) is int, 'integer expected')
    return value


def fraction(value):
    require(type(value) is str, 'rational string expected')
    try:
        result = F(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError('invalid rational') from error
    require(str(result) == value, 'noncanonical rational')
    return result


def cells(rows, T, rational):
    require(type(rows) is list and rows, 'nonempty cell list expected')
    found = {}
    for row in rows:
        require(type(row) is list and len(row) == 2, 'invalid cell')
        mask = integer(row[0])
        weight = fraction(row[1]) if rational else integer(row[1])
        require(0 <= mask < 2**T and weight > 0 and mask not in found, 'invalid cell value')
        found[mask] = weight
    return found


def degrees(data, T, size, t, high):
    return sum(w for mask, w in data.items()
               if mask.bit_count() == size and bool(mask & (1 << t)) == high)


def verify_counterexample(doc):
    require(type(doc) is dict and set(doc)=={'schema','dominant','inverse_high',
            'energy','optimal_energy','rayleigh_ell'} and type(doc['schema']) is int
            and doc['schema']==1,'counterexample schema')
    B=cells(doc['dominant'],5,True)
    require(len(B)==18 and all(mask.bit_count() in (2,3) for mask in B),'counterexample support')
    for t in range(5):
        for high in (False,True):
            require(degrees(B,5,2,t,high)==F(2 if high else 3,5) and
                    degrees(B,5,3,t,high)==F(3 if high else 2,5),'counterexample degrees')
    require(all(B.get(31^mask)==w for mask,w in B.items()),'counterexample complement')
    e=[F(2,5)]*3+[F(-3,5)]*2
    require(type(doc['inverse_high']) is list and len(doc['inverse_high'])==5,'inverse vector')
    h=list(map(fraction,doc['inverse_high']))
    def apply(vector):
        result=[[F(0),F(0)] for _ in range(5)]
        for mask,w in B.items():
            values=[vector[t] if mask>>t&1 else -vector[t] for t in range(5)]
            for t in range(5):
                result[t][(mask>>t)&1]+=w*sum(values[t]-values[u] for u in range(5) if u!=t)
        require(all(x+y==0 for x,y in result),'tangent invariance')
        return [pair[1] for pair in result]
    require(apply(h)==e,'inverse equation')
    ell=fraction(doc['rayleigh_ell']); require(ell==F(67,15),'counterexample quotient')
    Le=apply(e)
    require(sum(x*y for x,y in zip(e,Le))==ell*sum(x*x for x in e) and
            Le!=[ell*x for x in e],'quotient without eigenvector')
    variance=sum(w*(F((mask&7).bit_count())-F(6,5))**2
                 for mask,w in B.items() if mask.bit_count()==2)
    require(variance==F(4,25),'minimal variance')
    energy=F(5,24)**2*sum(x*y for x,y in zip(e,h))/2
    require(fraction(doc['energy'])==energy==F(3844575,658224704) and
            fraction(doc['optimal_energy'])==F(25,4288)<energy,'strict counterexample energy')
    return dict(verified=True,energy=str(energy),optimal_energy='25/4288',
                scope='exact quadratic counterexample; not a finite-q spectral optimum')


def verify(doc):
    require(type(doc) is dict and set(doc) == {'schema', 'models'} and
            type(doc['schema']) is int and doc['schema'] == 1, 'schema')
    require(type(doc['models']) is list and doc['models'], 'models')
    seen, constants, dominant_count, seed_count = set(), {}, 0, 0
    for row in doc['models']:
        require(type(row) is dict and set(row) == {
            'T','residue','q0','theta','delta_high','ell','constant',
            'orbit_weights','dominant','seed','increment'}, 'model keys')
        T, residue, q = (integer(row[x]) for x in ('T','residue','q0'))
        require(T >= 3 and T % 2 == 1 and 0 <= residue < T, 'parameters')
        require((T,residue) not in seen, 'duplicate model')
        seen.add((T,residue))
        k = T // 2
        require(q >= 4*T and q % T == residue, 'seed class')
        theta = F(k*(q-k), T) % 1
        require(fraction(row['theta']) == theta, 'theta')
        raw_e = row['delta_high']
        require(type(raw_e) is list and len(raw_e) == T, 'profile length')
        e = list(map(fraction, raw_e))
        require(sum(e) == 0 and all(x+theta in (0,1) for x in e), 'minimal profile')
        s, v = int(T*theta), sum(x*x for x in e)
        require(v == T*theta*(1-theta), 'profile norm')
        ell, claimed = fraction(row['ell']), fraction(row['constant'])
        tau, c = (k*theta) % 1, F(T,T*T-1)
        require(ell == (T-4*tau*(1-tau)/v if v else T) and ell > 0, 'curvature')
        require(claimed == c*c*v/(2*ell), 'constant')
        orbit = row['orbit_weights']
        require(type(orbit) is list and orbit, 'orbit weights')
        law = {}
        for pair in orbit:
            require(type(pair) is list and len(pair) == 2, 'orbit row')
            j,w = integer(pair[0]),fraction(pair[1])
            require(max(0,k-(T-s)) <= j <= min(k,s) and w>0 and j not in law,'orbit value')
            law[j] = w
        require(sum(law.values()) == 1 and sum(j*w for j,w in law.items()) == k*theta,
                'orbit moments')
        require(sum((j-k*theta)**2*w for j,w in law.items()) == tau*(1-tau),'orbit variance')
        B,A,H = (cells(row[key],T,rational) for key,rational in
                 (('dominant',True),('seed',False),('increment',False)))
        marked = sum(1<<t for t,x in enumerate(e) if x == 1-theta)
        for data in (B,A,H):
            require(all(mask.bit_count() in (k,k+1) for mask in data),'noncentral cell')
        require(sum(B.values()) == 2 and sum(A.values()) == 2*q+1 and
                sum(H.values()) == 2*T,'total masses')
        full=(1<<T)-1
        actual_law = {}
        for mask,w in B.items():
            if mask.bit_count() == k:
                j=(mask&marked).bit_count()
                actual_law[j]=actual_law.get(j,0)+w
            require(B.get(full^mask) == w, 'complement weights')
        require(actual_law == law,'orbit coverage')
        delta = [[-x,x] for x in e]
        lap = [[F(0),F(0)] for _ in range(T)]
        for mask,w in B.items():
            bits=[(mask>>t)&1 for t in range(T)]
            # Direct pair incidence, not the closed-form curvature formula.
            for t in range(T):
                lap[t][bits[t]] += w*sum(delta[t][bits[t]]-delta[u][bits[u]]
                                         for u in range(T) if u != t)
        require(lap == [[ell*x for x in pair] for pair in delta], 'eigenvector')
        for t in range(T):
            for high in (False,True):
                lower=F(k if high else k+1,T)
                require(degrees(B,T,k,t,high)==lower and
                        degrees(B,T,k+1,t,high)==1-lower,'dominant layer degrees')
                require(degrees(H,T,k,t,high)==T*lower and
                        degrees(H,T,k+1,t,high)==T*(1-lower),'increment degrees')
                wanted=lower*(q-k)+(e[t] if high else -e[t])
                require(degrees(A,T,k,t,high)==wanted and
                        degrees(A,T,k+1,t,high)==q+int(high)-wanted,'seed degrees')
        if v:
            require(c*c*(v+2)/(2*T)>claimed,'nonminimal separation')
        constants[f'{T}:{residue}']=str(claimed)
        dominant_count += len(B)
        seed_count += len(A)
    return dict(verified=True, models=len(seen), dominant_cells=dominant_count,
                seed_cells=seed_count, constants=constants,
                scope='finite rational identities; asymptotic optimality uses analytical BO and IG')


if __name__ == '__main__':
    print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))

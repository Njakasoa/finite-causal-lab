"""Independent marginal, elimination, normalization and collision audits.

The affine ranks and all marginal identities are recomputed from category
counts. Geometry checker imports no pulling triangulation constructor.
The stationarity model uses pair differences; comparison target uses45
category-count outer products.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
import argparse
import copy
import importlib.util
import json
import signal
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
from pair_model import build, RAW
sys.path.insert(0, str(ROOT / 'experiments/round39_central'))
from polynomial_exact import constant, variable, plus, times, scaled, diff
sys.path.insert(0, str(ROOT / 'experiments/round39'))
from check_polytope_cover import verify, rank


def dot(left, right):
    return plus(*(times(a,b) for a,b in zip(left,right)))


def affine_model(s):
    # Affine coordinates 1,alpha,rho,p,q,theta,eta,kappa.
    unit = lambda i: tuple(F(int(i==j)) for j in range(8))
    add = lambda *rows: tuple(sum(x) for x in zip(*rows))
    mul = lambda row,k: tuple(k*x for x in row)
    one,alpha,rho,p,q,theta,eta,kappa = [unit(i) for i in range(8)]
    alpha_s, rho_s = add(alpha,mul(p,-s)), add(rho,mul(q,s))
    v0 = add(mul(alpha,6),mul(rho,3),mul(p,-2*s),mul(q,s),mul(one,-3))
    v2 = add(mul(rho,4),alpha_s,mul(one,-3))
    hard = [
        ((1,2,4),add(mul(one,2),mul(rho,-2),mul(alpha_s,-2),theta)),
        ((0,3,4),add(mul(rho,2),mul(theta,-1))),
        ((0,2,5),add(mul(alpha_s,2),mul(theta,-1))), ((0,3,5),theta),
        ((1,0,6),add(one,mul(rho_s,-1),mul(eta,-1))), ((1,1,6),eta),
        ((0,0,7),add(rho_s,mul(v0,-1),theta,eta)),
        ((1,0,7),add(v0,mul(theta,-1),mul(eta,-1))),
    ]
    soft = [
        ((0,3,6),add(mul(one,2),mul(alpha,-2),mul(rho_s,-2))),
        ((1,3,6),mul(alpha,2)), ((0,3,7),mul(rho_s,2)),
        ((3,2,4),add(one,mul(alpha_s,-1),mul(kappa,-1))), ((3,3,4),kappa),
        ((2,2,5),add(alpha_s,mul(v2,-1),kappa)), ((3,2,5),add(v2,mul(kappa,-1))),
    ]
    expected = [
        [mul(add(one,mul(alpha,-1)),4),mul(alpha,4),mul(add(one,mul(rho,-1)),2),mul(rho,2),
         mul(add(one,mul(alpha_s,-1)),2),mul(alpha_s,2),add(one,mul(rho_s,-1)),rho_s],
        [mul(add(one,mul(alpha,-1)),2),mul(alpha,2),mul(add(one,mul(rho,-1)),4),mul(rho,4),
         add(one,mul(alpha_s,-1)),alpha_s,mul(add(one,mul(rho_s,-1)),2),mul(rho_s,2)],
    ]
    for cells,margins in zip((hard,soft),expected):
        columns = [[word.count(i) for word,_ in cells] for i in range(8)]
        assert rank(columns)==6, 'marginal rank'
        assert len(cells)-rank(columns)==(2 if cells is hard else 1), 'free masses'
        for i,wanted in enumerate(margins):
            actual=tuple(sum(word.count(i)*mass[j] for word,mass in cells) for j in range(8))
            assert actual==wanted, 'category marginal'
    return locals()


def elimination_rows(s):
    """Reconstruct all nine theta and four kappa comparisons directly."""
    affine = affine_model(s)
    one,alpha,rho,p,q = [affine[k] for k in ('one','alpha','rho','p','q')]
    alpha_s,rho_s,v0,v2 = [affine[k] for k in ('alpha_s','rho_s','v0','v2')]
    add,mul=affine['add'],affine['mul']
    zero=mul(one,0)
    lows = [zero,add(mul(rho,2),mul(alpha_s,2),mul(one,-2)),add(v0,mul(one,-1))]
    highs = [mul(rho,2),mul(alpha_s,2),v0]
    theta_comparisons = [add(hi,mul(lo,-1)) for lo in lows for hi in highs]
    kappa_comparisons = [add(hi,mul(lo,-1))
                        for lo in (zero,add(v2,mul(alpha_s,-1)))
                        for hi in (add(one,mul(alpha_s,-1)),v2)]
    amin,amax,rmin,rmax=(2,1,1,2) if s==1 else (1,2,2,1)
    base = [p,q,add(mul(p,2),mul(q,-1)),add(mul(q,2),mul(p,-1)),
            add(alpha,mul(p,-amin)),add(one,mul(alpha,-1),mul(p,-amax)),
            add(rho,mul(q,-rmin)),add(one,mul(rho,-1),mul(q,-rmax))]
    # Explicit nonnegative consequences used to remove comparisons.
    assert theta_comparisons[0]==mul(rho,2)
    assert theta_comparisons[1]==mul(alpha_s,2)
    assert theta_comparisons[3]==mul(add(one,mul(alpha_s,-1)),2)
    assert theta_comparisons[4]==mul(add(one,mul(rho,-1)),2)
    assert theta_comparisons[8]==one
    assert kappa_comparisons[0]==add(one,mul(alpha_s,-1))
    assert kappa_comparisons[3]==alpha_s
    needed=base+[theta_comparisons[i] for i in (2,5,6,7)]
    needed += [add(one,mul(alpha,-1),mul(rho_s,-1)),kappa_comparisons[1],kappa_comparisons[2]]
    assert all(not any(row[5:]) for row in needed)
    return [tuple(row[:5]) for row in needed]


def audit_domain(domain):
    rows = [tuple(map(F,row)) for _,row in domain['inequalities']]
    assert rows==elimination_rows(domain['s']), 'exact elimination rows'
    assert domain['strict_rows']==['p','q','ratio_low','ratio_high','triangle']
    return verify(domain)


def load_module(name,path):
    specification=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def audit_model(s, compare=True):
    model=build(s)
    a=model['a']
    identities={}
    for name in ('Mt','Me','Mk'):
        image=[dot(row,a) for row in model[name]]
        identities[name+'_radial']=dot(a,image)
        identities[name+'_tangent']=dot([diff(entry) for entry in a],image)
    # eta and kappa cancel on the whole3D W; theta leaves its quadratic normal.
    one,lam=constant(1),variable(4)
    W=[[one,{}, {},{},one],[{},one,{}, {},{}],[{}, {},one,one,{}]]
    for name in ('Me','Mk'):
        for i in range(3):
            for j in range(i,3):
                identities[name+'_W_'+str(i)+str(j)]=dot(W[i],[dot(row,W[j]) for row in model[name]])
    image_t=[dot(row,a) for row in model['Mt']]
    # Its W restriction is -2tau*Q_phi with phi=x(y-x)+z^2.
    projected_t=[dot(row,image_t) for row in W]
    target_t=[times(model['tau'],plus(one,times(lam,lam))),scaled(model['tau'],-1),
              scaled(times(model['tau'],lam),-2)]
    for i in range(3):
        identities['theta_W_normal_'+str(i)]=plus(projected_t[i],scaled(target_t[i],-1))
    identities['critical_definition']=plus(model['C'],scaled(times(diff(model['B']),model['A']),-2),times(model['B'],diff(model['A'])))
    assert all(not value for value in identities.values()), 'polynomial reduction identities'
    assert max(k[4] for k in model['C'])<=4, 'quartic cancellation'
    compared=[]
    if compare:
        root_path=ROOT/'experiments/round50_scalar'
        old_path=list(sys.path)
        sys.path.insert(0,str(root_path))
        previous=sys.modules.pop('count_model',None)
        try:
            root=load_module('root_scalar50',root_path/'scalar_model.py').source(s)
        finally:
            sys.path[:]=old_path
            sys.modules.pop('count_model',None)
            if previous is not None:sys.modules['count_model']=previous
        for key in ('A','B','C','Q','J'):
            assert model[key]==root[key], 'independent pair/count comparison '+key
            compared.append(key)
        lower=lambda entry:{k[:4]+(0,):v for k,v in entry.items()}
        assert model['M']==[[lower(entry) for entry in row] for row in root['raw']['M']]
        assert model['b']==[lower(entry) for entry in root['raw']['b']]
        compared+=['M25','b5']
    return dict(s=s,identities=len(identities),identity_names=sorted(identities),
                independent_comparisons=compared,
                polynomial_degrees={key:[max(sum(k[:4]) for k in model[key]),max(k[4] for k in model[key])]
                                    for key in ('A','B','C','Q','J')})


def main():
    signal.alarm(530)
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=HERE/'reduction_verification.json')
    args=parser.parse_args()
    start=time.monotonic()
    domains=json.loads((HERE/'domains.json').read_text())['domains']
    results=[audit_domain(domain) for domain in domains]
    models=[audit_model(s) for s in (-1,1)]
    rejected=[]
    for name,mutate in [
        ('shifted vertex',lambda d:d['vertices'][0].__setitem__(0,'1/997')),
        ('missing simplex',lambda d:d['simplices'].pop()),
        ('duplicate simplex',lambda d:d['simplices'].append(d['simplices'][0])),
        ('false kappa elimination',lambda d:d['inequalities'][-1][1].__setitem__(0,'3')),
        ('wrong sign population',lambda d:d['inequalities'][4][1].__setitem__(3,'-17')),
    ]:
        changed=copy.deepcopy(domains[0]);mutate(changed)
        try:audit_domain(changed)
        except (AssertionError,IndexError):rejected.append(name)
        else:raise AssertionError('mutation survived: '+name)
    report=dict(status='PASS',domains=results,models=models,mutations_rejected=rejected,
                marginal_identities=32,affine_ranks=[6,6],free_mass_dimensions=[2,1],
                scope='Exact mass projection and collision stationarity reduction; no sign certificate here',
                elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(report,sort_keys=True))


if __name__=='__main__':
    main()

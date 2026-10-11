"""TG43 independent model39, direct Bernstein conversion and all zero faces."""
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb, factorial
from pathlib import Path
import argparse, json, signal, sys, time

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from symbolic_reduction import cleared, inverse_reduction
from polynomial_exact import constant, variable, plus, scaled, times, divide_linear
from bernstein_exact import affine_integer, integer_from_bernstein

NORMALIZATION = {'Mhat':'9pq(p+q)M', 'bhat':'3pq b',
                 'P':'(X,X-lambda U,lambda X,U,X)',
                 'G':'NU-NX', 'critical':'Nprime D-N Dprime'}


def require(condition,message):
    if not condition:
        raise ValueError(message)


def digest(value):
    return sha256(json.dumps(value,default=str,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def polynomial_digest(poly):
    return digest([(list(k),str(v)) for k,v in sorted(poly.items())])


def terminal(poly):
    result = {}
    for exponents,coefficient in poly.items():
        key = exponents[:4]+(0,)
        result[key] = result.get(key,F(0))+coefficient
    return {key:value for key,value in result.items() if value}


def direct_bernstein(power,n):
    """n! times rational Bernstein coefficients of an integer power polynomial."""
    require(all(key[4]==0 and sum(key[:4])<=n for key in power),'terminal degree and variables')
    result = {}
    for beta in product(range(n+1),repeat=4):
        if sum(beta)>n:
            continue
        value = 0
        for key,coefficient in power.items():
            k = key[:4]
            if any(i>j for i,j in zip(k,beta)):
                continue
            multiplier = factorial(n-sum(k))
            for i,j in zip(k,beta):
                multiplier *= factorial(i)*comb(j,i)
            value += coefficient*multiplier
        if value:
            result[beta+(0,)] = value
    return result,factorial(n)


def all_zero_faces(bern,n,vertices):
    # Every coefficient is nonnegative. A face is zero precisely when no
    # positive coefficient has barycentric support entirely within it.
    supports = []
    for key,value in bern.items():
        require(value>0,'all nonzero terminal coefficients strictly positive')
        exponents = (n-sum(key[:4]),)+key[:4]
        supports.append(frozenset(i for i,j in enumerate(exponents) if j))
    empty = []
    for mask in range(1,32):
        face = frozenset(i for i in range(5) if mask&(1<<i))
        if not any(support<=face for support in supports):
            empty.append(face)
    maximal = [face for face in empty if not any(face<other for other in empty)]
    rows = []
    forms = [('p',(0,0,1,0)),('q',(0,0,0,1)),
             ('2p-q',(0,0,2,-1)),('2q-p',(0,0,-1,2))]
    for face in maximal:
        ids = sorted(face)
        excluded = [name for name,row in forms if
                    all(sum(a*b for a,b in zip(row,vertices[i]))==0 for i in ids)]
        rows.append({'vertices':ids,'excluded_by_strict_size_or_ratio':excluded})
    return rows


def corner(poly,s):
    one = constant(1)
    p,q = variable(2),variable(3)
    forms = [scaled(plus(one,scaled(p,s)),F(1,3)),
             scaled(plus(one,scaled(q,-s)),F(1,3)),p,q]
    powers = []
    for axis,form in enumerate(forms):
        axis_powers = [one]
        for _ in range(max((k[axis] for k in poly),default=0)):
            axis_powers.append(times(axis_powers[-1],form))
        powers.append(axis_powers)
    out = {}
    for key,value in poly.items():
        require(key[4]==0,'corner uses terminal polynomials')
        out = plus(out,scaled(times(*(powers[i][key[i]] for i in range(4))),value))
    return out


def expected_record(domain):
    s,event = domain['s'],domain['event']
    model = inverse_reduction(cleared('1000','A<B','low',0 if event=='zero' else 2,s))
    source = terminal(plus(model['NU'],scaled(model['NX'],-1)))
    gap,remainder = divide_linear(source,2,3)
    require(not remainder,'positive factor p+q exact division')
    quotient,remainder = divide_linear(gap,2,3)
    require(bool(remainder),'exactly one p+q factor')
    require(max(sum(k[:4]) for k in gap)==6,'exact endpoint parameter degree')
    identities = None
    if event=='p00':
        critical = terminal(model['critical'])
        require(not corner(critical,s),'critical identically zero at mu1=mu2=1')
        require(not corner(gap,s),'gap identically zero at mu1=mu2=1')
        identities = {'substitution':{'alpha':'(1+s p)/3','rho':'(1-s q)/3'},
                      'critical_endpoint_digest':polynomial_digest(critical),
                      'critical_corner_zero':True,'gap_corner_zero':True}
    rows = []
    for index,ids in enumerate(domain['simplices']):
        vertices = [tuple(map(F,domain['vertices'][i])) for i in ids]
        power,a = affine_integer(gap,vertices,6)
        bern,b = direct_bernstein(power,6)
        require(integer_from_bernstein(bern,6,0)==power,'direct Bernstein inverse identity')
        faces = all_zero_faces(bern,6,vertices)
        corners = []
        for face in faces:
            if face['excluded_by_strict_size_or_ratio']:
                continue
            global_ids = [ids[i] for i in face['vertices']]
            require(event=='p00','zero support strict endpoint gap')
            for i in global_ids:
                alpha,rho,p,q = map(F,domain['vertices'][i])
                require(2*alpha+rho-F(2*s,3)*p+F(s,3)*q-1==0,'zero face has mu1=1')
                require(1-alpha-2*rho+F(s,3)*p-F(2*s,3)*q==0,'zero face has mu2=1')
            corners.append({'local_vertices':face['vertices'],'global_vertices':global_ids,
                            'mu1_minus_one':'0','one_minus_mu2':'0'})
        count = comb(10,4)
        rows.append({'simplex':index,'vertex_indices':ids,'parameter_degree':6,
                     'lambda_degree':0,'basis_count':count,'positive_count':len(bern),
                     'zero_count':count-len(bern),'negative_count':0,
                     'positive_scale':[a,b],
                     'power_digest':digest([(list(k),v) for k,v in sorted(power.items())]),
                     'coefficient_digest':digest([(list(k),str(F(v,a*b))) for k,v in sorted(bern.items())]),
                     'maximal_zero_faces':faces,'legitimate_corner_faces':corners})
    return {'s':s,'event':event,'phase':0 if event=='zero' else 2,
            'triangle':'low','ordering':'both','domain_digest':digest(domain),
            'removed_positive_size_factors':1,'terminal_gap_digest':polynomial_digest(gap),
            'corner_identities':identities,'charts':rows,
            'basis_count':sum(r['basis_count'] for r in rows),
            'positive_count':sum(r['positive_count'] for r in rows),
            'zero_count':sum(r['zero_count'] for r in rows),
            'legitimate_corner_faces':sum(len(r['legitimate_corner_faces']) for r in rows)}


def structural(certificate,domains):
    require(certificate.get('version')==1,'version')
    require(certificate.get('status')=='EXACT_TERMINAL_GAP_CERTIFICATE','producer status')
    require(certificate.get('normalization')==NORMALIZATION,'normalization and critical sign')
    require(certificate.get('endpoint')=='1','terminal endpoint')
    require(certificate.get('strict_size_and_ratio')==['p>0','q>0','2p-q>0','2q-p>0'],'strict contract')
    require(certificate.get('conclusion')=='G(1)>=0; C(1)<0 implies G(1)>0','conditional conclusion')
    records = certificate.get('records',[])
    require(len(records)==len(domains),'all four domains')
    for record,domain in zip(records,domains):
        require((record.get('s'),record.get('event'))==(domain['s'],domain['event']),'domain selector')
        require(record.get('triangle')=='low' and record.get('ordering')=='both','both lower orders')
        require(record.get('removed_positive_size_factors')==1,'positive size factor')
        require(len(record.get('charts',[]))==len(domain['simplices']),'all simplexes')
        for i,row in enumerate(record['charts']):
            require(row.get('simplex')==i and row.get('vertex_indices')==domain['simplices'][i],'simplex selector')
            require(row.get('parameter_degree')==6 and row.get('lambda_degree')==0 and row.get('basis_count')==210,'exact degree and coefficient count')
            require(row.get('negative_count')==0,'nonnegative coefficient inventory')
            require(len(row.get('positive_scale',[]))==2 and all(type(v) is int and v>0 for v in row['positive_scale']),'positive clearing scales')


def validate(certificate,expected,domains):
    structural(certificate,domains)
    require(certificate==expected,'independent complete reconstruction and zero face classification')


def mutation_checks(certificate,expected,domains):
    cases = []
    def add(name,change):
        item = deepcopy(certificate)
        change(item)
        cases.append((name,item))
    add('version',lambda c:c.__setitem__('version',2))
    add('terminal endpoint',lambda c:c.__setitem__('endpoint','1/2'))
    add('critical sign',lambda c:c['normalization'].__setitem__('critical','N Dprime-Nprime D'))
    add('matrix normalization',lambda c:c['normalization'].__setitem__('Mhat','9pqM'))
    add('size strictness',lambda c:c['strict_size_and_ratio'].pop())
    add('conditional conclusion',lambda c:c.__setitem__('conclusion','G(1)>0 unconditionally'))
    add('missing domain',lambda c:c['records'].pop())
    add('population sign',lambda c:c['records'][0].__setitem__('s',1))
    add('event selector',lambda c:c['records'][0].__setitem__('event','p00'))
    add('order coverage',lambda c:c['records'][0].__setitem__('ordering','A<B'))
    add('positive factor',lambda c:c['records'][0].__setitem__('removed_positive_size_factors',2))
    add('domain fingerprint',lambda c:c['records'][0].__setitem__('domain_digest','0'*64))
    add('polynomial fingerprint',lambda c:c['records'][0].__setitem__('terminal_gap_digest','0'*64))
    add('missing simplex',lambda c:c['records'][0]['charts'].pop())
    add('duplicated simplex',lambda c:c['records'][0]['charts'].append(deepcopy(c['records'][0]['charts'][0])))
    add('positive scale',lambda c:c['records'][0]['charts'][0]['positive_scale'].__setitem__(0,c['records'][0]['charts'][0]['positive_scale'][0]+1))
    add('coefficient fingerprint',lambda c:c['records'][0]['charts'][0].__setitem__('coefficient_digest','0'*64))
    add('negative coefficient',lambda c:c['records'][0]['charts'][0].__setitem__('negative_count',1))
    add('missing null face',lambda c:c['records'][0]['charts'][0]['maximal_zero_faces'].pop())
    add('wrong corner substitution',lambda c:c['records'][2]['corner_identities']['substitution'].__setitem__('rho','(1+s q)/3'))
    add('critical corner identity',lambda c:c['records'][2]['corner_identities'].__setitem__('critical_corner_zero',False))
    # A legitimate corner face is present in at least one p00 chart.
    index = next(i for i,row in enumerate(certificate['records'][2]['charts']) if row['legitimate_corner_faces'])
    add('unjustified strictness',lambda c:c['records'][2]['charts'][index]['legitimate_corner_faces'].clear())
    rejected = []
    for name,item in cases:
        try:
            validate(item,expected,domains)
        except ValueError:
            rejected.append(name)
        else:
            raise AssertionError('accepted mutation: '+name)
    return rejected


def main():
    signal.alarm(520)
    parser = argparse.ArgumentParser()
    parser.add_argument('--certificate',type=Path,default=HERE/'certificate.json')
    parser.add_argument('--report',type=Path,default=HERE/'verification.json')
    args = parser.parse_args()
    started = time.monotonic()
    domains = json.loads((ROOT/'experiments/round41/lower_domains.json').read_text())['domains']
    certificate = json.loads(args.certificate.read_text())
    structural(certificate,domains)
    rows = [expected_record(domain) for domain in domains]
    expected = {'version':1,'status':'EXACT_TERMINAL_GAP_CERTIFICATE',
                'scope':'hard1000/P10; soft contained in lower zero or p00; eight positive integer categories, c,h>0',
                'normalization':NORMALIZATION,'endpoint':'1',
                'strict_size_and_ratio':['p>0','q>0','2p-q>0','2q-p>0'],
                'conclusion':'G(1)>=0; C(1)<0 implies G(1)>0',
                'records':rows,'charts':sum(len(r['charts']) for r in rows),
                'basis_count':sum(r['basis_count'] for r in rows),
                'positive_count':sum(r['positive_count'] for r in rows),
                'zero_count':sum(r['zero_count'] for r in rows)}
    validate(certificate,expected,domains)
    rejected = mutation_checks(certificate,expected,domains)
    result = {'status':'PASS','charts':expected['charts'],'basis_count':expected['basis_count'],
              'positive_count':expected['positive_count'],'zero_count':expected['zero_count'],
              'faces_examined':31*expected['charts'],
              'legitimate_corner_faces':sum(r['legitimate_corner_faces'] for r in rows),
              'mutations_rejected':len(rejected),'mutation_names':rejected,
              'independence':'frozen39 outer products; direct combinatorial Bernstein conversion and inverse; constructor frozen40 pair differences',
              'conclusion':expected['conclusion'],'elapsed_seconds':time.monotonic()-started}
    args.report.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print(json.dumps(result,sort_keys=True))


if __name__ == '__main__':
    main()

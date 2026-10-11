"""Independent frozen39 model, every coefficient, two inverse identities.

The constructor uses the pair differences40. Structural mutation checks
are cheap; one exact reconstruction is reused for all mutations.
"""
from copy import deepcopy
from pathlib import Path
import argparse, json, signal, sys, time
from critical_certificate import (ROOT, VERSION, STATUS, NORMALIZATION,
                                  get_domain, cells, make_certificate)

sys.path.insert(0, str(ROOT / 'experiments/round39_central'))
from symbolic_reduction import cleared, inverse_reduction


def require(condition, message):
    if not condition:
        raise ValueError(message)


def structural(cert, s, event):
    require(cert.get('version') == VERSION, 'certificate version')
    require(cert.get('status') == STATUS, 'producer status')
    require(cert.get('s') == s and cert.get('event') == event, 'domain selector')
    require(cert.get('triangle') == 'low' and cert.get('ordering') == 'both', 'lower closed support')
    require(cert.get('phase') == (0 if event == 'zero' else 2), 'phase index')
    require(cert.get('soft_cells') == cells(event), 'all soft cells')
    require(cert.get('normalization') == NORMALIZATION, 'physical and polynomial normalization')
    require(cert.get('removed_positive_size_factors') == 1, 'positive p+q factor')
    require(cert.get('lambda_interval') == ['0','1'], 'full interval for prefix')
    require(cert.get('prefix_lambda_indices') == list(range(6)), 'all six prefix indices')
    require(cert.get('half_lambda_interval') == ['0','1/2'] and
            cert.get('strict_lower_interval') == '[0,1/2]', 'lower half and its endpoint')
    domain = get_domain(s,event)
    require(cert.get('domain_digest') is not None, 'domain fingerprint')
    rows = cert.get('charts',[])
    require(len(rows) == len(domain['simplices']), 'complete simplex inventory')
    for i,row in enumerate(rows):
        require(row.get('simplex') == i and row.get('vertex_indices') == domain['simplices'][i], 'simplex selection')
        require(row.get('parameter_degree') == 17 and row.get('lambda_degree') == 6 and
                row.get('basis_count') == 41895, 'exact degrees and coefficient count')
        require(row.get('negative_counts_by_lambda_index',[])[:6] == [0]*6, 'nonnegative prefix')
        require(len(row.get('negative_counts_by_lambda_index',[])) == 7, 'complete index counts')
        require(all(key[4] == 6 and value < 0 for key,value in row.get('negative_coefficients',[])), 'terminal negative coefficients only')
        require(row.get('prefix_nonnegative') is True and row.get('lambda_zero_strict') is True and
                row.get('half_strict') is True, 'strict positive constant slice and lower half')
        for name in ('positive_scale','half_positive_scale'):
            values = row.get(name,[])
            require(len(values) == 2 and all(type(v) is int and v > 0 for v in values), 'positive clearing scales')
        require(row['half_positive_scale'] == [64*row['positive_scale'][0],row['positive_scale'][1]], 'half restriction scale')
        for name in ('lambda_zero_faces','half_interior_zero_faces','half_lower_endpoint_zero_faces','half_upper_endpoint_zero_faces'):
            require(all(face.get('excluded_by_strict_size_or_ratio') for face in row.get(name,[])), 'excluded zero faces')


def validate(cert, expected, s, event):
    structural(cert,s,event)
    require(cert == expected, 'independent complete reconstruction, all coefficients and zero faces')


def mutations(cert, expected, s, event):
    cases = []
    def altered(name,change):
        item = deepcopy(cert)
        change(item)
        cases.append((name,item))
    altered('version', lambda c:c.__setitem__('version',2))
    altered('population sign', lambda c:c.__setitem__('s',-s))
    altered('event', lambda c:c.__setitem__('event','p00' if event == 'zero' else 'zero'))
    altered('triangle', lambda c:c.__setitem__('triangle','high'))
    altered('order coverage', lambda c:c.__setitem__('ordering','A<B'))
    altered('active cell omission', lambda c:c['soft_cells'].pop())
    altered('physical normalization', lambda c:c['normalization'].__setitem__('Mhat','9pqM'))
    altered('critical sign', lambda c:c['normalization'].__setitem__('critical','N Dprime-Nprime D'))
    altered('positive factor', lambda c:c.__setitem__('removed_positive_size_factors',2))
    altered('missing prefix index', lambda c:c['prefix_lambda_indices'].pop())
    altered('lower half interval', lambda c:c.__setitem__('half_lambda_interval',['0','1']))
    altered('half endpoint contract', lambda c:c.__setitem__('strict_lower_interval','[0,1/2)'))
    altered('domain fingerprint', lambda c:c.__setitem__('domain_digest','0'*64))
    altered('polynomial fingerprint', lambda c:c.__setitem__('polynomial_digest','0'*64))
    altered('missing simplex', lambda c:c['charts'].pop())
    altered('duplicated simplex', lambda c:c['charts'].append(deepcopy(c['charts'][0])))
    altered('coefficient fingerprint', lambda c:c['charts'][0].__setitem__('coefficient_digest','0'*64))
    altered('half coefficient fingerprint', lambda c:c['charts'][0].__setitem__('half_coefficient_digest','0'*64))
    altered('half upper endpoint fingerprint', lambda c:c['charts'][0].__setitem__('half_upper_coefficient_digest','0'*64))
    altered('positive scale', lambda c:c['charts'][0]['positive_scale'].__setitem__(0,c['charts'][0]['positive_scale'][0]+1))
    altered('half binomial scale', lambda c:c['charts'][0]['half_positive_scale'].__setitem__(0,c['charts'][0]['half_positive_scale'][0]+1))
    altered('negative nonterminal index', lambda c:c['charts'][0]['negative_counts_by_lambda_index'].__setitem__(5,1))
    altered('unexcluded zero face', lambda c:c['charts'][0]['lambda_zero_faces'].append({'vertices':[0,1,2,3,4],'excluded_by_strict_size_or_ratio':[]}))
    altered('unexcluded half upper endpoint face', lambda c:c['charts'][0]['half_upper_endpoint_zero_faces'].append({'vertices':[0,1,2,3,4],'excluded_by_strict_size_or_ratio':[]}))
    rejected = []
    for name,item in cases:
        try:
            validate(item,expected,s,event)
        except ValueError:
            rejected.append(name)
        else:
            raise AssertionError('accepted mutation: '+name)
    return rejected


def check(s,event,certificate=None):
    started = time.monotonic()
    path = certificate or Path(__file__).with_name('certificate_'+event+'_s'+str(s)+'.json')
    cert = json.loads(path.read_text())
    structural(cert,s,event)
    model = inverse_reduction(cleared('1000','A<B','low',0 if event == 'zero' else 2,s))
    expected = make_certificate(model,s,event)
    validate(cert,expected,s,event)
    rejected = mutations(cert,expected,s,event)
    return {'status':'PASS','s':s,'event':event,'charts':len(cert['charts']),
            'basis_count':cert['total_basis_count'],'negative_terminal_count':cert['negative_count'],
            'half_positive_count':cert['half_positive_count'],'half_zero_count':cert['half_zero_count'],
            'mutations_rejected':len(rejected),'mutation_names':rejected,
            'model':'independent frozen39 outer products; constructor frozen40 pair differences',
            'identities':'affine substitution; full Bernstein inverse; binomial half restriction and its inverse; all31faces',
            'elapsed_seconds':time.monotonic()-started}


def main():
    signal.alarm(530)
    parser = argparse.ArgumentParser()
    parser.add_argument('--s',type=int,choices=(-1,1))
    parser.add_argument('--event',choices=('zero','p00'))
    parser.add_argument('--all',action='store_true')
    parser.add_argument('--certificate',type=Path)
    parser.add_argument('--report',type=Path)
    args = parser.parse_args()
    if args.all:
        require(args.s is None and args.event is None and args.certificate is None, 'exclusive all selector')
        cases = [(s,event) for event in ('zero','p00') for s in (-1,1)]
    else:
        require(args.s is not None and args.event is not None, 'select one domain')
        cases = [(args.s,args.event)]
    started = time.monotonic()
    rows = [check(s,event,args.certificate) for s,event in cases]
    result = {'status':'PASS','domains':rows,'charts':sum(r['charts'] for r in rows),
              'basis_count':sum(r['basis_count'] for r in rows),
              'mutations_rejected':sum(r['mutations_rejected'] for r in rows),
              'elapsed_seconds':time.monotonic()-started}
    output = args.report or Path(__file__).with_name('verification_all.json' if args.all else
                                                    'verification_'+args.event+'_s'+str(args.s)+'.json')
    output.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print(json.dumps(result,sort_keys=True))


if __name__ == '__main__':
    main()

"""Independent p01 model reconstruction, all coefficients and zero faces.

The transport model is the frozen outer-product reduction39, never
line_symbolic40. Mutations reuse one full exact reconstruction per domain.
"""
from copy import deepcopy
from pathlib import Path
import argparse, json, signal, sys, time
from order_certificate import ROOT, VERSION, STATUS, NORMALIZATION, cells, get_domain, make_certificate

sys.path.insert(0, str(ROOT / 'experiments/round39_central'))
from symbolic_reduction import cleared, inverse_reduction


def require(condition, message):
    if not condition: raise ValueError(message)


def structural(cert,s,triangle):
    require(cert.get('version')==VERSION,'certificate version')
    require(cert.get('status')==STATUS,'producer sign status')
    require(cert.get('s')==s and cert.get('triangle')==triangle,'domain selection')
    require(cert.get('ordering')=='A>B' and cert.get('event')=='p01' and cert.get('phase')==6,'support selection')
    require(cert.get('soft_cells')==cells(triangle),'complete closed support')
    require(cert.get('normalization')==NORMALIZATION,'physical and polynomial normalizations')
    require(cert.get('lambda_interval')==['1/3','1'] and cert.get('strict_lambda_interval')=='[1/3,1)','necessary ST interval')
    domain = get_domain(s,triangle); rows = cert.get('charts',[])
    require(len(rows)==len(domain['simplices']),'complete simplex inventory')
    for i,row in enumerate(rows):
        require(row.get('simplex')==i and row.get('vertex_indices')==domain['simplices'][i],'simplex ordering')
        require(row.get('parameter_degree')==7 and row.get('lambda_degree')==4,'exact polynomial degrees')
        require(row.get('negative_count')==0 and row.get('strict_for_positive_sizes_and_strict_ratio') is True,'strict nonnegative coefficients')
        require(len(row.get('positive_scale',[]))==2 and all(type(v) is int and v>0 for v in row['positive_scale']),'positive normalization factors')
        for name in ('interior_zero_faces','lower_endpoint_zero_faces'):
            require(all(face.get('excluded_by_strict_size_or_ratio') for face in row.get(name,[])),'excluded zero faces')


def validate(cert,expected,s,triangle):
    structural(cert,s,triangle)
    require(cert==expected,'independent polynomial reconstruction, every coefficient, normalization and zero face')


def mutations(cert,expected,s,triangle):
    cases=[]
    def altered(name,change):
        item=deepcopy(cert);change(item);cases.append((name,item))
    altered('version',lambda c:c.__setitem__('version',2))
    altered('population sign',lambda c:c.__setitem__('s',-s))
    altered('triangle',lambda c:c.__setitem__('triangle','high' if triangle=='low' else 'low'))
    altered('line event',lambda c:c.__setitem__('event','p10'))
    altered('missing active cell',lambda c:c['soft_cells'].pop())
    altered('physical normalization',lambda c:c['normalization'].__setitem__('Mhat','9pqM'))
    altered('wrong physical gap',lambda c:c['normalization'].__setitem__('polynomial','NU-NX'))
    altered('lambda lower bound',lambda c:c.__setitem__('lambda_interval',['1/2','1']))
    altered('domain fingerprint',lambda c:c.__setitem__('domain_digest','0'*64))
    altered('removed positive factor',lambda c:c.__setitem__('removed_positive_size_factors',c['removed_positive_size_factors']+1))
    altered('missing simplex',lambda c:c['charts'].pop())
    altered('duplicate simplex',lambda c:c['charts'].append(deepcopy(c['charts'][0])))
    altered('polynomial coefficient fingerprint',lambda c:c.__setitem__('polynomial_digest','0'*64))
    altered('Bernstein coefficient fingerprint',lambda c:c['charts'][0].__setitem__('coefficient_digest','0'*64))
    altered('positive scale',lambda c:c['charts'][0]['positive_scale'].__setitem__(0,c['charts'][0]['positive_scale'][0]+1))
    altered('basis degree',lambda c:c['charts'][0].__setitem__('lambda_degree',3))
    altered('unexcluded zero face',lambda c:c['charts'][0]['interior_zero_faces'].append({'vertices':[0,1,2,3,4],'excluded_by_strict_size_or_ratio':[]}))
    rejected=[]
    for name,item in cases:
        try: validate(item,expected,s,triangle)
        except ValueError: rejected.append(name)
        else: raise AssertionError('mutation accepted: '+name)
    return rejected


def check(s,triangle,certificate=None):
    start=time.monotonic()
    path=certificate or Path(__file__).with_name('certificate_s'+str(s)+'_'+triangle+'.json')
    cert=json.loads(path.read_text());structural(cert,s,triangle)
    model=inverse_reduction(cleared('1000','A>B',triangle,6,s))
    expected=make_certificate(model,s,triangle);validate(cert,expected,s,triangle)
    rejected=mutations(cert,expected,s,triangle)
    return {'status':'PASS','s':s,'triangle':triangle,'charts':len(cert['charts']),
            'basis_count':cert['total_basis_count'],'positive_count':cert['positive_count'],'zero_count':cert['zero_count'],
            'model':'independent frozen39 outer products; producer uses frozen40 pair differences',
            'identities':'all affine substitutions and Bernstein inverses, all coefficients and positive factors, exhaustive31 simplex faces and lambda lower endpoint',
            'mutations_rejected':len(rejected),'mutation_names':rejected,'elapsed_seconds':time.monotonic()-start}


def main():
    signal.alarm(530);parser=argparse.ArgumentParser()
    parser.add_argument('--s',type=int,choices=(-1,1));parser.add_argument('--triangle',choices=('low','high'))
    parser.add_argument('--all',action='store_true');parser.add_argument('--certificate',type=Path);parser.add_argument('--report',type=Path)
    args=parser.parse_args();started=time.monotonic()
    if args.all:
        require(args.s is None and args.triangle is None and args.certificate is None,'all domains selector')
        cases=[(s,t) for s in (-1,1) for t in ('low','high')]
    else:
        require(args.s is not None and args.triangle is not None,'select one domain or --all')
        cases=[(args.s,args.triangle)]
    rows=[check(s,t,args.certificate) for s,t in cases]
    result={'status':'PASS','domains':rows,'charts':sum(r['charts'] for r in rows),
            'basis_count':sum(r['basis_count'] for r in rows),'mutations_rejected':sum(r['mutations_rejected'] for r in rows),
            'elapsed_seconds':time.monotonic()-started}
    out=args.report or Path(__file__).with_name('verification_all.json' if args.all else 'verification_s'+str(args.s)+'_'+args.triangle+'.json')
    out.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print(json.dumps(result,sort_keys=True))


if __name__=='__main__': main()

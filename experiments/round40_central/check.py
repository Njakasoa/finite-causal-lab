"""Independent model regeneration of one round40 line sign certificate.

Imports the frozen round39 outer-product model, never line_symbolic.py.
Every Bernstein table is reconstructed and inverted. Mutations reuse
that complete reconstruction, rather than restarting the algebra.
"""
from copy import deepcopy
from pathlib import Path
import argparse,json,signal,sys,time
from certificate_tools import ROOT,make_certificate,get_domain
from symbolic_reduction import cleared,inverse_reduction


def require(condition,message):
    if not condition:raise ValueError(message)


def structural(cert,s,triangle):
    require(cert.get('version')==1,'certificate version')
    require(cert.get('s')==s and cert.get('triangle')==triangle,'domain selection')
    require(cert.get('ordering')=='A>B' and cert.get('event')=='p10','line support selection')
    require(cert.get('status')=='BUILT_STRICT_CERTIFICATE_PENDING_INDEPENDENT_CHECK','producer sign status')
    require(cert.get('critical_lambda_interval')==['1/3','1/2'] and cert.get('gap_lambda_interval')==['1/2','1'],'stationary interval partition')
    domain=get_domain(s,triangle);rows=cert.get('charts',[])
    require(len(rows)==len(domain['simplices']),'all domain charts')
    for i,row in enumerate(rows):
        require(row.get('simplex')==i and row.get('vertex_indices')==domain['simplices'][i],'simplex coverage inventory')
        for key in ('critical','gap'):
            chart=row.get(key,{})
            require(chart.get('negative_count')==0 and chart.get('strict_for_positive_sizes_and_strict_ratio') is True,'nonnegative and strict sign declaration')
            require(len(chart.get('positive_scale',[]))==2 and all(isinstance(v,int) and v>0 for v in chart['positive_scale']),'positive normalization')
            for name in ('interior_zero_faces','lower_endpoint_zero_faces'):
                require(all(face.get('excluded_by_strict_size_or_ratio') for face in chart.get(name,[])),'zero face excluded by strict size or ratio')


def validate(cert,expected,s,triangle):
    structural(cert,s,triangle)
    require(cert==expected,'independent polynomial coefficients, normalizations, faces and identities')


def mutations(cert,expected,s,triangle):
    cases=[]
    def altered(name,change):
        item=deepcopy(cert);change(item);cases.append((name,item))
    altered('version',lambda c:c.__setitem__('version',2))
    altered('sign domain',lambda c:c.__setitem__('s',-s))
    altered('triangle domain',lambda c:c.__setitem__('triangle','high' if triangle=='low' else 'low'))
    altered('lambda interval',lambda c:c.__setitem__('gap_lambda_interval',['1/3','1']))
    altered('domain fingerprint',lambda c:c.__setitem__('domain_digest','0'*64))
    altered('positive factor removal',lambda c:c['removed_positive_size_factors'].__setitem__('critical',c['removed_positive_size_factors']['critical']+1))
    altered('missing simplex',lambda c:c['charts'].pop())
    altered('duplicated simplex',lambda c:c['charts'].append(deepcopy(c['charts'][0])))
    altered('coefficient fingerprint',lambda c:c['charts'][0]['critical'].__setitem__('coefficient_digest','0'*64))
    altered('positive normalization',lambda c:c['charts'][0]['gap']['positive_scale'].__setitem__(0,c['charts'][0]['gap']['positive_scale'][0]+1))
    altered('polynomial degree',lambda c:c['charts'][0]['critical'].__setitem__('lambda_degree',c['charts'][0]['critical']['lambda_degree']+1))
    altered('unexcluded zero face',lambda c:c['charts'][0]['gap']['interior_zero_faces'].append({'vertices':[0,1,2,3,4],'excluded_by_strict_size_or_ratio':[]}))
    rejected=[]
    for name,item in cases:
        try:validate(item,expected,s,triangle)
        except ValueError:rejected.append(name)
        else:raise AssertionError('mutation accepted: '+name)
    return rejected


def main():
    signal.alarm(570);p=argparse.ArgumentParser();p.add_argument('--s',type=int,choices=[-1,1],required=True);p.add_argument('--triangle',choices=['low','high'],required=True);p.add_argument('--certificate',type=Path);p.add_argument('--report',type=Path);args=p.parse_args();start=time.monotonic()
    path=args.certificate or Path(__file__).with_name('certificate_s'+str(args.s)+'_'+args.triangle+'.json')
    cert=json.loads(path.read_text());structural(cert,args.s,args.triangle)
    domain=get_domain(args.s,args.triangle)
    doc=inverse_reduction(cleared('1000','A>B',args.triangle,domain['phase'],args.s))
    expected=make_certificate(doc,args.s,args.triangle);validate(cert,expected,args.s,args.triangle)
    rejected=mutations(cert,expected,args.s,args.triangle)
    report={'status':'PASS','s':args.s,'triangle':args.triangle,'charts':len(cert['charts']),'basis_count':cert['total_basis_count'],
            'model':'independent frozen round39 outer products; builder uses pair differences40',
            'identities':'complete Bernstein inverse on critical and gap for every simplex, exact positive denominator factors, exhaustive zero-face restrictions',
            'mutations_rejected':len(rejected),'mutation_names':rejected,'elapsed_seconds':time.monotonic()-start}
    out=args.report or Path(__file__).with_name('verification_s'+str(args.s)+'_'+args.triangle+'.json')
    out.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n');print(json.dumps(report,sort_keys=True))

if __name__=='__main__':main()

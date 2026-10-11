"""Build compact exact Bernstein witnesses for one entire pi=lambda domain.

The witness is kappa plus a digest of all exact coefficients, not a sampled
value. Verification regenerates every coefficient and every identity.
"""
from pathlib import Path
from hashlib import sha256
from time import monotonic
import argparse,gzip,json,signal
from piA_bernstein_attempt import prepare,chart_certificate


def coefficient_digest(coefficients):
    digest=sha256()
    for key,value in sorted(coefficients.items()):digest.update((','.join(map(str,key))+':'+str(value)+'\n').encode())
    return digest.hexdigest()


def stable_summary(summary):
    return {k:v for k,v in summary.items() if k not in ['elapsed_seconds','substitution_seconds','preparation_seconds','total_seconds','negative_examples']}


def main():
    signal.alarm(570);parser=argparse.ArgumentParser();parser.add_argument('--s',type=int,choices=[-1,1],required=True);parser.add_argument('--triangle',choices=['low','high'],required=True);parser.add_argument('--output',type=Path);args=parser.parse_args();start=monotonic();prepared=prepare(args.s,args.triangle)
    path=args.output or Path(__file__).with_name('piA_domain_s'+str(args.s)+'_'+args.triangle+'.json')
    doc={'schema':'finite-causal-lab/two-pair-piA-domain/v1','status':'INCOMPLETE','motif':'1000','s':args.s,'triangle':args.triangle,
         'coordinates':['alpha','rho','p=1/l','q=1/r'],'polynomial':'[Pcrit+kappa D d0(NU-NX)]/(p+q)',
         'domain':prepared['domain'],'removed_positive_factor_p_plus_q':prepared['removed_factor'],'charts':[]}
    timings=[]
    for index in range(len(prepared['domain']['simplices'])):
        summary,coefficients=chart_certificate(prepared,index,combine=True);row=stable_summary(summary);row['coefficient_sha256']=coefficient_digest(coefficients);doc['charts'].append(row);timings.append({'simplex':index,'elapsed_seconds':summary['elapsed_seconds'],'substitution_seconds':summary['substitution_seconds']})
        good=not summary['negative_count'] and summary['strict_all_finite_vertices']
        doc['status']='BUILDING_EXACT_SIGN_WITNESS' if good else 'NO_SIGN_CERTIFICATE'
        path.write_text(json.dumps(doc,default=str,indent=2,sort_keys=True)+'\n')
        print(json.dumps({'s':args.s,'triangle':args.triangle,'simplex':index,'negative_count':summary['negative_count'],'strict':summary['strict_all_finite_vertices'],'kappa':str(summary['multiplier_kappa']),'seconds':round(summary['elapsed_seconds'],3)}),flush=True)
        if not good:
            failure=path.with_name(path.stem+'_failure_chart'+str(index)+'.json.gz');raw=json.dumps({'summary':summary,'coefficients':[(list(k),str(v)) for k,v in sorted(coefficients.items())]},default=str,separators=(',',':'),sort_keys=True).encode();failure.write_bytes(gzip.compress(raw,mtime=0));break
    else:doc['status']='EXACT_SIGN_WITNESS_PENDING_INDEPENDENT_CHECK'
    path.write_text(json.dumps(doc,default=str,indent=2,sort_keys=True)+'\n');path.with_name(path.stem+'_timing.json').write_text(json.dumps({'preparation_seconds':prepared['preparation_seconds'],'chart_timings':timings,'total_seconds':monotonic()-start},indent=2)+'\n')
    print(json.dumps({'status':doc['status'],'chart_count':len(doc['charts']),'total_seconds':monotonic()-start}),flush=True)


if __name__=='__main__':main()

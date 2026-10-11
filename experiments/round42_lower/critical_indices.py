"""Exhaustive lambda-index audit of every critical Bernstein coefficient."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import argparse, json, signal, sys, time

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from certificate_tools import strip_positive_size,digest,polynomial_digest,zero_faces
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein


def main():
    signal.alarm(530);parser=argparse.ArgumentParser()
    parser.add_argument('--event',choices=('zero','p00'));args=parser.parse_args()
    started=time.monotonic();records=[]
    domains=json.loads((ROOT/'experiments/round41/lower_domains.json').read_text())['domains']
    output=Path(__file__).with_name('critical_indices_'+str(args.event)+'.json')
    for domain in domains:
        if args.event is not None and domain['event']!=args.event:continue
        model=full_model(domain['s'],'low','A<B',domain['event'])
        poly,removed=strip_positive_size(model['critical'])
        n=max(sum(k[:4]) for k in poly);m=max(k[4] for k in poly);assert m==6
        charts=[]
        for i,indices in enumerate(domain['simplices']):
            vertices=[tuple(map(F,domain['vertices'][j])) for j in indices]
            power,a=affine_integer(poly,vertices,n);bern,b=integer_to_bernstein(power,n,m)
            assert integer_from_bernstein(bern,n,m)==power
            negatives=[(k,v) for k,v in sorted(bern.items()) if v<0]
            counts={str(j):sum(k[4]==j for k,v in negatives) for j in range(m+1)}
            prefix={k:v for k,v in bern.items() if k[4]<m}
            prefix_nonnegative=all(v>=0 for v in prefix.values())
            faces=zero_faces(prefix,n,vertices,True) if prefix_nonnegative else []
            chart={'simplex':i,'vertex_indices':indices,'parameter_degree':n,'lambda_degree':m,
                   'basis_count':comb(n+4,4)*(m+1),'positive_scale':[a,b],
                   'power_digest':digest([(list(k),v) for k,v in sorted(power.items())]),
                   'coefficient_digest':digest([(list(k),v) for k,v in sorted(bern.items())]),
                   'negative_counts_by_lambda_index':counts,
                   'negative_coefficients':[(list(k),v) for k,v in negatives],
                   'prefix_nonnegative':prefix_nonnegative,'lambda_zero_faces':faces,
                   'lambda_zero_strict_for_positive_sizes_and_ratio':prefix_nonnegative and all(f['excluded_by_strict_size_or_ratio'] for f in faces)}
            charts.append(chart)
        record={'s':domain['s'],'event':domain['event'],'domain_digest':digest(domain),
                'polynomial_digest':polynomial_digest(poly),'removed_positive_size_factors':removed,
                'charts':charts,'negative_counts_by_lambda_index':{str(j):sum(c['negative_counts_by_lambda_index'][str(j)] for c in charts) for j in range(m+1)}}
        records.append(record)
        result={'scope':'complete exact lambda-index audit, no endpoint sign assumed',
                'records':records,'elapsed_seconds':time.monotonic()-started}
        output.write_text(json.dumps(result,default=str,sort_keys=True,indent=2)+'\n')
        print(json.dumps({k:v for k,v in record.items() if k!='charts'},sort_keys=True),flush=True)


if __name__=='__main__':main()

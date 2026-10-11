"""Uniform-domain test of Claude41 conjecture C, no finite kernel scan."""
from pathlib import Path
from fractions import Fraction as F
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model,plus,scaled
from certificate_tools import chart_certificate,strip_positive_size,digest

def main():
    signal.alarm(550);start=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument('--event',choices=('zero','p00'),required=True)
    args=parser.parse_args()
    domains=json.loads((ROOT/'experiments/round41/lower_domains.json').read_text())['domains']
    rows=[]
    for domain in domains:
        if domain['event']!=args.event:continue
        model=full_model(domain['s'],'low','A<B',args.event)
        for name in ('minus_cube_mass1',):
            poly,removed=strip_positive_size(scaled(model['hard_mass_nums'][1],-1));charts=[]
            for i,indices in enumerate(domain['simplices']):
                vertices=[tuple(map(F,domain['vertices'][j])) for j in indices]
                row=chart_certificate(poly,vertices,F(0),F(1),True)
                row.update(simplex=i,vertex_indices=indices);charts.append(row)
            record=dict(s=domain['s'],event=args.event,polynomial=name,
                        removed_positive_size_factors=removed,domain_digest=digest(domain),charts=charts)
            rows.append(record)
            print(domain['s'],name,len(charts),sum(c['negative_count']==0 for c in charts),sum(c['strict_for_positive_sizes_and_strict_ratio'] for c in charts),flush=True)
    result=dict(scope='Sufficient sign representation attempt on necessary closed domains, not CP feasibility',
                lambda_interval=['0','1'],records=rows,elapsed_seconds=time.monotonic()-start)
    Path(__file__).with_name('lower_theta_bound_'+args.event+'.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()

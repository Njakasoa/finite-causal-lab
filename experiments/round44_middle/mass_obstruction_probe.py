"""Two mass constraints selected by the exact projected center diagnostics."""
from fractions import Fraction as F
from pathlib import Path
import json, signal, sys, time

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import scaled
from certificate_tools import strip_positive_size, digest, polynomial_digest
from inspect_low_degree import chart


def main():
    signal.alarm(520);started=time.monotonic()
    domains=[d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains']
             if d.get('event')=='p10' and d.get('ordering')=='A<B']
    rows=[]
    for domain in domains:
        model=full_model(domain['s'],domain['triangle'],'A<B','p10')
        for index in (2,5):
            poly,removed=strip_positive_size(scaled(model['hard_mass_nums'][index],-1))
            charts=[]
            for i,ids in enumerate(domain['simplices']):
                vertices=[tuple(map(F,domain['vertices'][j])) for j in ids]
                charts.append({'simplex':i,'vertex_indices':ids,**chart(poly,vertices)})
            row={'s':domain['s'],'triangle':domain['triangle'],'mass_index':index,
                 'orientation':'negative of reconstructed mass numerator',
                 'domain_digest':digest(domain),'polynomial_digest':polynomial_digest(poly),
                 'removed_positive_size_factors':removed,
                 'parameter_degree':max(sum(k[:4]) for k in poly),
                 'lambda_degree':max(k[4] for k in poly),
                 'nonnegative_charts':sum(not any(r['negative_counts_by_index']) for r in charts),
                 'strict_interior_charts':sum(r['strict_interior'] for r in charts),
                 'negative_counts_by_index':[sum(r['negative_counts_by_index'][j] for r in charts)
                                             for j in range(max(k[4] for k in poly)+1)],
                 'basis_count':sum(r['basis_count'] for r in charts),'charts':charts}
            rows.append(row)
            print(json.dumps({k:v for k,v in row.items() if k!='charts'},sort_keys=True),flush=True)
    result={'scope':'two exact mass sign representation attempts; a failed representation is not a physical counterexample',
            'lambda_interval':['0','1'],'records':rows,'elapsed_seconds':time.monotonic()-started}
    (HERE/'mass_obstruction_probe.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')


if __name__=='__main__':main()

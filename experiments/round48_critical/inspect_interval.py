"""One full necessary interval on simplex0, before choosing a corrector."""
from fractions import Fraction as F
from pathlib import Path
import argparse
import json
import signal
import sys
import time
from critical_model import model, ROOT
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round46'))
from reverse_low_plus import restrict_nu
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from certificate_tools import chart_certificate, strip_positive_size, polynomial_digest, digest
from polynomial_exact import plus, times, scaled, variable, evaluate

def main():
    signal.alarm(530)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'interval_probe.json')
    args = parser.parse_args()
    start = time.monotonic()
    data = model()
    domain = next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains']
                  if d['s']==1 and d['triangle']=='high' and d['ordering']=='A<B' and d['event']=='p10')
    ids = domain['simplices'][0]
    vertices = [tuple(map(F, domain['vertices'][i])) for i in ids]
    rows=[]
    for name in ['NZ','critical','H']:
        changed, degree = restrict_nu(data[name])
        poly, factors = strip_positive_size(changed)
        chart=chart_certificate(poly, vertices, F(0),F(1),False)
        rows.append(dict(form=name, denominator_power=degree, removed_total_factors=factors,
                         raw_size_order=min(k[2]+k[3] for k in data[name]),
                         source_digest=polynomial_digest(data[name]), **chart))
        print(json.dumps({k:v for k,v in rows[-1].items() if k not in ['negative_examples','positive_scale']},sort_keys=True),flush=True)
    report=dict(status='ONE_CHART_INTERVAL_DIAGNOSTIC',simplex=0,vertex_indices=ids,
                domain_digest=digest(domain),nu_map='(p+q+3q t)/(p+4q)',records=rows,
                scope='Exact diagnostic on one chart; mixed Bernstein coefficients imply neither polynomial sign change nor physical admissibility.',
                elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
if __name__=='__main__':main()

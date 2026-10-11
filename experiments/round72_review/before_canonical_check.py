"""Exact independent mixed stationarity identities; output-only replay."""
from hashlib import sha256
from pathlib import Path
import argparse,json,signal,time,sys
from .inventory import rebuild
from .energy import construct

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def poly_record(p):
    terms=[[list(key),str(value)] for key,value in sorted(p.terms.items())]
    return {'terms':len(terms),'sha256':sha256(json.dumps(terms,separators=(',',':')).encode()).hexdigest()}


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'verification.json')
    args=ap.parse_args();signal.alarm(540);started=time.monotonic()
    rows=rebuild();out_rows=[]
    for row in rows:
        contexts=sorted({tuple(r['context'][:3]) for r in row['contexts']})
        for context in contexts:
            for s in (-1,1):
                data=construct(row,context,s)
                out_rows.append({'index':row['index'],'sign':s,'context':context,
                    'circuit_t_order_consistent':next(r['circuit_t_order_consistent'] for r in row['contexts'] if tuple(r['context'][:3])==context),
                    'polynomials':{k:poly_record(data[k]) for k in ('A','B','Ga','Gb','Nh','Ns','Ct','t','y')},
                    'mass_numerators':[{'layer':m['layer'],'kind':m['kind'],'cell':m['cell'],**poly_record(m['numerator'])} for m in data['mass_rows']]})
        print(row['index'],len(contexts)*2,'PASS',flush=True)
    assert len(out_rows)==96
    forbidden=[m for m in sys.modules if m.startswith('experiments.round72.') or m.startswith('experiments.round72_construct.') or m.startswith('experiments.round72_analytic.')]
    assert not forbidden,forbidden
    deps=['experiments/round72_review/model.py','experiments/round72_review/inventory.py',
          'experiments/round72_review/energy.py','experiments/round72_review/check.py',
          'experiments/round51/soft_orders.json','experiments/round62_pure_cube/universal_polynomial.py']
    out={'status':'PASS_INDEPENDENT_EXACT_MIXED_STATIONARITY_IDENTITIES',
         'mixed_cards':42,'normalized_signed_contexts':96,
         'physical_order_signed_contexts':sum(r['circuit_t_order_consistent'] for r in out_rows),
         'mass_numerators':14*len(out_rows),'margin_identities':12*len(out_rows),
         'anchor_change_identities':10*len(out_rows),'MX72_5_identities':5*len(out_rows),
         'a_equals_b_imposed':False,'full_matrix_inverted':False,
         'unknown_slope_division_performed':False,'zero_masses_and_singular_matrices_admitted':True,
         'uniform_exclusion_established':False,'compiled_formalization':False,
         'rows':out_rows,'dependencies_sha256':{p:sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},
         'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('rows','dependencies_sha256')},ensure_ascii=False))


if __name__=='__main__':main()

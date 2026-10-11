"""Motivated gap-zero route: exact identities and uniform sign attempts."""
from pathlib import Path
from fractions import Fraction as F
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import plus,times,scaled,diff
from certificate_tools import chart_certificate,strip_positive_size

def main():
    signal.alarm(550);start=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument('--event',choices=('zero','p00'),required=True);args=parser.parse_args()
    domains=json.loads((ROOT/'experiments/round41/lower_domains.json').read_text())['domains'];rows=[]
    for dom in domains:
        if dom['event']!=args.event:continue
        d=full_model(dom['s'],'low','A<B',args.event);K=d['K'];ds=plus(*d['d']);S=plus(K[0][0],scaled(K[0][1],2),K[1][1]);G=plus(d['NU'],scaled(d['NX'],-1));DS=times(d['D'],S)
        L=plus(scaled(times(diff(ds),S),2),scaled(times(ds,diff(S)),-1))
        assert times(d['N'],S)==plus(times(d['D'],ds,ds),times(G,G))
        assert times(d['critical'],S,S)==plus(times(d['D'],d['D'],ds,L),scaled(times(G,diff(G),DS),2),scaled(times(G,G,diff(DS)),-1))
        for name,poly in [('boundary_derivative',L),('d_sum',ds),('S',S)]:
            poly,removed=strip_positive_size(poly);charts=[]
            for i,ids in enumerate(dom['simplices']):
                vertices=[tuple(map(F,dom['vertices'][j])) for j in ids]
                row=chart_certificate(poly,vertices,F(1,2),F(1),True);row.update(simplex=i,vertex_indices=ids);charts.append(row)
            rows.append(dict(s=dom['s'],event=args.event,polynomial=name,removed_positive_size_factors=removed,charts=charts))
            print(dom['s'],name,len(charts),sum(c['negative_count']==0 for c in charts),sum(c['strict_for_positive_sizes_and_strict_ratio'] for c in charts),flush=True)
    result=dict(scope='Four generic identities; sign attempts on [1/2,1), no endpoint or physical obstruction inferred from failed coefficients',generic_identities=4,lambda_interval=['1/2','1'],records=rows,elapsed_seconds=time.monotonic()-start)
    Path(__file__).with_name('lower_boundary_energy_'+args.event+'.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()

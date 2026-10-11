"""Independent exact obstruction to Claude45's proposed F(1)>=0 region."""
from pathlib import Path
from fractions import Fraction as F
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(ROOT/'experiments/round45_planar'),str(ROOT/'experiments/round40_central')]
from check_high_minus import direct_coefficients,independent_faces
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein

def main():
    signal.alarm(60);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=Path(__file__).with_name('claude_endpoint_verification.json'));args=parser.parse_args()
    # -3pq F(1) = 10q+7p-12alpha q-12rho p, using a=alpha/p,b=rho/q.
    poly={(0,0,0,1,0):F(10),(0,0,1,0,0):F(7),(1,0,0,1,0):F(-12),(0,1,1,0,0):F(-12)}
    domains=[d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['event']=='p10' and d['ordering']=='A<B'];charts=[];positive=0
    for d in domains:
        for i,ids in enumerate(d['simplices']):
            vs=[tuple(map(F,d['vertices'][j])) for j in ids];power,a=affine_integer(poly,vs,2);direct=direct_coefficients(power,2,0);coef,b=integer_to_bernstein(power,2,0)
            assert direct=={k:F(v,b) for k,v in coef.items()} and integer_from_bernstein(coef,2,0)==power
            assert all(v>0 for v in direct.values())
            faces=independent_faces(direct,2,vs);assert all(f['excluded_by_strict_size_or_ratio'] for f in faces)
            positive+=len(direct);charts.append(dict(s=d['s'],triangle=d['triangle'],simplex=i,positive_count=len(direct),null_faces=faces))
    assert len(charts)==56
    result=dict(status='PASS',scope='F(1)<0 on all four necessary domains; proposed simultaneous Fstar(0)>=0,F(1)>=0 exclusion region is empty there. No additional support exclusion.',coefficients=840,positive_coefficients=positive,charts=charts,elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='charts'},sort_keys=True))
if __name__=='__main__':main()

"""Low-minus mass-square certificate from pair differences40, independently checked later."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,sys,time
from critical_model import model,ROOT
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from certificate_tools import chart_certificate,strip_positive_size,polynomial_digest,digest
from polynomial_exact import plus,times,scaled
TARGET=[0,1,2,3,4,9,10,11,12,13,14,15,16]


def main():
 signal.alarm(530);parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'certificate.json');args=parser.parse_args();start=time.monotonic()
 data=model();domain=next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['s']==-1 and d['triangle']=='low' and d['event']=='p10' and d['ordering']=='A<B')
 combined=plus(data['critical'],scaled(times(data['NX'],data['H']),F(13,8)))
 poly,removed=strip_positive_size(combined);assert removed==1
 assert (max(sum(k[:4]) for k in poly),max(k[4] for k in poly))==(17,7)
 charts=[]
 for index in TARGET:
  ids=domain['simplices'][index];vertices=[tuple(map(F,domain['vertices'][i])) for i in ids]
  row=chart_certificate(poly,vertices,F(1,3),F(1),False)
  row.update(form='(Cnu+13NXH/8)/T',source_digest=polynomial_digest(poly),nu_interval=['1/3','1'])
  charts.append(dict(simplex=index,vertex_indices=ids,records=[row]))
  print(json.dumps(dict(simplex=index,positive=row['positive_count'],negative=row['negative_count'],zero=row['zero_count'],strict=row['strict_for_positive_sizes_and_strict_ratio']),sort_keys=True),flush=True)
 success=all(c['records'][0]['strict_for_positive_sizes_and_strict_ratio'] for c in charts)
 result=dict(version=1,theorem='ML49',status='BUILT_PENDING_INDEPENDENT_CHECK' if success else 'SIGN_OR_STRICTNESS_FAILED',s=-1,triangle='low',event='p10',ordering='A<B',simplex_indices=TARGET,domain_digest=digest(domain),critical_sign=1,critical_identity='Cnu=2(NZ Ry-NX Ru)',removed_positive_factor='p+q',mass_square_identity='NX H=-tau NX^2 m11',multiplier='13 NX/8',raw_critical_digest=polynomial_digest(data['critical']),raw_H_digest=polynomial_digest(data['H']),raw_NX_digest=polynomial_digest(data['NX']),charts=charts,basis_count=sum(c['records'][0]['basis_count'] for c in charts),scope='Low-minus target simplexes only. Cnu=0 and NX H=-tau NX^2 m11<=0 follow from full stationarity without division, including D=0 and NX=0. The positive certificate contradicts both simultaneously. MS46 covers the other17simplexes; no NZ sign is required.')
 args.output.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
 print(json.dumps(dict(status=result['status'],basis_count=result['basis_count'],certificate_digest=digest(result),elapsed_seconds=time.monotonic()-start),sort_keys=True))
if __name__=='__main__':main()

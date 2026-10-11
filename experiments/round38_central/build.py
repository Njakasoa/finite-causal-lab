"""Build the exact universal CH obstruction certificate; standard library only."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from math import comb
from time import monotonic
import argparse,gzip,json,signal
import model
import polynomial_attempt as p
import st_polynomial_attempt as st


def header():
 return {'schema':'finite-causal-lab/central-hard-universal/v1','minimum_size':15,'integer_small_maximum':27,'signs':[-1,1],'orientations':['(l,r)=n(1+T,1)','(l,r)=n(1,1+T)'],'vertices':['(f0,d0)','(2d0,d0)','(2/3,1/3)','(7/9,5/9)','(1/9,2/9)','(f0,2f0)'],'fan':[[0,1,2],[0,2,3],[0,3,4],[0,4,5]],'cutoff_K':{'-1':4,'1':5},'lambda_map':'(l+r+3l Z)/(4l+r)','obstruction':'lambda C - 2 B (1-lambda)^2 Q','Q':'2 [2lambda+c(1-lambda)/(3l)] B - A','normalization':{'H':'18(1+T)n','N':'9(L+R)L^2R^2','k':'H^2/n','polynomial_factor':'3L N k^2 (4L+R)^8','size_shift':'n=15+Nsize'},'basis':{'size':'ordinary powers of Nsize','ratio':'Bernstein in T','simplex':'total degree 4 Bernstein in u,v','contrast':'degree 8 Bernstein in Z'}}


def finite_rows():
 rows=[];population_cases=0
 for l in range(1,28):
  for r in range(1,28):
   if min(l,r)>=15 or 2*l<=r or 2*r<=l:continue
   for s in [-1,1]:
    for a in range(1,l):
     for b in range(1,r):
      if min(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)<=0:continue
      population_cases+=1;doc=model.restrict(l,r,a,b,s)
      if not model.support_possible(doc):continue
      C=doc['C'];bern=[sum(C[j]*F(comb(i,j),comb(4,j)) for j in range(min(i,len(C)-1)+1)) for i in range(5)]
      row={'parameters':[l,r,a,b,s],'C':list(map(str,C)),'bernstein':list(map(str,bern))}
      if min(bern)>0:row['method']='positive_Bernstein4'
      else:
       seq=model.sturm(C);v0=model.changes(seq,F(0));v1=model.changes(seq,F(1));assert C[0]>0 and model.evaluate(C,F(1))>0 and v0==v1
       row.update(method='Sturm_no_root',variations=[v0,v1])
      rows.append(row)
 return rows,population_cases


def main():
 signal.alarm(570);parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=Path(__file__).with_name('certificate.json.gz'));parser.add_argument('--summary',type=Path,default=Path(__file__).with_name('build_summary.json'));args=parser.parse_args();start=monotonic();charts=[]
 for s in [-1,1]:
  for orientation in [0,1]:
   for triangle in range(4):
    poly,clearing=st.build(s,orientation,triangle,mode='squared');degrees,coeffs,count=p.convert(p.shift(poly,15),8,4)
    assert clearing==8 and all(v>=0 for v in coeffs.values())
    positives=[(list(k),str(v)) for k,v in sorted(coeffs.items()) if v]
    n0=[coeffs.get((0,t,u,v,z),F(0)) for t in range(degrees[1]+1) for u in range(5) for v in range(5-u) for z in range(9)]
    strict=[z for z in range(9) if all(coeffs.get((0,t,u,v,z),F(0))>0 for t in range(degrees[1]+1) for u in range(5) for v in range(5-u))]
    assert 0 in strict and any(0<z<8 for z in strict)
    charts.append({'s':s,'orientation':orientation,'triangle':triangle,'degrees':list(degrees),'lambda_clearing_power':clearing,'coefficient_count':count,'zero_count':count-len(positives),'strict_lambda_indices':strict,'coefficients':positives})
    print('chart',s,orientation,triangle,'positive',len(positives),'zero',count-len(positives),'strict',strict,flush=True)
 small,population_cases=finite_rows();doc={'header':header(),'charts':charts,'small_population_cases':population_cases,'small_profiles':small}
 raw=json.dumps(doc,sort_keys=True,separators=(',',':')).encode();packed=gzip.compress(raw,compresslevel=9,mtime=0);args.output.write_bytes(packed)
 summary={'status':'BUILT_EXACT_CERTIFICATE_PENDING_INDEPENDENT_VERIFICATION','chart_count':len(charts),'coefficient_count':sum(x['coefficient_count'] for x in charts),'zero_count':sum(x['zero_count'] for x in charts),'small_population_cases':population_cases,'small_feasible_profiles':len(small),'small_methods':{m:sum(x['method']==m for x in small) for m in ['positive_Bernstein4','Sturm_no_root']},'certificate_sha256':sha256(packed).hexdigest(),'compressed_bytes':len(packed),'raw_bytes':len(raw),'elapsed_seconds':monotonic()-start}
 args.summary.write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n');print(json.dumps(summary,indent=2),flush=True)

if __name__=='__main__':main()

"""Bounded rational pilot over all remaining contexts; no uniform conclusion."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,time
from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
from experiments.round64_double.strict_probe import faces
from experiments.round66_line.domain import domain
from experiments.round67_co.full_mass_probe import discover
from .model import CONTEXTS,reconstruct
from .transform import clear,interval
HERE=Path(__file__).resolve().parent

from .inequalities import sources

def main():
 signal.alarm(540);started=time.monotonic();ap=argparse.ArgumentParser();ap.add_argument('--indices',type=int,nargs='+',choices=(54,55,114,115),required=True);ap.add_argument('--max-cells',type=int,default=1);ap.add_argument('--exact-co',action='store_true');ap.add_argument('--a-low-co',action='store_true');ap.add_argument('--family',choices=('all','above10','exclude_above10'),default='all');ap.add_argument('--output',type=Path);args=ap.parse_args()
 path=args.output or HERE/('pilot_'+'_'.join(map(str,args.indices))+'.json');assert not path.exists(),'Preserve previous diagnostics; choose a new output path.';cases=[]
 for index in args.indices:
  for eh,lh,order in CONTEXTS[index]:
   above10=(eh,lh,order)==(1,0,1)
   if args.family=='above10'and not above10:continue
   if args.family=='exclude_above10'and above10:continue
   for sign in(-1,1):
    data=domain(index,sign,eh,lh,order);names,raw=sources(index,sign,eh,lh,order,args.exact_co,args.a_low_co)
    polys=[clear(P,index,eh,lh,order).terms for P in raw]
    degree=max(sum(k[:4])for P in polys for k in P);adegree=max(k[4]for P in polys for k in P)
    denominator,numerator,low,up=interval(index,eh,lh,order);rows=[]
    case={'index':index,'sign':sign,'eh':eh,'lh':lh,'order':order,'domain':data,
          'profile_degree':degree,'a_degree':adegree,'v_degree':1,'t_interval':[low,up],
          'nonnegative_polynomials':names,'total_cells':len(data['simplices']),'tested_cells':0,'rows':rows}
    cases.append(case)
    for number,simplex in enumerate(data['simplices'][:args.max_cells]):
     vv=[data['vertices'][i]for i in simplex];vv+=[vv[0]]*(5-len(vv));values=[]
     for P in polys:
      transformed,scale=affine_integer(P,vv,degree);co,extra=bernstein(transformed,degree,(adegree,1));values.append({k:F(value,scale*extra)for k,value in co.items()})
     attempts=[]
     for orientation in(1,-1):
      result,combined=discover(values,orientation)
      if result['feasible']:
       zz=[];bb=[]
       for endpoint in(0,1):
        zero,bad=faces({k:v for k,v in combined.items()if k[5]==endpoint},vv,degree);zz.append(zero);bb.append(bad)
       result.update(zero_faces=zz,bad_faces=bb);result['strict_continuous_anchors']=not any(bb)
      attempts.append(result)
      if result.get('strict_continuous_anchors'):break
     rows.append({'number':number,'simplex':simplex,'attempts':attempts})
     case['tested_cells']=len(rows)
     out={'status':'EXACT_PILOT_DIAGNOSTIC_ONLY','max_cells_per_context':args.max_cells,
          'exact_soft_conditional_means':args.exact_co,'a_low_conditional_mean':args.a_low_co,'family':args.family,
          'strict_anchors_stronger_than_physical_open_order_domain':True,'cases':cases,'elapsed_seconds':time.monotonic()-started}
     path.write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(index,sign,eh,lh,order,'tested',len(rows),'of',len(data['simplices']),'strict',sum(any(a.get('strict_continuous_anchors')for a in r['attempts'])for r in rows),flush=True)
if __name__=='__main__':main()

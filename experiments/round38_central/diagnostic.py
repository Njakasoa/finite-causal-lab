"""Bounded exact CH root diagnostic; not a universal exclusion proof."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
from time import monotonic
import argparse,json,signal
from model import restrict,support_possible,evaluate,isolate,candidate


def main():
    signal.alarm(570)
    parser=argparse.ArgumentParser();parser.add_argument('--maximum-size',type=int,default=14);parser.add_argument('--output',type=Path,default=Path(__file__).with_name('diagnostic.json'));args=parser.parse_args()
    started=monotonic();counts={'population_cases':0,'support_possible':0,'positive_bernstein':0,'roots':0,'near_feasible':0};cases=[];ambiguous=[]
    for l in range(3,args.maximum_size+1):
        for r in range(max(3,l//2+1),min(args.maximum_size,2*l-1)+1):
            for s in (-1,1):
                for a in range(1,l):
                    for b in range(1,r):
                        if min(l-a+s,a-s,r-b-s,b+s)<=0:continue
                        counts['population_cases']+=1
                        doc=restrict(l,r,a,b,s)
                        if not support_possible(doc):continue
                        counts['support_possible']+=1
                        C=doc['C'];degree=len(C)-1
                        bernstein=[sum(C[j]*F(comb(i,j),comb(degree,j)) for j in range(i+1)) for i in range(degree+1)]
                        if all(v>0 for v in bernstein) or all(v<0 for v in bernstein):counts['positive_bernstein']+=1;continue
                        roots=isolate(C)
                        if roots is None:ambiguous.append([l,r,a,b,s]);continue
                        for low,high in roots:
                            if not 0<high<1:continue
                            counts['roots']+=1
                            lam=(low+high)/2
                            if evaluate(doc['A'],lam)<=0 or evaluate(doc['B'],lam)<=0:continue
                            data=candidate(doc,lam)
                            minimum=min(data['masses'])
                            feasible=minimum>=0 and data['x']>0
                            counts['near_feasible']+=int(feasible)
                            cases.append({'parameters':[l,r,a,b,s],'fractions':list(map(str,doc['fractions'])),'means':list(map(str,doc['means'])),
                                          'critical':list(map(str,C)),'root_interval':[str(low),str(high)],'minimum_mass':str(minimum),'near_feasible':feasible,
                                          'parameters_masses':{key:str(data[key]) for key in ('x','theta','eta','kappa')},
                                          'negative_indices':[i for i,q in enumerate(data['masses']) if q<0]})
    result={'status':'DIAGNOSTIC','scope':'bounded integer populations; midpoint masses are not an algebraic proof or CP validation','maximum_size':args.maximum_size,'counts':counts,'identically_zero':ambiguous,'cases':cases,'elapsed_seconds':monotonic()-started}
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps({key:result[key] for key in ('status','counts','elapsed_seconds')},sort_keys=True))


if __name__=='__main__':main()

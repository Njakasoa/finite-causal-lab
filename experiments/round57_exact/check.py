"""Independent labeled exact verification of the two-layer IG optimum.
No discovery or constructor imports. Exhaustively enumerates all 9^4 labeled cells.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from pathlib import Path
import json,argparse,time,signal
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent

def verify(cert):
 profile=cert['profile'];assert profile==dict(m=9,T=4,r=5,q_residue=6,q_period=40,populations=[1,3,2,3,2,2,1,4])
 n=profile['populations'];potential=list(map(F,cert['potential']));delta=[F(-5,8),F(3,8),F(-7,10),F(3,10)]*2
 assert F(37,8)%1==F(5,8) and F(37,10)%1==F(7,10)
 assert F(280,8).denominator==F(280,10).denominator==1
 assert n[1]+n[3]==n[5]+n[7]==6 and 2*(n[3]+n[7])==14
 alpha=F(2120,7949);assert potential==[alpha*d for d in delta]
 duals={int(layer):list(map(F,values)) for layer,values in cert['duals'].items()}
 weights={(e['layer'],tuple(e['column'])):F(e['weight']) for e in cert['positive_orbits']}
 assert len(weights)==len(cert['positive_orbits'])==16 and min(weights.values())>0
 categories=[]
 for mode in range(4):
  pops=n[:4] if mode<2 else n[4:];categories.append([i for i,pop in enumerate(pops) for _ in range(pop)])
 cells=[];counts=Counter()
 for labels in product(range(9),repeat=4):
  cats=tuple(categories[t][label] for t,label in enumerate(labels));layer=sum(c>=2 for c in cats)
  if layer not in(2,3):continue
  c=[0]*8
  for t,cat in enumerate(cats):c[4*(t//2)+cat]+=1
  key=(layer,tuple(c));counts[key]+=1;cells.append((labels,cats,key))
 assert len(cells)==4400 and len(counts)==58 and set(weights)<=set(counts)
 margins={j:[[F(0)]*9 for _ in range(4)] for j in(2,3)};response=[[F(0)]*9 for _ in range(4)]
 parent=list(range(36))
 def find(a):
  while parent[a]!=a:parent[a]=parent[parent[a]];a=parent[a]
  return a
 def union(a,b):parent[find(a)]=find(b)
 covered=0;slack_by_orbit={}
 for labels,cats,key in cells:
  layer,c=key;values=[potential[4*(t//2)+cat] for t,cat in enumerate(cats)];total=sum(values)
  slack=total*total-sum(duals[layer][4*(t//2)+cat] for t,cat in enumerate(cats));assert slack>=0
  marks=sum(cat in(1,3) for cat in cats);assert slack==alpha*alpha*(marks-2)*(marks-3)
  slack_by_orbit[key]=slack
  if key not in weights:continue
  assert slack==0
  mass=weights[key]/counts[key];covered+=1
  for t,label in enumerate(labels):margins[layer][t][label]+=mass;response[t][label]+=mass*total
  for t in range(1,4):union(labels[0],9*t+labels[t])
 assert len({find(i) for i in range(36)})==1
 for t in range(4):
  assert sum(potential[4*(t//2)+cat] for cat in categories[t])==0
  for label,cat in enumerate(categories[t]):
   index=4*(t//2)+cat;expected=F(7,8) if cat<2 else F(7,10)
   assert margins[2][t][label]==expected and margins[3][t][label]==1-expected
   assert 4*potential[index]-response[t][label]==delta[index]
 energy=sum(delta[4*(t//2)+cat]*potential[4*(t//2)+cat] for t in range(4) for cat in categories[t]);assert energy==F(cert['energy'])==F(16854,7949)
 factor=F(40,153)**2/18;constant=factor*energy
 # All couplings supported on the EF56 layer2 face have this strict gap,
 # independently of their admissible layer3 and without assuming invertibility.
 old=json.loads((ROOT/'experiments/round56_exposure_search/verification.json').read_text());cols=old['columns'];d=list(map(F,old['direction']));beta=list(map(F,old['positive_weights']))
 slacks=[slack_by_orbit[(2,tuple(c))] for c in cols]
 assert [sum(c[i] for i in(1,3,5,7)) for c in cols]==[2,2,4,3,3,1,1]
 assert [i for i,s in enumerate(slacks) if s]>[]
 basegap=sum(w*s for w,s in zip(beta,slacks));slopegap=sum(w*s for w,s in zip(d,slacks));interval=(F(-7,40),F(7,40))
 gap=min(basegap+t*slopegap for t in interval);assert gap==F(7,2)*alpha*alpha>0
 return dict(status='PASS_EXACT_GLOBAL_RATIONAL_OPTIMUM',profile=profile,energy=str(energy),IG_constant=str(constant),scale=str(alpha),orbits_checked=58,labeled_cells_checked=len(cells),positive_orbits=16,positive_labeled_cells=covered,layer_marginal_equalities=72,stationarity_equalities=36,graph_components=1,unique_optimal_potential=True,tight_orbits=sum(s==0 for s in slack_by_orbit.values()),EF56_forbidden_columns=[i for i,s in enumerate(slacks) if s],EF56_segment_energy_gap=str(gap),EF56_segment_IG_coefficient_gap=str(factor*gap))

def main():
 signal.alarm(540);started=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path);args=p.parse_args();cert=json.loads((HERE/'certificate.json').read_text());out=verify(cert)
 # Independent semantic mutations, not a claim of exhaustive software testing.
 mutations=[]
 for kind in('mass','potential','dual','residue','energy'):
  bad=json.loads(json.dumps(cert))
  if kind=='mass':bad['positive_orbits'][0]['weight']=str(F(bad['positive_orbits'][0]['weight'])+F(1,1000))
  elif kind=='potential':bad['potential'][0]=str(F(bad['potential'][0])+F(1,1000))
  elif kind=='dual':bad['duals']['2'][0]=str(F(bad['duals']['2'][0])+F(1,1000))
  elif kind=='residue':bad['profile']['q_residue']=7
  else:bad['energy']=str(F(bad['energy'])+1)
  try:verify(bad)
  except AssertionError:mutations.append(kind)
  else:raise AssertionError('mutation accepted: '+kind)
 out['rejected_mutations']=len(mutations);out['mutation_types']=mutations;out['elapsed_seconds']=time.monotonic()-started
 if args.output:args.output.write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps(out))
if __name__=='__main__':main()

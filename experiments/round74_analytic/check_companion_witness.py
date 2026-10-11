"""Exact single-point counterexample to sufficiency of four extrema bounds.

This checks a relaxation only: the four contrast equations have independent
conditional means, without a shared fourteen-mass coupling. No scan is run.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse, hashlib, json, signal
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
SOURCE=ROOT/'experiments/round51/soft_orders.json'

def physical_categories(layer,kind,ix):
 """An independently expanded list of the three labeled-category indices."""
 if kind=='cube':
  i,j,k=ix
  return [i,2+j,4+k] if layer==1 else [2+i,j,6+k]
 n,L=ix
 return ([0]*(2-n)+[1]*n+[6+L] if layer==1 else [2]*(2-n)+[3]*n+[4+L])

def main():
 parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'companion_witness_verification.json');args=parser.parse_args();signal.alarm(540)
 l,r,a0,b0,sign=4,3,1,2,-1
 alpha,rho,p,q=F(a0,l),F(b0,r),F(1,l),F(1,r)
 alpha_s,rho_s=alpha-sign*p,rho+sign*q
 populations=[l-a0,a0,r-b0,b0,l-a0+sign,a0-sign,r-b0-sign,b0+sign]
 assert populations==[3,1,1,2,2,2,2,1] and all(n>0 for n in populations)
 c,h=2*l-r,2*r-l;assert c>0 and h>0
 # Direct CRT verification, without invoking a profile generator.
 ig_residue,ig_period=7,18
 for N in (0,1):
  Q=ig_residue+N*ig_period
  assert (2*c*Q-(2*r+3*a0-sign))%(3*l)==0
  assert (c*Q-(r+3*b0+sign))%(3*r)==0
 assert (2*c*ig_period)%(3*l)==0 and (c*ig_period)%(3*r)==0
 a,b,X=F(7,8),F(15,16),F(2,5)
 t,y=a+b-a*b,-a*b
 assert t==F(127,128) and 0<a<1 and 0<b<1 and a!=b
 contrast_ratios=[F(1),a,b,t]
 contrast_values=[X*v for v in contrast_ratios]
 assert all(0<v<=F(1,2) for v in contrast_values)
 soft=json.loads(SOURCE.read_text())['supports'][48]['cells']
 hard=[['cube',[1,0,0]],['cube',[0,1,0]],['cube',[0,0,1]],['cube',[0,1,1]],['line',[0,0]],['line',[1,0]],['line',[0,1]]]
 cubes={tuple(ix) for kind,ix in soft if kind=='cube'};lines={tuple(ix) for kind,ix in soft if kind=='line'}
 (J,K),=[(j,k) for j,k in product((0,1),repeat=2) if (0,j,k) in cubes and (1,j,k) in cubes]
 (epsilon,L),=[(e,L) for e,L in product((0,1),repeat=2) if (e,L) in lines and (e+1,L) in lines]
 price=J+K*t
 assert y+epsilon*a+L*b==price and y==-a*b
 exposure=[]
 for kind,ix in soft:
  if kind=='cube':
   i,j,k=ix;slack=(1-2*i)*(j+k*t-price)
   assert slack>=0;exposure.append(slack)
  else:
   n,L=ix
   if n>0:
    slack=price-y-(n-1)*a-L*b;assert slack>=0;exposure.append(slack)
   if n<2:
    slack=y+n*a+L*b-price;assert slack>=0;exposure.append(slack)
 potentials=[F(0),F(1),y,y+a,F(0),b,F(0),t]
 fL,fH=F(2*c,3*l),F(2*h,3*r)
 assert fL==F(5,6) and fH==F(4,9)
 rows=[]
 for name,offset,ratio,hard_slope in (('AL',0,F(1),fL),('AH',2,a,fH),('SL',4,b,fL),('SH',6,t,fH)):
  layers=[]
  for layer,cells in ((1,hard),(2,soft)):
   companions=[[],[]]
   for kind,ix in cells:
    categories=physical_categories(layer,kind,ix)
    total=sum((potentials[j] for j in categories),F(0))
    for mark in (0,1):
     if offset+mark in categories:companions[mark].append(total-potentials[offset+mark])
   assert all(companions)
   differences=[one-zero for one in companions[1] for zero in companions[0]]
   low,high=min(differences),min(F(0),max(differences))
   assert low<=high
   layers.append(dict(layer=layer,companions=companions,lower=low,upper=high))
  slopes=[hard_slope,1-hard_slope]
  low=sum((s*v['lower'] for s,v in zip(slopes,layers)),F(0))
  high=sum((s*v['upper'] for s,v in zip(slopes,layers)),F(0))
  required=(2*ratio*X-1)/X
  assert low<=required<=high and high<=0
  blend=(required-low)/(high-low) if low<high else F(0)
  assert 0<=blend<=1
  choices=[v['lower']+blend*(v['upper']-v['lower']) for v in layers]
  assert all(v['lower']<=chosen<=v['upper'] for v,chosen in zip(layers,choices))
  assert 2*ratio*X==1+X*sum((s*chosen for s,chosen in zip(slopes,choices)),F(0))
  rows.append(dict(contrast=name,ratio=str(ratio),value=str(ratio*X),hard_slope=str(hard_slope),soft_slope=str(1-hard_slope),
                   normalized_required_mean_difference=str(required),weighted_extrema_interval=[str(low),str(high)],blend=str(blend),
                   layers=[dict(layer=v['layer'],companions=[[str(z) for z in group] for group in v['companions']],
                                normalized_difference_interval=[str(v['lower']),str(v['upper'])],chosen_normalized_difference=str(chosen))
                           for v,chosen in zip(layers,choices)],CO_identity_verified=True))
 out=dict(status='PASS_EXACT_SINGLE_POINT_COMPANION_RELAXATION_WITNESS',index=48,sign=sign,profile=[l,r,a0,b0,sign],
          population_order=['AL0','AL1','AH0','AH1','SL0','SL1','SH0','SH1'],populations=populations,
          CP_congruence_reference=dict(IG_residue=ig_residue,IG_period=ig_period,direct_CRT_identities_verified=True),
          coordinates=dict(alpha=str(alpha),rho=str(rho),p=str(p),q=str(q),a=str(a),b=str(b),t=str(t),X=str(X),y_over_X=str(y)),
          weak_soft_exposure_slacks=list(map(str,exposure)),contrast_equations=rows,
          joint_mass_coupling_constructed=False,full_stationarity_established=False,global_saddle_established=False,
          scope='Exact counterexample to sufficiency of independent extrema intervals for four CO equations; each equation may choose its own conditional means. It is not an optimal coupling, and does not refute alignment or full stationarity.',
          grid_search_performed=False,compiled_formalization=False,
          source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest())
 args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print(json.dumps(dict(status=out['status'],index=48,sign=-1,contrast_equations=4,joint_mass_coupling_constructed=False),sort_keys=True))
if __name__=='__main__':main()

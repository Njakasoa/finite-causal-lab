"""Direct independent verification of ten mixed-card marginal obstructions.

No builder, historical executable, solver, or numerical search is imported.
The witness is checked against every category occurrence and every symbolic
margin coefficient. Zero masses and singular energetic matrices are allowed.
"""
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse, hashlib, json, signal
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
SC51=ROOT/'experiments/round51/soft_orders.json'
INV64=ROOT/'experiments/round64_review/inventory.json'
CO72=ROOT/'experiments/round72_analytic/verification.json'
DL65=ROOT/'proofs/double_link_integer_obstruction.md'
MX72=ROOT/'proofs/mixed_full_stationarity_reconstruction.md'
EXPECTED={(49,-1),(51,-1),(109,1),(145,-1),(165,-1),(189,-1),(191,-1),(193,-1),(207,-1),(209,-1)}

def dot(left,right):return sum((a*b for a,b in zip(left,right)),F(0))
def category_column(layer,kind,cell):
 """Expand one physical cell directly into the eight population categories."""
 if layer==1:
  if kind=='cube':
   low,high,single=cell
   return tuple(F(x) for x in (1-low,low,1-high,high,1-single,single,0,0))
  marked,single=cell
  return tuple(F(x) for x in (2-marked,marked,0,0,0,0,1-single,single))
 assert layer==2
 if kind=='cube':
  high,low,single=cell
  return tuple(F(x) for x in (1-low,low,1-high,high,0,0,1-single,single))
 marked,single=cell
 return tuple(F(x) for x in (0,0,2-marked,marked,1-single,single,0,0))

def margin_coefficients(layer,sign):
 """Eight margins in basis (1, alpha, rho, p, q), without mass elimination."""
 if layer==1:
  return tuple(tuple(map(F,row)) for row in ((4,-4,0,0,0),(0,4,0,0,0),(2,0,-2,0,0),(0,0,2,0,0),(2,-2,0,2*sign,0),(0,2,0,-2*sign,0),(1,0,-1,0,-sign),(0,0,1,0,sign)))
 return tuple(tuple(map(F,row)) for row in ((2,-2,0,0,0),(0,2,0,0,0),(4,0,-4,0,0),(0,0,4,0,0),(1,-1,0,sign,0),(0,1,0,-sign,0),(2,0,-2,0,-2*sign),(0,0,2,0,2*sign)))

def read_data():
 source=json.loads(SC51.read_text())['supports']
 inventory={x['source_index']:x for x in json.loads(INV64.read_text())['supports']}
 closed=set(json.loads(CO72.read_text())['excluded_labels'])
 mixed={i for i,r in inventory.items() if r['family']=='mixed'}
 remaining=sorted(mixed-closed)
 assert len(mixed)==42 and len(closed)==12 and len(remaining)==30
 aligned=[i for i in remaining if inventory[i]['contained_in_alignment_template_plans']]
 assert aligned==[113,161,164,165]
 return source,inventory,closed,remaining,aligned

def verify_row(row,source,inventory,remaining):
 index,sign=row['index'],row['sign'];assert index in remaining and sign in (-1,1)
 soft=source[index]['cells'];assert row['cells'][1]==soft and len(soft)==7
 cube={tuple(ix) for kind,ix in soft if kind=='cube'}
 lines={tuple(ix) for kind,ix in soft if kind=='line'}
 (J,K),=[(j,k) for j,k in product((0,1),repeat=2) if (0,j,k) in cube and (1,j,k) in cube]
 (epsilon,L),=[(e,l) for e,l in product((0,1),repeat=2) if (e,l) in lines and (e+1,l) in lines]
 eh,lh,order=row['context'];assert K==1-lh
 raw=inventory[index]['contexts_after_t1_second_pair_filter']
 assert (eh,lh,order) in {(e,l,0 if e==l else t) for e,l,t,ab in raw}
 t_corners=[(2*lh-1)*(J-eh+a*b-epsilon*a-L*b) for a,b in product((0,1),repeat=2)]
 assert min(t_corners)>=0 and max(t_corners)>0
 actual=-1 if max(t_corners)<=1 else 1
 assert order==0 if eh==lh else order==actual
 other=2*eh if eh==lh else (1 if order==-1 else 2*lh)
 hard=[['cube',[1,0,0]],['cube',[0,1,0]],['cube',[0,0,1]],['cube',[0,1,1]],['line',[eh,lh]],['line',[eh+1,lh]],['line',[other,1-lh]]]
 assert row['cells'][0]==hard
 weights=list(map(F,row['weights']));duals=[list(map(F,x)) for x in row['duals']]
 assert len(weights)==14 and len(duals)==2 and all(len(d)==8 for d in duals)
 assert all(w>=0 for w in weights) and any(weights)
 target=[F(0)]*5
 for layer,cells in ((1,hard),(2,soft)):
  dual=duals[layer-1]
  for j,(kind,cell) in enumerate(cells):
   column=category_column(layer,kind,cell)
   assert sum(column)==3
   assert dot(dual,column)==weights[(layer-1)*7+j]
  margins=margin_coefficients(layer,sign)
  for j in range(5):target[j]+=dot(dual,[m[j] for m in margins])
 assert target==list(map(F,row['target']))
 assert target[:3]==[0,0,0] and target[3]<=0 and target[4]<=0 and (target[3]<0 or target[4]<0)
 # All p,q>0 imply target.pq<0; no cell-mass positivity or matrix inverse.
 completion=None
 if (epsilon,L) in ((1,0),(0,1)):
  singleton,=[n for n,l in lines if l==1-L]
  new=(1-singleton if (epsilon,L)==(1,0) else 3-singleton,1-L)
  assert new not in lines
  union={ (kind,tuple(ix)) for kind,ix in soft }|{('line',new)}
  matching=[i for i,r in enumerate(source) if {(kind,tuple(ix)) for kind,ix in r['cells']}==union]
  match,=matching;assert match in (58,59,116,117,167,196,197)
  extra_weight=dot(duals[1],category_column(2,'line',new))
  completion=dict(additional_line=list(new),additional_weight=str(extra_weight),double_link_index=match,
                  witness_stays_nonnegative=extra_weight>=0,
                  uses_DL65_for_diagonal=extra_weight<0)
  if extra_weight<0:assert (index,sign,match)==(109,1,116)
 return dict(index=index,sign=sign,context=row['context'],target=list(map(str,target)),positive_mass_weights=sum(w>0 for w in weights),diagonal_completion=completion)

def verify(document):
 source,inventory,closed,remaining,aligned=read_data()
 assert document['source_sha256']=={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (SC51,INV64)}
 assert {(r['index'],r['sign']) for r in document['certificates']}==EXPECTED
 assert len(document['certificates'])==10
 return [verify_row(r,source,inventory,remaining) for r in document['certificates']]

def provenance_audit(document):
 _,inventory,_,_,_=read_data();pilot=json.loads((ROOT/'experiments/round72_construct/pilot.json').read_text())
 old={(r['index'],r['sign']):r for r in pilot['rows'] if (r['index'],r['sign']) in EXPECTED}
 assert len(old)==9 and all(not r['sampled_CP_profiles'] for r in old.values())
 return dict(SC51='Frozen affine particular solutions and kernels imply the new Farkas identities; they are not a new catalogue.',
             inventory64_exclusion_references={str(r['index']):inventory[r['index']]['exclusion_reference'] for r in document['certificates']},
             CO72_explicitly_excluded_labels=sorted(json.loads(CO72.read_text())['excluded_labels']),
             previous_bounded_pilot_empty_CP_profile_lists=sorted([i,s] for i,s in old),
             aligned_165_not_in_previous_unaligned_pilot=True,
             historical_novelty_claimed=False,
             primary_external_priority_audit_performed=False)

def main():
 parser=argparse.ArgumentParser();parser.add_argument('--certificate',type=Path,default=HERE/'margin_certificate.json');parser.add_argument('--output',type=Path,default=HERE/'margin_verification.json');args=parser.parse_args();signal.alarm(540)
 document=json.loads(args.certificate.read_text());rows=verify(document)
 mutations=[]
 for name,mutate in [('negative_weight',lambda d:d['certificates'][0]['weights'].__setitem__(0,'-1')),
                     ('wrong_category_dual',lambda d:d['certificates'][1]['duals'][1].__setitem__(0,'1')),
                     ('wrong_target_sign',lambda d:d['certificates'][2]['target'].__setitem__(3,'2')),
                     ('wrong_sign',lambda d:d['certificates'][3].__setitem__('sign',1)),
                     ('missing_case',lambda d:d['certificates'].pop())]:
  changed=deepcopy(document);mutate(changed)
  try:verify(changed)
  except (AssertionError,ValueError):mutations.append(name)
  else:raise AssertionError('accepted mutation '+name)
 _,_,_,remaining,aligned=read_data()
 output=dict(status='PASS_EXACT_TEN_SIGNED_MIXED_MARGIN_OBSTRUCTIONS',certificates=rows,
             category_order=['AL0','AL1','AH0','AH1','SL0','SL1','SH0','SH1'],
             variables=['1','alpha=a0/l','rho=b0/r','p=1/l','q=1/r'],
             mass_column_identities=140,margin_coefficient_identities=50,
             signed_cases_before=60,signed_cases_after=50,
             remaining_labels_before=remaining,remaining_labels_after=remaining,
             compatible_labels=aligned,all_ten_label_opposite_signs_remain_open=True,
             no_cell_mass_strict_positivity_required=True,no_energy_matrix_inverted=True,
             angular_variables_independent=True,compiled_formalization=False,
             extended_diagonal_mass_identities=5,diagonal_DL65_reference_case=[109,1,116],
             rejected_mutations=mutations,provenance=provenance_audit(document),
             certificate_sha256=hashlib.sha256(args.certificate.read_bytes()).hexdigest(),
             read_dependencies_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (SC51,INV64,CO72,DL65,MX72)})
 args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(output,indent=2,sort_keys=True)+'\n')
 print(json.dumps(dict(status=output['status'],signed_cases_after=50,labels_remaining=30,rejected_mutations=len(mutations)),sort_keys=True))
if __name__=='__main__':main()

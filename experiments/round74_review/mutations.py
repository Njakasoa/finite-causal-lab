"""Reject sign, category, domain, and boundary corruption of certificates."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import argparse,hashlib,json,signal,time
from .check import check_margin,check_mass,digest,MARGIN,MASS
from .model import reconstruct

HERE=Path(__file__).resolve().parent


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE);args=ap.parse_args()
    signal.alarm(540);started=time.monotonic();args.output.mkdir(parents=True,exist_ok=True)
    margin=json.loads(MARGIN.read_text());mass=json.loads(MASS.read_text());rejected=[]
    def reject(name,action):
        try:action()
        except (AssertionError,ValueError,IndexError,StopIteration):rejected.append(name)
        else:raise AssertionError('Accepted corruption: '+name)
    for name,alter in [
        ('negative_mass_weight',lambda d:d['certificates'][0]['weights'].__setitem__(0,'-1')),
        ('changed_category_price',lambda d:d['certificates'][1]['duals'][1].__setitem__(7,'1')),
        ('flipped_target_p',lambda d:d['certificates'][2]['target'].__setitem__(3,'2')),
        ('wrong_population_sign',lambda d:d['certificates'][3].__setitem__('sign',1)),
        ('wrong_hard_population_cell',lambda d:d['certificates'][3]['cells'][0][0][1].__setitem__(0,0)),
        ('missing_signed_obligation',lambda d:d['certificates'].pop()),
    ]:
        altered=deepcopy(margin);alter(altered);reject(name,lambda:check_margin(altered))
    # Test the special diagonal directly: assigning nonnegative weight0 to
    # the109+ added column contradicts its independently computed weight-1.
    def wrong_diagonal_weight():
        row=next(r for r in check_margin(margin) if r['index']==109)
        assert F(row['diagonal']['additional_weight'])>=0
    reject('silently_omit_109_diagonal_negative_weight',wrong_diagonal_weight)
    for name,sign,alter in [
        ('missing_profile_simplex',-1,lambda c:c['cells'].pop()),
        ('missing_profile_vertex',-1,lambda c:c['domain']['vertices'].pop()),
        ('missing_profile_facet',-1,lambda c:c['domain']['facets'].pop()),
        ('altered_profile_inequality',-1,lambda c:c['domain']['inequalities'][0].__setitem__(0,'0')),
        ('wrong_polynomial_degree',-1,lambda c:c.__setitem__('profile_degree',6)),
        ('wrong_angular_degree',-1,lambda c:c.__setitem__('angular_degrees',[2,2])),
        ('altered_coefficient_list_digest',-1,lambda c:c['cells'][0].__setitem__('coefficient_sha256','0'*64)),
        ('false_physical_zero_constraint',1,lambda c:c['cells'][0]['zero_faces'][0].__setitem__('zero_constraints',['false'])),
    ]:
        altered=deepcopy(mass);case=next(c for c in altered['cases'] if c['index']==144 and c['sign']==sign)
        alter(case);reject(name,lambda:check_mass(altered,[(144,sign)]))
    # Remove a genuinely necessary stationarity multiplier while updating
    # the polynomial digest consistently. Coefficient signs must still fail.
    altered=deepcopy(mass);case=altered['cases'][0];first=case['cells'][0]
    first['c']=first['d']='0';model=reconstruct(144,-1)
    first['polynomial_sha256']=digest(-model['masses'][(2,'line',(0,0))])
    reject('remove_stationarity_separator_with_matching_polynomial_digest',lambda:check_mass(altered,[(144,-1)]))
    output=dict(status='PASS_REJECTED_CERTIFICATE_CORRUPTIONS',rejected=rejected,count=len(rejected),elapsed_seconds=time.monotonic()-started)
    (args.output/'mutation_verification.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,sort_keys=True))


if __name__=='__main__':main()

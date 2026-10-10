"""Negative checks for the rounded spectral construction certificate."""
from copy import deepcopy
import json
from pathlib import Path
import time

from certificates.rounded_spectral_gap import EXPECTED, check_case, verify


def run():
    start=time.monotonic()
    data=json.loads(Path(__file__).with_name('gap_certificate.json').read_text())
    outcomes=[]

    def reject(name,change,index=0,whole=False):
        target=deepcopy(data if whole else data['instances'][index])
        change(target)
        try:
            verify(target) if whole else check_case(target,EXPECTED[index])
        except (ValueError,TypeError,KeyError):
            outcomes.append({'name':name,'rejected':True})
            return
        raise AssertionError('Accepted tampering: '+name)

    reject('missing_instance',lambda d:d['instances'].pop(),whole=True)
    reject('wrong_group_orientation',lambda d:d.update(g=3,l=2))
    reject('negative_entry',lambda d:d['matrix'][0].__setitem__(0,-1))
    reject('asymmetric_entry',lambda d:d['matrix'][0].__setitem__(2,d['matrix'][0][2]+1))
    reject('wrong_diagonal_correction',lambda d:d['matrix'][2].__setitem__(2,d['matrix'][2][2]+1))
    reject('wrong_variance',lambda d:d.update(column_deviation_squared_sum='1'))
    reject('wrong_perturbation_norm',lambda d:d.update(perturbation_infinity_norm='0'))
    reject('floating_lambda_endpoint',lambda d:d['lambda_interval'].__setitem__(0,21.4))
    reject('wrong_lambda_polynomial',lambda d:d['lambda_polynomial_ascending'].__setitem__(0,'-1'))
    reject('wrong_perron_ratio',lambda d:d.update(perron_group_ratio_interval=['1','1']))
    reject('false_zero_residual',lambda d:d.update(residual_squared_upper='0'))
    reject('wrong_norm_bound',lambda d:d.update(matrix_norm_upper='22'))
    reject('wrong_theorem_gap',lambda d:d.update(norm_gap_upper='0'))
    reject('perfect_success_claim',lambda d:d.update(relative_success_lower='1'))
    reject('false_exact_equitable_claim',lambda d:d.update(equitable_exact=True))
    reject('erased_exact_equitable_flag',lambda d:d.update(equitable_exact=False),index=4)
    return {'rejected_count':len(outcomes),'tampering_cases':outcomes,
            'elapsed_seconds':time.monotonic()-start,'workers':1}


if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))

"""Adversarial checks and enumeration checks for the exact margin reduction."""
from copy import deepcopy
import json
from pathlib import Path
import time

from certificates.four_state_spectrum import check_case, enumerate_tables, verify


def run():
    start=time.monotonic()
    data=json.loads(Path(__file__).with_name('certificate.json').read_text())
    outcomes=[]

    def reject(name,change,whole=False,index=0):
        target=deepcopy(data if whole else data['cases'][index])
        change(target)
        try:
            verify(target) if whole else check_case(target,9+index)
        except (ValueError,TypeError,KeyError):
            outcomes.append({'name':name,'rejected':True})
            return
        raise AssertionError('Accepted tampering: '+name)

    reject('missing_case',lambda d:d['cases'].pop(),whole=True)
    reject('empty_blocks_omitted',lambda d:d.update(empty_rows_and_columns_included=False),whole=True)
    reject('invented_margin_gap',lambda d:d.update(unbalanced_margin_lower_bound='6'))
    reject('wrong_degree_count',lambda d:d.update(degree_vector_count=219))
    reject('wrong_excluded_rows',lambda d:d.update(unbalanced_rows_excluded=0))
    reject('wrong_excluded_columns',lambda d:d.update(unbalanced_columns_after_balanced_rows_excluded=0))
    reject('wrong_relabeling_count',lambda d:d.update(margin_relabeling_multiplier=4))
    reject('wrong_fixed_margins',lambda d:d.update(fixed_margins=[3,3,2,1]))
    reject('floating_separator',lambda d:d.update(separation_threshold=5.4))
    reject('wrong_root_interval',lambda d:d.update(optimal_norm_squared_interval=['5','5']))
    reject('wrong_quartic',lambda d:d['optimal_polynomial_ascending'].__setitem__(0,2),index=2)
    reject('wrong_characteristic',lambda d:d['minimal_types'][0]['gram_characteristic_ascending'].__setitem__(0,0))
    reject('missing_n10_type',lambda d:d['minimal_types'].pop(),index=1)
    reject('duplicate_type',lambda d:d['minimal_types'].append(deepcopy(d['minimal_types'][0])))
    reject('wrong_multiplicity',lambda d:d['minimal_types'][0].update(multiplicity=95))
    reject('wrong_minor_histogram',lambda d:d['first_negative_minor_counts'].update(psd=0))
    reject('wrong_integer_coverage',lambda d:d.update(all_integer_matrix_count=0))
    checks=[]
    for case in data['cases']:
        matrices=list(enumerate_tables(case['fixed_margins']))
        assert len(matrices)==len(set(matrices))==case['fixed_margin_count']
        for a in matrices:
            assert all(sum(a[4*i:4*i+4])==case['fixed_margins'][i] for i in range(4))
            assert all(sum(a[j::4])==case['fixed_margins'][j] for j in range(4))
        checks.append({'n':case['n'],'distinct_fixed_margin_matrices':len(matrices)})
    return {'rejected_count':len(outcomes),'tampering_cases':outcomes,'enumeration_checks':checks,
            'elapsed_seconds':time.monotonic()-start,'workers':1}


if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))

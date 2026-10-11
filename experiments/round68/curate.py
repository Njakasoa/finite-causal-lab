"""Extract rational witnesses from a completed discovery log, without search."""
from pathlib import Path
from hashlib import sha256
import json

HERE = Path(__file__).resolve().parent

def main():
    source = HERE / 'cover54_55_exact.json'
    output = HERE / 'certificate.json'
    assert not output.exists(), 'Preserve an existing certificate.'
    diagnostic = json.loads(source.read_text())
    assert diagnostic['exact_soft_conditional_means'] is True
    cases = []
    for case in diagnostic['cases']:
        assert case['tested_cells'] == case['total_cells'] == len(case['rows'])
        assert (case['eh'], case['lh'], case['order']) == (0, 1, -1)
        cells = []
        for row in case['rows']:
            chosen = next(a for a in row['attempts'] if a.get('strict_continuous_anchors'))
            cells.append({key: row[key] for key in ('number', 'simplex')} |
                         {key: chosen[key] for key in ('orientation', 'c', 'd')})
        cases.append({key: case[key] for key in
                      ('index', 'sign', 'eh', 'lh', 'order', 'domain', 'profile_degree',
                       'a_degree', 'v_degree', 'nonnegative_polynomials')} | {'cells': cells})
    assert [(c['index'], c['sign']) for c in cases] == [(54, -1), (54, 1), (55, -1), (55, 1)]
    assert sum(len(c['cells']) for c in cases) == 66
    cert = dict(status='RATIONAL_WITNESSES_FOR_EXACT_CHECK',
                equations=['angular', 'radial'],
                combination='orientation*angular+c*radial-sum(d_i*N_i)',
                multipliers_nonnegative=True,
                contrast_interval=['1/2', '1'], upper_endpoint_excluded=True,
                t_interval=['1/2', '1-a+a^2'], parameter_interval=['0', '1'],
                positive_denominator_cleared='1',
                exact_soft_conditional_means=True, a_low_conditional_mean=False,
                exceptional_profile_policy='none; only p,q,2p-q,2q-p zero faces',
                discovery_source='experiments/round68/cover54_55_exact.json',
                discovery_source_sha256=sha256(source.read_bytes()).hexdigest(), cases=cases)
    output.write_text(json.dumps(cert, indent=2, default=str) + '\n')
    print('Rational witnesses:', sum(len(c['cells']) for c in cases))

if __name__ == '__main__':
    main()

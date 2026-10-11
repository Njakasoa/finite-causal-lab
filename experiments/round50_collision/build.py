"""Package the frozen root count-model records; independent checker is check.py."""
from pathlib import Path
import argparse
import json
import signal
import sys
from pair_model import ROOT
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from certificate_tools import digest

HERE=Path(__file__).resolve().parent
REFERENCE=ROOT/'experiments/round50_scalar/check_J_charts.json'


def package():
    source=json.loads(REFERENCE.read_text())
    domains=json.loads((HERE/'domains.json').read_text())['domains']
    wanted=[(d['s'],i) for d in domains for i in range(len(d['simplices']))]
    assert [(r['s'],r['simplex']) for r in source['records']]==wanted
    assert len(wanted)==37
    assert all(r['certificate']['strict_for_positive_sizes_and_strict_ratio'] for r in source['records'])
    assert sum(r['certificate']['basis_count'] for r in source['records'])==164835
    return dict(version=1,theorem='LC50',status='BUILT_PENDING_INDEPENDENT_CHECK',
                motif='1000',triangle='low',collision='u=z,w=x',
                strict_low_triangle=False,signs=[-1,1],domain_digests=[digest(d) for d in domains],
                lambda_interval=['1/3','1'],removed_positive_factor='p+q',
                form='J=3q lambda C-2B(1-lambda)^2 Q',
                critical_definition='C=2Bprime A-B Aprime',
                scalar_relations=['X A=B','X Aprime=2Bprime','A>=0','B>=0','Q>=0'],
                stationarity_projection='W={u=z,w=x}; free theta,eta,kappa retained',
                normalized_matrix='Mhat=9pq(p+q) M',normalized_linear='B=3(p+q) bhat dot a',
                records=source['records'],basis_count=164835,
                scope='Both signs, full four-line collision support, null masses and contained supports; closed low triangle. No global rationality or CP sufficiency asserted.')


def main():
    signal.alarm(530)
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=HERE/'certificate.json')
    args=parser.parse_args()
    document=package()
    args.output.write_text(json.dumps(document,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status=document['status'],basis_count=document['basis_count'],certificate_digest=digest(document)),sort_keys=True))


if __name__=='__main__':main()

"""Build prefix and lower-half certificates from the pair-difference40 model."""
from pathlib import Path
import argparse, json, signal, sys, time
from critical_certificate import ROOT, make_certificate

sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from line_symbolic import full_model


def main():
    signal.alarm(530)
    parser = argparse.ArgumentParser()
    parser.add_argument('--s', type=int, choices=(-1,1))
    parser.add_argument('--event', choices=('zero','p00'))
    parser.add_argument('--all', action='store_true')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if args.all:
        assert args.s is None and args.event is None and args.output is None
        cases = [(s,event) for event in ('zero','p00') for s in (-1,1)]
    else:
        assert args.s is not None and args.event is not None
        cases = [(args.s,args.event)]
    start = time.monotonic()
    records = []
    for s,event in cases:
        certificate = make_certificate(full_model(s,'low','A<B',event),s,event)
        output = args.output or Path(__file__).with_name('certificate_'+event+'_s'+str(s)+'.json')
        output.write_text(json.dumps(certificate,sort_keys=True,indent=2)+'\n')
        records.append({key:certificate[key] for key in ('status','s','event','total_basis_count',
                       'negative_count','half_positive_count','half_zero_count')})
    print(json.dumps({'domains': records, 'elapsed_seconds':time.monotonic()-start}, sort_keys=True))


if __name__ == '__main__':
    main()

"""Build p01 certificates from the frozen pair-difference model40."""
from pathlib import Path
import argparse, json, signal, sys, time
from order_certificate import ROOT, make_certificate

sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from line_symbolic import full_model


def main():
    signal.alarm(530); parser = argparse.ArgumentParser()
    parser.add_argument('--s', type=int, choices=(-1,1))
    parser.add_argument('--triangle', choices=('low','high'))
    parser.add_argument('--all', action='store_true')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args(); started = time.monotonic()
    if args.all:
        assert args.s is None and args.triangle is None and args.output is None
        cases = [(s,t) for s in (-1,1) for t in ('low','high')]
    else:
        assert args.s is not None and args.triangle is not None
        cases = [(args.s,args.triangle)]
    rows = []
    for s, triangle in cases:
        certificate = make_certificate(full_model(s,triangle,'A>B','p01'),s,triangle)
        out = args.output or Path(__file__).with_name('certificate_s'+str(s)+'_'+triangle+'.json')
        out.write_text(json.dumps(certificate,default=str,sort_keys=True,indent=2)+'\n')
        rows.append({key:certificate[key] for key in ('status','s','triangle','total_basis_count','positive_count','zero_count')}
                    | {'charts':len(certificate['charts'])})
    print(json.dumps({'domains':rows,'elapsed_seconds':time.monotonic()-started},sort_keys=True))


if __name__ == '__main__': main()

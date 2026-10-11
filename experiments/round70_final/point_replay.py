"""Redirect only the fixed output of the frozen rational-point checker.

The archived module and scientific computation are unchanged. Its local
Path binding is temporarily replaced with a subclass that checks the one
expected destination and redirects that single write to --output.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import signal
from experiments.round70_construct import point_review as archived
ROOT=Path(__file__).resolve().parents[2]

def main():
    signal.alarm(540)
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    destination=args.output.resolve();original=ROOT/'experiments/round70_construct/point_review.json'
    assert destination!=original.resolve()
    before=original.read_bytes();writes=[]
    assert sha256(Path(archived.__file__).read_bytes()).hexdigest()=='355e0fe84bb47774cf34456bdb9f6dfa42782e93d2682e6d523f4e644ef78384'
    class RedirectPath(type(Path())):
        def write_text(self,data,*positional,**keywords):
            assert self.resolve()==original.resolve()
            writes.append(str(self));assert len(writes)==1
            return destination.write_text(data,*positional,**keywords)
    previous=archived.Path
    try:
        archived.Path=RedirectPath
        archived.main()
    finally:archived.Path=previous
    assert len(writes)==1 and destination.read_bytes()==before
    assert original.read_bytes()==before
if __name__=='__main__':main()

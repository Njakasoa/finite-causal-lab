"""One bounded exact experiment; every output follows --output."""
import argparse
import hashlib
import json
from pathlib import Path
import signal
import time
import traceback
from .exact import serialize

HERE=Path(__file__).resolve().parent


def run(verify,filename):
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=HERE/filename)
    args=parser.parse_args(); output=args.output
    if output.is_dir() or not output.suffix: output=output/filename
    def timeout(signum,frame): raise TimeoutError('Experiment reached the 540-second limit')
    signal.signal(signal.SIGALRM,timeout); signal.alarm(540)
    started=time.monotonic(); failed=False
    try: result=verify()
    except Exception as exc:
        failed=True
        result=dict(status='FAILED_PRESERVED',error=str(exc),traceback=traceback.format_exc())
    signal.alarm(0)
    result['elapsed_seconds']=time.monotonic()-started
    result['code_sha256']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(HERE.glob('*.py'))}
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(serialize(result),indent=2)+'\n')
    print(json.dumps(dict(status=result['status'],output=str(output),elapsed_seconds=result['elapsed_seconds'])))
    if failed: raise SystemExit(1)

"""One sequential process per bounded discovery subfamily."""
from fractions import Fraction as F
import argparse,json,signal,time
from .common import HERE,GROUPS,obligations
from .probe import run

def main():
    signal.alarm(540);ap=argparse.ArgumentParser();ap.add_argument('--group',choices=GROUPS,required=True)
    ap.add_argument('--bound',type=F,default=F(10000));a=ap.parse_args();started=time.monotonic();cases=[]
    for index,sign in obligations(a.group):
        path=HERE/f'probe_{index}_{sign}.json'
        assert not path.exists(),'discovery archives must not be overwritten'
        out=run(index,sign,a.bound,None,0,path);path.write_text(json.dumps(out,indent=2,default=str)+'\n')
        cases.append({'index':index,'sign':sign,'cells':len(out['rows']),'passed':out['passed'],
                      'complete':out['complete'],'elapsed_seconds':out['elapsed_seconds']})
    summary={'status':'BOUNDED_SUBFAMILY_DISCOVERY','group':a.group,'cases':cases,'elapsed_seconds':time.monotonic()-started}
    (HERE/f'discovery_{a.group}.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary),flush=True)
if __name__=='__main__':main()
